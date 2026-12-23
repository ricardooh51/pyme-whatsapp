# Bitácora - pyme-whatsapp (Calzado Duradero)

## Día 1 - Arranque limpio y diagnóstico de inventario
- **Objetivo:** Iniciar de cero el proyecto pyme-whatsapp enfocado en la operación real de **Calzado Duradero** (reventa de tenis desde León, Gto.).
- **Entorno:** Windows 10, Python 3.12 (venv), VS Code, Git/GitHub (
icardooh51/pyme-whatsapp).
- **Inventario base:** Google Sheets Calzado_Duradero (13 pares en 3 modelos).
- **Hallazgo clave de negocio:** El Sku actual identifica al *modelo*, no a la *talla*. Para evitar errores de descuento de stock, se separará Codigo_Base de SKU_Unico (modelo + color + talla).

## Actualización de reglas de negocio — Entrega y recolección (Calzado Duradero)

- **Regla eliminada:** Se descarta por completo la regla heredada de `envío aparte` del proyecto anterior (`sistema-pedidos-bot`).
- **Pedidos menores a 6 pares (1 a 5 pares):**
  - No se ofrece envío por paquetería en automático.
  - Modalidades disponibles: **recolección en domicilio** o **entrega en punto acordado**.
  - Si el cliente solicita envío en un pedido menor a 6 pares, el chat se escala a un **asesor humano** para coordinar opciones.
- **Pedidos de 6 pares o más (cantidad >= 6):**
  - Sí aplica ofrecer envío.
- **Dirección de recolección:**
  - `1 CDA de Benito Juárez Mz. 1 Lt 3, San Lorenzo, Chimalhuacán, CP 56340, Estado de México.`
- **Impacto en inventario (`Calzado_Duradero`):**
  - `Stock Reservado` solo aumenta cuando el cliente confirma su pedido (recolección o punto acordado).
  - Al concretarse el pago/entrega, se descuenta de `Cantidad` y se libera `Stock Reservado`.

  ## Mensajes automáticos — WhatsApp Business (Calzado Duradero)

### Mensaje de bienvenida
> ¡Hola! Bienvenido a **Calzado Duradero** 👟. Contamos con tenis seleccionados (modelos de León, Gto.) con recolección o punto acordado en pedidos menores a 6 pares.
> Responde con un número para ayudarte más rápido:
> **1.** Ver catálogo y precios
> **2.** Hacer un pedido / cotizar
> **3.** Recolección o hablar con un asesor

### Mensaje de ausencia (fuera de horario)
> Gracias por escribir a **Calzado Duradero**. En este momento no estamos conectados, pero en cuanto regresemos revisamos disponibilidad en nuestro inventario (`Calzado_Duradero`).
> Si ya sabes qué buscas, déjanos:
> - Modelo y color
> - Talla México (cm)
> - Cantidad de pares
> - Si prefieres recolección en **1 CDA de Benito Juárez Mz. 1 Lt 3, San Lorenzo, Chimalhuacán, CP 56340, Estado de México** o punto acordado *(en pedidos de menos de 6 pares no cotizamos envío por paquetería en automático; si buscas envío, te atendemos con un asesor)*.

## Avance de sesión — Arquitectura de reservas, Apps Script y WhatsApp Business (18 dic 2026)

### Decisiones operativas cerradas
- **Separación de canales:** Se adquirirá un chip nuevo exclusivo para **WhatsApp Business** para no mezclar pedidos con chats personales.
- **Plantilla operativa lista:** Se creó el documento `Plantilla_WhatsApp_Business_Calzado_Duradero.docx` con bienvenida, ausencia, 6 respuestas rápidas (`/`), etiquetas y fichas de los 3 modelos (`0001_NOVA_TR_ADIDAS`, `0002_RUNNING_ADIDAS`, `0003_PUMA_PET`).
- **Reparto de roles (anti-cuello de botella):**
  - **Sistema (HTML + Apps Script):** Actúa como vigilante de fila con `LockService`, reserva en `Stock Reservado`, crea folios en `Pedidos` (`PENDIENTE`) y libera apartados vencidos automáticamente tras 2 horas.
  - **Gestor humano (WhatsApp + Sheets):** Valida al cliente real, acuerda recolección/punto de entrega, cobra y solo entonces descuenta `Cantidad` y libera `Stock Reservado`.

