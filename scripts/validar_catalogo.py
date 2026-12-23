from __future__ import annotations

import json
import sys
from pathlib import Path

RUTA_CATALOGO = Path("docs/catalogo.json")
CAMPOS_REQUERIDOS = {"sku"}


def _nombre_tipo(tipo: type | tuple[type, ...]) -> str:
    if isinstance(tipo, tuple):
        return "|".join(t.__name__ for t in tipo)
    return tipo.__name__


def validar_catalogo(ruta: Path = RUTA_CATALOGO) -> tuple[bool, list[str]]:
    errores: list[str] = []

    if not ruta.exists():
        return False, [f"No existe el archivo: {ruta}"]

    raw = ruta.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errores.append("El archivo tiene UTF-8 BOM; debe guardarse en UTF-8 sin BOM.")

    try:
        texto = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return False, [f"Error de decodificación UTF-8: {exc}"]

    try:
        data = json.loads(texto)
    except json.JSONDecodeError as exc:
        return False, [f"JSON inválido: {exc}"]

    if not isinstance(data, list) or len(data) == 0:
        return False, ["La raíz debe ser una lista JSON no vacía."]

    llaves_base: set[str] | None = None
    tipos_base: dict[str, type | tuple[type, ...]] = {}

    for idx, item in enumerate(data):
        if not isinstance(item, dict):
            errores.append(f"Elemento [{idx}] no es un objeto JSON.")
            continue

        llaves_actuales = set(item.keys())
        if llaves_base is None:
            llaves_base = llaves_actuales
            faltantes_req = CAMPOS_REQUERIDOS - llaves_base
            if faltantes_req:
                errores.append(f"Faltan campos requeridos: {sorted(faltantes_req)}")
            for k, v in item.items():
                if v is None:
                    continue
                if isinstance(v, bool):
                    tipos_base[k] = bool
                elif isinstance(v, (int, float)) and k in {"precio", "stock", "existencias"}:
                    tipos_base[k] = (int, float)
                else:
                    tipos_base[k] = type(v)
        else:
            if llaves_actuales != llaves_base:
                diff_faltan = sorted(llaves_base - llaves_actuales)
                diff_sobran = sorted(llaves_actuales - llaves_base)
                errores.append(
                    f"Elemento [{idx}] llaves distintas: faltan={diff_faltan}, sobran={diff_sobran}"
                )

        for k, v in item.items():
            if v is None:
                continue
            if isinstance(v, bool):
                tipo_actual: type | tuple[type, ...] = bool
            elif isinstance(v, (int, float)) and k in {"precio", "stock", "existencias"}:
                tipo_actual = (int, float)
            else:
                tipo_actual = type(v)

            esperado = tipos_base.get(k)
            if esperado is None:
                continue

            compatible = (
                tipo_actual == esperado
                or (
                    isinstance(esperado, tuple)
                    and (
                        tipo_actual in esperado
                        or (
                            isinstance(tipo_actual, tuple)
                            and set(tipo_actual).issubset(set(esperado))
                        )
                    )
                )
                or (
                    esperado in (int, float)
                    and tipo_actual in (int, float)
                )
            )
            if not compatible:
                errores.append(
                    f"Elemento [{idx}] campo '{k}' tipo {_nombre_tipo(tipo_actual)} != {_nombre_tipo(esperado)}"
                )

        sku = item.get("sku")
        if not isinstance(sku, str) or not sku.strip():
            errores.append(f"Elemento [{idx}] 'sku' debe ser texto no vacío.")

    return len(errores) == 0, errores


def main() -> int:
    ok, errores = validar_catalogo()
    if ok:
        print(f"OK: {RUTA_CATALOGO} válido (UTF-8 sin BOM, llaves y tipos uniformes).")
        return 0
    print("ERROR de validación:")
    for err in errores:
        print(f" - {err}")
    return 1


if __name__ == "__main__":
    sys.exit(main())