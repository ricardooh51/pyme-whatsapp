from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

RUTA_CSV = Path(r"C:\Users\ricar\Documents\Calzado_Duradero - Inventario.csv")
RUTA_SALIDA = Path("docs/catalogo.json")

COLUMNAS_INTERNAS = {
    "reservado",
    "stock_fisico",
    "stock fisico",
    "disponible",
    "costo",
    "proveedor",
    "notas",
    "notas_internas",
}

CAMPOS_NUMERICOS = {"precio", "stock", "existencias"}


def _parsear_valor(clave: str, valor: str) -> object:
    limpio = valor.strip()
    if limpio == "":
        return ""
    if clave in CAMPOS_NUMERICOS:
        normal = limpio.replace("$", "").replace(",", "").strip()
        try:
            if "." in normal:
                return float(normal)
            return int(normal)
        except ValueError:
            return limpio
    return limpio


def generar_catalogo(ruta_csv: Path = RUTA_CSV, ruta_salida: Path = RUTA_SALIDA) -> int:
    if not ruta_csv.exists():
        print(f"ERROR: No existe el CSV en {ruta_csv}")
        return 1

    with ruta_csv.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            print("ERROR: El CSV no tiene encabezados.")
            return 1

        columnas_publicas = [
            col.strip()
            for col in reader.fieldnames
            if col and col.strip().lower() not in COLUMNAS_INTERNAS
        ]

        filas: list[dict[str, object]] = []
        for row in reader:
            item: dict[str, object] = {}
            for col in columnas_publicas:
                clave = col.lower()
                raw_val = row.get(col) or row.get(clave) or ""
                item[clave] = _parsear_valor(clave, raw_val)
            sku = str(item.get("sku") or item.get("sku_unico") or "").strip()
            if not sku:
                continue
            item["sku"] = sku
            item.pop("sku_unico", None)
            filas.append(item)

    if not filas:
        print("ERROR: No se encontraron filas válidas con SKU en el CSV.")
        return 1

    # Homogeneizar llaves entre filas para que validar_catalogo.py no marque diferencias
    llaves_union: list[str] = []
    for fila in filas:
        for k in fila.keys():
            if k not in llaves_union:
                llaves_union.append(k)

    salida_normalizada = [
        {k: fila.get(k, "") for k in llaves_union}
        for fila in filas
    ]

    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    contenido = json.dumps(salida_normalizada, ensure_ascii=False, indent=2) + "\n"
    ruta_salida.write_bytes(contenido.encode("utf-8"))
    print(f"OK: Generado {ruta_salida} con {len(salida_normalizada)} registros (UTF-8 sin BOM).")
    return 0


def main() -> int:
    return generar_catalogo()


if __name__ == "__main__":
    sys.exit(main())