### Estructura técnica completada
- **Google Sheet (`Calzado_Duradero`):**
  - Pestaña `Inventario` (foto actual de 13 pares con `Stock Reservado` y `Stock Disponible`).
  - Pestaña `Pedidos` (registro histórico y cuentas por cobrar con 11 columnas: `Folio` a `Notas`).
- **Google Apps Script (`Calzado_Duradero_API`):**
  - Funciones `doPost(e)` (con `LockService` y regla de `< 6` pares → `ESCALAR_ENVIO` si piden envío) y `liberarVencidos()` implementadas.
  - Publicado como **Aplicación web (Versión 1)**.
  - Activador basado en el tiempo configurado para ejecutar `liberarVencidos` **cada 15 minutos**.
  - *Nota:* La URL `/exec` de la Web App se guarda fuera de Git (en Notion/notas seguras).

### Pendientes para la próxima sesión
- Ejecutar primera prueba con pedido ficticio (`TEST-001`) para validar `Inventario` y `Pedidos` en vivo.
- Construir el escaparate web gratuito en **GitHub Pages** dentro de `pyme-whatsapp`.

## Avance de sesión — Arquitectura de reservas, Apps Script y WhatsApp Business (18 dic 2026)

### Decisiones operativas cerradas
- **Separación de canales:** Se adquirirá un chip nuevo exclusivo para **WhatsApp Business** para no mezclar pedidos con chats personales.
- **Plantilla operativa lista:** Se creó el documento `Plantilla_WhatsApp_Business_Calzado_Duradero.docx` con bienvenida, ausencia, 6 respuestas rápidas (`/`), etiquetas y fichas de los 3 modelos (`0001_NOVA_TR_ADIDAS`, `0002_RUNNING_ADIDAS`, `0003_PUMA_PET`).
- **Reparto de roles (anti-cuello de botella):**
  - **Sistema (HTML + Apps Script):** Actúa como vigilante de fila con `LockService`, reserva en `Stock Reservado`, crea folios en `Pedidos` (`PENDIENTE`) y libera apartados vencidos automáticamente tras 2 horas.
  - **Gestor humano (WhatsApp + Sheets):** Valida al cliente real, acuerda recolección/punto de entrega, cobra y solo entonces descuenta `Cantidad` y libera `Stock Reservado`.

### Estructura técnica completada
- **Google Sheet (`Calzado_Duradero`):**
  - Pestaña `Inventario` (foto actual de 13 pares con `Stock Reservado` y `Stock Disponible`).
  - Pestaña `Pedidos` (registro histórico y cuentas por cobrar con 11 columnas: `Folio` a `Notas`).
- **Google Apps Script (`Calzado_Duradero_API`):**
  - Funciones `doPost(e)` (con `LockService` y regla de `< 6` pares → `ESCALAR_ENVIO` si piden envío) y `liberarVencidos()` implementadas.
  - Publicado como **Aplicación web (Versión 1)**.
  - Activador basado en el tiempo configurado para ejecutar `liberarVencidos` **cada 15 minutos**.
  - *Nota:* La URL `/exec` de la Web App se guarda fuera de Git (en Notion/notas seguras).

### Pendientes para la próxima sesión
- Ejecutar primera prueba con pedido ficticio (`TEST-001`) para validar `Inventario` y `Pedidos` en vivo.
- Construir el escaparate web gratuito en **GitHub Pages** dentro de `pyme-whatsapp`.

## 2026-12-19 — Cierre de pruebas API (`Calzado_Duradero_API`) y activador

