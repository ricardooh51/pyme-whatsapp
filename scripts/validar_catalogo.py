import json
import sys
from pathlib import Path

FORBIDDEN_KEYS = {"stock_reservado", "stock_disponible", "reservado", "disponible"}

def pick_sku(item: dict) -> str:
    lowered = {k.lower(): v for k, v in item.items()}
    for key in ("sku_unico", "sku"):
        val = lowered.get(key)
        if val is not None and str(val).strip():
            return str(val).strip()
    return ""

def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("docs/catalogo.json")
    if not target.exists():
        print(f"ERROR: no existe {target}")
        return 1

    data = json.loads(target.read_text(encoding="utf-8-sig"))
    if not isinstance(data, list) or not data:
        print("ERROR: el catalogo debe ser una lista no vacia")
        return 1

    seen = set()
    errors = []

    for i, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            errors.append(f"Fila {i}: no es un objeto valido")
            continue

        lowered = {k.lower(): v for k, v in item.items()}
        leaked = sorted(set(lowered.keys()) & FORBIDDEN_KEYS)
        if leaked:
            errors.append(f"Fila {i}: columnas internas prohibidas -> {', '.join(leaked)}")

        sku = pick_sku(item)
        if not sku:
            errors.append(f"Fila {i}: falta sku_unico / sku")
        elif sku in seen:
            errors.append(f"Fila {i}: sku duplicado -> {sku}")
        else:
            seen.add(sku)

        precio = lowered.get("precio")
        try:
            if float(precio) <= 0:
                errors.append(f"Fila {i} ({sku}): precio debe ser mayor a 0")
        except (TypeError, ValueError):
            errors.append(f"Fila {i} ({sku}): precio invalido -> {precio}")

        talla = lowered.get("talla_mexico_[cm]", lowered.get("talla"))
        if talla is None or str(talla).strip() == "":
            errors.append(f"Fila {i} ({sku}): falta talla_mexico_[cm]")

    if errors:
        print(f"FALLO ({len(errors)} problema(s)):")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"OK: {len(data)} SKUs validados en {target}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())