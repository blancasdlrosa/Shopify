# Pesos y costes · 29-12-2026

## Pesos
- **Hecho:** mascarilla Anua Green Lemon Vita C (producto 11238741475665, proveedor Maymoo, Collective) pasaba de **25 kg a 25 g**. Con 25 kg el envío salía carísimo o el pago no tenía tarifa. Comprobado en Shopify después del cambio.
- Es un producto de Collective: si Maymoo vuelve a sincronizar su ficha, el peso podría volver a 25 kg. Hay que avisar a Maymoo.
- Revisados 200 de los 540 productos de Maymoo: no hay más pesos absurdos. Muchos tienen peso 0 (salen en el tramo de envío más barato; no bloquea el pago).
- No se puede revisar el peso de los 23.000 productos de una vez: Shopify no deja buscar por peso y la herramienta no deja descargar la exportación completa. Los 50 productos de Korealy del 30-11 tienen pesos normales (0,2–1,4 kg).

## Costes de los 50 productos de Korealy del 30-11 (72 variantes)
Ninguno tiene coste en Shopify (d'Alba, KLAIRS, ILLIYOON, Anua, Sulwhasoo, nooni, FORENCOS, UNOVE, MUMUKI).

**De dónde sale el coste:** Korealy los importó con precio = coste en $ × 1,45. 47 de los 50 precios son múltiplos exactos de 1,45 (por ejemplo d'Alba 39,15 = 27 $ × 1,45). Coste en € = coste en $ ÷ 1,025. Es una deducción: conviene comprobar 2 o 3 en la app de Korealy. Los 3 que no cuadran exacto: Anua Collagen Retinol (33,00), KLAIRS bálsamo labial (9,70) y KLAIRS parches (23,75).

Ejemplos: d'Alba Vita Toning 27 $ ≈ 26,34 €. KLAIRS BB 21 $ ≈ 20,49 €.

**Cuenta** (pedido de 1 unidad a España, regla de docs/REVISION_PRECIOS_3_DIAS.md):
- **26 productos pierden dinero incluso sin descuento.** Todos pesan 0,3 kg o más. El envío que paga la clienta no cubre lo que cobra Korealy (por ejemplo, 0,3 kg: cobramos 12,99 €; Korealy cobra 15 $ y hay que pagar el IVA del envío).
- Los otros 24 (0,2 kg) ganan 1,5–8 € sin descuento, pero con el código del 15 % se quedan por debajo de 1 €.
- Precio mínimo para ganar 1 € con el 15 %: columna `precio_minimo_propuesto` de docs/korealy_costes_3011_propuesta.csv. Ejemplo: d'Alba 39,15 → 46,95 €, aunque en otras webs está a 24–30 €.

## Hecho el 29-12 (Blanca eligió «subir envío desde 0,3 kg»)
1. **Los 50 productos del 30-11 estaban en el «Perfil general»** (la clienta pagaba 5,99 € hasta 200 g y 10,49 € hasta 500 g). Se han pasado las 72 variantes al perfil «Mirea · Korealy margen protegido», como el resto de Korealy. Comprobado en Shopify.
2. **Envío España del perfil de Korealy** (solo España; el resto de países no se ha tocado):

| Peso | Antes | Ahora | Korealy cobra (recibos dic-2026) |
|---|---:|---:|---|
| hasta 200 g | 7,99 | 7,99 | 6 $ |
| 201–300 g | 12,99 | **18,99** | 15 $ |
| 301–400 g | 14,99 | **19,99** | 16 $ |
| 401–600 g | 14,99 | **23,99** | ~19 $ (estimado) |
| 601–900 g | 22,99 | **29,99** | 24 $ |
| 901–1200 g | 22,99 | **32,99** | 26 $ (1,1 kg) |
| 1,2–2 kg | 29,99 | **42,99** | estimado |
| 2–3 kg | 39,99 | **54,99** | estimado |
| 3–5 kg | 59,99 | **79,99** | estimado |

Cada tramo cubre lo que cobra Korealy más el IVA del envío. De 1,2 kg en adelante no hay recibos: es una estimación (+10 $ por kg).
3. **Costes guardados** en las 72 variantes (coste $ = precio ÷ 1,45; € = $ ÷ 1,025). Comprobado en Shopify, 0 errores.

**Resultado:** sin descuento, los 50 productos ganan entre 1,54 € y 16,20 € por pedido de 1 unidad (antes 26 perdían). Con el código del 15 %, ninguno pierde, pero 41 ganan menos de 1 € (mínimo 0,08 €).
No se ha cambiado ningún precio de producto.

**Pendiente:**
- Comprobar 2 o 3 costes en la app de Korealy (sobre todo Anua Collagen Retinol, KLAIRS bálsamo labial y KLAIRS parches).
- El envío gratis desde 69 € en España también puede aplicarse a Korealy: en esos pedidos Mirea paga el envío entero.
- Otros países del perfil de Korealy: tarifas sin revisar con recibos.

## Importación Korealy del 29-12 (45 productos, 80 variantes)
- Blanca importó con subida del **60 %** (precio = coste $ × 1,6): heimish, TIRTIR, MUMUKI, THE WHOO, JUNGSAEMMOOL, Round Lab, KLAIRS, rom&nd, Huxley, Daeng Gi Meo Ri.
- Entraron en el «Perfil general» y sin coste. Hecho: las 80 variantes pasadas al perfil «Mirea · Korealy margen protegido» y coste guardado (coste $ = precio ÷ 1,6; € = $ ÷ 1,025). Comprobado en Shopify.
- Cuenta (1 unidad, España): sin descuento ganan entre 2,76 € y más; **con el código del 15 % todos ganan al menos 1,22 €**. Lista: docs/korealy_import_2912.csv.
- Hecho (29-12, segunda parte): los 45 traducidos al español (título, ficha, título y descripción SEO), etiquetas «Envío: Corea» y «K-beauty» añadidas, y metidos a mano en «Novedades de Corea» (44 → 89), «Nuevos de Korealy» (171 → 216) y «Novedades». Lista: docs/seo/titulos_es_korealy_2912.csv.
- Al traducir se corrigió: el champú Daeng Gi Meo Ri ya no promete frenar la caída del pelo (eso es de medicamento, no de cosmético); en rom&nd se quitó un tono (48 Cherry Glaze) que no está a la venta; en Round Lab se quitó texto basura del proveedor.
- Ojo: las colecciones «Novedades de Corea», «Nuevos de Korealy» y «Novedades» son manuales; los productos nuevos no entran solos.
- Pendiente: texto alternativo de las fotos sigue en «Product image»; comparar precios con otras webs en la revisión del 31-12.
- **Regla para próximas importaciones de Korealy: subida del 60 %, y avisar a Claude para pasarlas al perfil de Korealy y guardar el coste.**

## Envío gratis desde 69 € (revisado el 29-12)
- El descuento automático «Envío gratis España desde 69 €» (máx. 10,99 €) está CADUCADO: terminó el 27-12 a las 12:06 UTC. No hay ningún envío gratis activo ni tarifa gratis por importe en ningún perfil.
- La web ya no lo promete: portada y ficha dicen «Envíos con seguimiento · consulta tarifas antes de pagar».
- Cuenta para Korealy a 60 % con envío gratis en un carrito de 69 €: con un solo producto de 200 g se ganan unos 7 €; con 300 g se pierden unos 1,6 €; con 400 g unos 2,6 € (Korealy cobra 6 $ / 15 $ / 16 $). Con el código del 15 % se pierde más.
- Conclusión: no dar envío gratis en Korealy. Si se reactiva para el stock de España, excluir Korealy o limitarlo a tarifas de 7,99 € o menos.

## Código de bienvenida MIREA10 (29-12)
- 10 %, un uso por cliente, solo suscriptores de email, solo colección «Mirea · Descuentos elegibles (interno)» (sin Collective).
- Mínimo bajado de 50 € a 45 € a petición de Blanca. Comprobado en Shopify: «Compra mínima de 45,00 €».
- El margen por producto no cambia (es un porcentaje): Korealy a 60 % aguanta incluso el 15 %.
- Pendiente: la web promete «10 % en tu primera compra» sin decir «pedido mínimo 45 €» ni «no válido en algunos productos». Hay que añadirlo al texto del aviso y del pie (tema; sin permiso de edición desde aquí).
- Pendiente: Klaviyo rechaza la conexión; no se puede comprobar que el correo con el código se esté enviando.
