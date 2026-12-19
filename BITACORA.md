# Bitácora - pyme-whatsapp (Calzado Duradero)

## Día 1 - Arranque limpio y diagnóstico de inventario
- **Objetivo:** Iniciar de cero el proyecto pyme-whatsapp enfocado en la operación real de **Calzado Duradero** (reventa de tenis desde León, Gto.).
- **Entorno:** Windows 10, Python 3.12 (venv), VS Code, Git/GitHub (icardooh51/pyme-whatsapp).
- **Inventario base:** Google Sheets Calzado_Duradero (13 pares en 3 modelos).
- **Hallazgo clave de negocio:** El Sku actual identifica al *modelo*, no a la *talla*. Para evitar errores de descuento de stock, se separará Codigo_Base de SKU_Unico (modelo + color + talla).