- **Pruebas ejecutadas (`prueba_test_001.py`):**
  - `TEST-001` (`0001_NOVA_TR_ADIDAS_PLT-NG_275`): se validó escritura en `Pedidos` (11 columnas), cálculo de precio/total y reserva en `Stock Reservado` (`H`).
  - Detección y corrección de fórmula en `Inventario`: `Stock Disponible` (`I`) quedó alineada a `Cantidad - Stock Reservado` (`=E-H`), evidenciando el `-5` al pedir 6 pares sobre 1 físico y activando el bloqueo `{"ok":false,"mensaje":"Lo sentimos, este par ya no tiene existencia disponible."}`.
  - `PED-002` (`cantidad: 1`, `modalidad: "ENVIO"`): confirmó respuesta `ok: true`, total `300` y regla `ESCALAR_ENVIO`.
  - Liberación por vencimiento: tras corregir el error de captura en `Vence_En` (`C`), `liberarVencidos` cambió el estado a `VENCIDO` y regresó el stock a `1` disponible / `0` reservado.
- **Activador automático:** se ajustó el trigger de `liberarVencidos` en Apps Script de 15 a **cada 10 minutos**.
- **Estudio del día:** se escuchó audio de apoyo para reforzar el criterio del sistema.
- **Pendiente para la siguiente sesión:** commit/push en Git (`ricardooh51`) y creación de `docs/catalogo.json` + `docs/index.html` para el escaparate en GitHub Pages.

## Cierre de validación — 2026-12-21 (`pyme-whatsapp`)
- **Repo / Rama:** `main` sincronizada con `origin/main` en `867a79f` (árbol limpio).
- **Escaparate:** `docs/index.html` (`WA_PHONE = 525551975231`, cierre `)` en plantilla) y `docs/catalogo.json` (UTF-8 sin BOM, 1 SKU: `0001_NOVA_TR_ADIDAS_PLT-NG_275`).
- **GitHub Pages:** verificado en `https://ricardooh51.github.io/pyme-whatsapp/`.
- **Integración `(venv)` -> `Calzado_Duradero`:** prueba con `CALZADO_EXEC_URL` confirmada en `Pedidos` (`ESCALAR_ENVIO`, `PENDIENTE`, cantidad 1, total 300) e `Inventario` (`0001_NOVA_TR_ADIDAS_PLT-NG_275`).
- **Nota:** cuaderno/curso de audios descartado del alcance del proyecto.

- **Pruebas de ciclo (2026-12-21):**
  - Rechazo sin stock (qty 3): HTTP 200, `ok: false`.
  - Expiración/liberación: stock de `0001_NOVA_TR_ADIDAS_PLT-NG_275` restaurado.
  - Re-reserva: `PED-002` (`ESCALAR_ENVIO`, `PENDIENTE`, vencimiento +2h).
  - Catálogo ampliado (`22c4a29`): `docs/catalogo.json` con `0001_NOVA_TR_ADIDAS_PLT-NG_275` y `0001_NOVA_TR_ADIDAS_PLT-NG_270` (esquema homogéneo, UTF-8 sin BOM).

  - 2026-12-22: Limpieza de Pedidos/Inventario y prueba real de clic a WhatsApp OK. Creados scripts/validar_catalogo.py y scripts/generar_catalogo.py (UTF-8 sin BOM); regenerado docs/catalogo.json (13 SKUs, exit 0). Push a origin/main en 9bbd00d. Pendiente ubicar/consolidar prueba_test_001.py.
  
  2026-12-22: Catálogo 13 SKUs únicos sin BOM ni columnas internas; index.html con talla_mexico_[cm] (3cc4b62). PED-001 vencido con liberarVencidos y stock restaurado en los 13 SKUs. Re-prueba OK -> PED-002 (0001_NOVA_TR_ADIDAS_PLT-NG_275, $300, ESCALAR_ENVIO, 200).2026-12-22: PED-001 -> VENCIDO; PED-002 -> CANCELADO (cliente no acepto el envio).
2026-12-22: Liberado manual de Stock Reservado en 0001_NOVA_TR_ADIDAS_PLT-NG_275 tras cancelar PED-002; Prioridad 1 cerrada.
