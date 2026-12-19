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