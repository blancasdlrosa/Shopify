# Revisión de precios y destacados · cada 3 días

Pedido por Blanca el 23-12-2026: «revisa eso cada 3 días, todos los productos, y ve destacando los que están en novedad y más se venden».

## 1. Qué productos se revisan (por orden de prioridad)
Hay más de 10.000 productos y no se pueden comparar todos con otras webs en una sola pasada. En cada revisión, por este orden:
1. Todos los productos vendidos desde la revisión anterior, y todos los que se han vendido alguna vez.
2. Los que están en Más vendidos (`mas-vendidos`), Novedades de Corea (`novedades-corea`), Nuevos de Korealy (`nuevos-korealy`) y los flotantes del banner (`ofertas`, `mas-vendidos`, `nuevos-korealy`).
3. Productos que nunca se han revisado, unos 30 por pasada: primero los activos con stock en Novedades, del más nuevo al más antiguo. Se anotan en el registro para no repetirlos.

## 2. Cuenta de beneficio (pedido de 1 unidad a España)
Lo que paga el cliente = precio (con descuento si lo hay) + envío Korealy que cobra la tienda (tramos del perfil «Mirea · Korealy margen protegido», ver abajo).

Beneficio = lo que paga el cliente
- − IVA 21 % (IOSS) = lo que paga el cliente × 21/121
- − comisión de pago (2,5 % + 0,25 €)
- − coste Korealy (unitCost en Shopify)
- − envío Korealy real (recibos de dic-2026): 6 $ hasta 0,2 kg · 15 $ con 0,3 kg · 16 $ con 0,4 kg · 24 $ con 0,9 kg · 26 $ con 1,1 kg; cambio 1 € ≈ 1,025 $
- + envío que paga el cliente (Korealy, España, desde el 29-12): 7,99 € hasta 200 g · 18,99 € hasta 300 g · 19,99 € hasta 400 g · 23,99 € hasta 600 g · 29,99 € hasta 900 g · 32,99 € hasta 1,2 kg · 42,99 € hasta 2 kg · 54,99 € hasta 3 kg · 79,99 € hasta 5 kg

Regla de Blanca: **siempre con ganancia**, incluso con el código más alto que existe hoy (15 %). Para un pedido de 1 unidad con el 15 % aplicado, el beneficio tiene que ser al menos 1 €.

## 3. Qué se puede cambiar sin preguntar
- **Pierde dinero** con el 15 % → subir al precio mínimo que deje 1 € o más con el 15 %, redondeado a ,95.
- **Está muy por encima del mercado** (más del 15 % sobre el precio medio en webs de España o la UE) y sigue ganando con el 15 % → bajarlo hasta el precio medio del mercado, sin pasar de la regla anterior. Si baja, poner el precio anterior como precio tachado (es legal: era el precio real de los últimos 30 días).
- Como máximo 15 cambios de precio por revisión. Si hay más, se apuntan para la siguiente.
- **No se cambia** un producto sin coste registrado ni uno cuyo coste ya supera el precio de mercado. Se apuntan en el informe.
- No se tocan productos de España (Collective, Padilla y similares) con la cuenta de Korealy: llevan su propio envío y no hay IOSS.

## 4. Destacar
- **Más vendidos** (`mas-vendidos`): que estén los más vendidos de los últimos 60 días, quitando los que no tienen stock o están en borrador. Los productos se meten o se quitan de la colección. Nunca se borra un producto.
- **Novedades de Corea** (`novedades-corea`): los productos de Korealy importados en los últimos 30 días con foto, título en español y stock.
- **Flotantes del banner**: salen de las colecciones `ofertas`, `mas-vendidos` y `nuevos-korealy`. Si el primero de una colección no tiene foto o está agotado, se avisa a Blanca. El tema publicado no se toca.

## 5. Informe a Blanca (corto, en español)
- Cambios de precio hechos: antes → después, y lo que se gana con el 15 %.
- Productos que no se pueden arreglar (coste demasiado alto o sin coste).
- Productos destacados o quitados de las colecciones.
- Se guarda en `docs/PRECIOS_COMPARATIVA_<fecha>.md` y se hace commit.

## Reglas fijas que siguen vigentes
No borrar productos. No cambiar SKUs. No publicar temas. No tocar Plaza Clara ni el Merchant 5847806959. Sin publicidad de pago.
