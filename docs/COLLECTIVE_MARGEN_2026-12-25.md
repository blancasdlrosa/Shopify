# Collective · revisión de margen · 25-12-2026

## Cómo funciona el dinero en Collective
- El cliente paga el envío del proveedor (Collective Carrier Service). Mirea no paga envío, salvo en pedidos de 69 € o más a España con el descuento automático "Envío gratis España desde 69 €" (máximo 10,99 €).
- Los códigos MIREA10, BLANCA15 y MIREAPREMIUM10 **no se aplican** a Collective: solo valen para la colección "Mirea · Descuentos elegibles (interno)" (`mirea-descuentos-sin-collective`).
- El proveedor sincroniza sus precios y vuelve a poner los suyos (ya pasó el 23-10), así que **subir precios en Collective no sirve**. Las opciones reales son mantener u ocultar.
- Beneficio por venta = precio − IVA de la venta − comisión de pago (2,5 % + 0,25 €) − coste mayorista. Queda una duda: **¿se puede deducir el IVA del precio mayorista?**
  - **A (deducible)**: beneficio = (precio − coste) / 1,21 − comisión.
  - **B (no deducible, p. ej. recargo de equivalencia o sin factura con IVA)**: beneficio = precio × 0,8014 − 0,25 − coste.

## Margen por proveedor (precio mayorista sobre el precio de venta)
| Proveedor | Coste / precio | Con A | Con B |
|---|---|---|---|
| Casi todos (COSRX, TIRTIR, rom&nd, mixsoon, Round Lab, SKIN1004, Anua, medicube, VT, DECORTÉ, Cala…) | ≈ 0,675 | ganan ≥ 1 € desde ~5,15 € | ganan ≥ 1 € desde ~9,95 € |
| Mims, Natcare, &GLOW, aparatos LED (0,60–0,69) | 0,60–0,69 | ganan | ganan |
| Maymoo | 0,75 | ganan ≥ 1 € desde ~7 € | ganan ≥ 1 € desde ~24 € |
| MOOD Earplugs | 0,85 | ganan ≥ 1 € desde ~12,60 € | **pierden siempre** |
| sallunabeauty.com | 0,90 | ganan ≥ 1 € desde ~21,70 € | **pierden siempre** |
| JRL (cortapelos) | 0,75–0,90 | ganan | los de 0,90 pierden |

## Ganan menos de 1 € incluso en el caso A (candidatos a ocultar)
- MOOD Earplugs: Estuche con cremallera (6,36/7,95 €), Almohadillas XXS (5,95 €), Blackout antifaz (11,96 €, 0,93 €).
- sallunabeauty.com: Glutathione Serum Mist 19,50 · SKIN1004 Sleeping Pack 18,99 · Tocobo protector solar 16,50 · Tocobo mascarilla de labios 14,90 · Tónico Triple Colágeno 19,50 · Skin1004 Air-Fit Suncream 19,50 · Medi-Peel parches Peptide 9 19,50 · Medi-Peel Hyaluron parches 19,50. También las variantes de 6,50 € de las mascarillas en gel (PDRN y Kójico) y las de 18,50/18,99 € del set SKIN1004 Tone Brightening.
- Mascarillas sueltas: Ultra-low Molecular Hyaluronic Acid Mask 3,95 € · Some By Mi AHA BHA PHA Calming Mask 2,95 €.
- Maymoo: los dos productos de 5,00 €.

## Alcance
Revisados unos 600 productos con la etiqueta "Shopify Collective". La lista sigue (hay más páginas); se completa en la próxima revisión de 3 días. No se ha cambiado ningún producto de Collective.

## Actualización 25-12 (tarde): Blanca no está dada de alta
- Sin alta no se puede deducir el IVA. Qué régimen le toca al darse de alta (y si podrá deducirlo) lo tiene que decir un gestor; no se ha declarado ni presentado nada.
- Hay **6.858 productos de Collective activos**. Revisados: los 515 de menos de 10 €, sallunabeauty (25), MOOD (9), JRL (8) y unos 600 más de las primeras páginas.
- **93 productos ganan menos de 1 € incluso en el mejor caso (IVA deducible)**. Lista: `docs/collective_pierden_2512.csv`.
  - 54 de OH! beauty. 6 se venden **por debajo del coste** (p. ej. 8,95 € con coste 22,05 €; 1,19 € con coste 2,73 €). Otros 2 (Vanderbilt y Revlon Charlie Blue) tienen precio igual al coste.
  - 12 de Alvarez Gómez (2,50–3,75 €), 5 de Teaology, 8 de sallunabeauty, 3 de MOOD, 2 de Proraso, 1 de 4711, mascarillas de 2,95–4,95 € y la bolsa Maymoo de 5 €.
- No se han ocultado todavía: hace falta el sí de Blanca.
- Si al darse de alta **no** puede deducir el IVA, pierden dinero muchos más: todo lo que tenga coste ≥ 79 % del precio (perfumería Alvarez Gómez/4711/Brummel…, OH! beauty con margen 10–28 %, Maymoo por debajo de 24 €) y casi todo lo de menos de 10 €.
- Pendiente para la próxima revisión: los 1.387 productos de OH! beauty de 10–22 € (algunos tienen margen del 10 %) y el resto por encima de 10 €.
- Regalos a 0 € (Ceramine Aqua Mask, mixsoon 9 step trial kits): no se tocan; no generan pérdida.

**Para deshacer** (cuando se oculten): poner en ACTIVE los ids del CSV con `productUpdate(product:{id, status:ACTIVE})`.

## 27-12 · Subida de precios (Blanca: "no se ocultan, se suben precios")
- No se ha ocultado ningún producto.
- Regla: precio mínimo con el que queda **≥ 1 € de beneficio sin deducir el IVA** (caso prudente): (coste + 1,25) / 0,80145, redondeado hacia arriba a ,95. Nunca se baja un precio. Si el tachado quedaba por debajo del precio nuevo, se quitó.
- Los 93 productos tenían 98 variantes. Se leyeron precio y coste en vivo: 38 ya cumplían (alguien había subido precios desde el 25-12; por ejemplo, la Bolsa Maymoo a 12,95 € y Vanderbilt a 29,95 €). **Se subieron 60 variantes de 57 productos.** Comprobado en vivo: las 60 tienen el precio nuevo y no hubo errores.
- Ninguna tiene precio fijo en la lista de España (34062532945), así que allí siguen el precio base.
- Detalle y valores para deshacer: `docs/collective_subida_precios_2712.csv`.
- Ojo: el proveedor de Collective puede volver a sincronizar sus precios. Se comprueba en la revisión de cada 3 días.
- **Para deshacer:** `productVariantsBulkUpdate` con price = precio_antes y compareAtPrice = tachado_antes de cada fila.

## 27-12 · OH! beauty (10–22 €) · Subida de precios

Revisados los 1.387 productos activos de OH! beauty en Collective con precio entre 10 y 22 €.

- **Variantes subidas:** 462, en 413 productos. Ningún producto ocultado ni borrado.
- **Antes:** 14 variantes perdían dinero y 448 ganaban menos de 1 € por venta. Casi todas tenían el precio que pone el proveedor (coste/0,75).
- **Regla:** beneficio de 1 € o más por venta, sin deducir IVA, con comisión del 2,5 % y 0,25 €. El precio nuevo acaba en ,95 y nunca baja.
- **Subida media:** +7,7 %. El beneficio medio nuevo es 1,44 € por venta.
- **Precio tachado:** se mantiene si queda por encima del precio nuevo. Si no, se quita (85 casos), para no mostrar un "descuento" falso.
- **Subidas grandes:** 6 variantes cuyo coste ya era mayor o casi igual al precio. Por ejemplo, 17,95 → 32,95 con coste 24,48, y 19,95 → 30,95 con coste 22,95.
- **Precios fijos en España:** ninguno de los 413 productos tiene precio fijo en la lista de precios de España (34062532945), así que el precio nuevo es el que se ve.
- **Verificación:** las 10 tandas de cambios dieron 0 errores. Precios comprobados en la tienda: 100 variantes leídas una a una y una muestra de 41 de las tandas posteriores, todas correctas.
- **Deshacer:** `docs/collective_oh_beauty_subida_2712.csv` (precio y tachado de antes y de después).
- **Ojo:** si el proveedor sincroniza precios, puede volver a ponerlos. La revisión cada 3 días lo vigila.
- **Pendiente:** OH! beauty por encima de 22 € y el resto de proveedores de Collective.

## 27-12 · Collective de menos de 10 € · Subida de precios (caso sin deducir IVA)
- Revisados los 437 productos activos de Collective con precio de menos de 10 € (340 variantes con margen dudoso leídas en vivo).
- La tanda del 25-12 solo arregló los que perdían incluso con IVA deducible. Sin alta (IVA no deducible), muchos más ganaban menos de 1 €.
- **Subidas 282 variantes de 280 productos.** No se ha ocultado ninguno. Antes, 8 perdían dinero y 274 ganaban menos de 1 € por venta.
- Subida media: +1,17 € por variante (+15 %). Beneficio medio nuevo: 1,50 € por venta.
- 30 tachados quitados (quedaban por debajo del precio nuevo). Los demás tachados se mantienen.
- Ninguno tiene precio fijo en la lista de España (34062532945).
- **Comprobado en vivo:** las 282 variantes tienen el precio nuevo; ningún error en los 7 lotes.
- Detalle y valores para deshacer: `docs/collective_menos10_subida_2712.csv`.
- **Para deshacer:** `productVariantsBulkUpdate` con price = precio_antes y compareAtPrice = tachado_antes de cada fila.
- La primera tanda (60 variantes del 27-12) se volvió a leer: siguen con el precio nuevo, el proveedor no las ha revertido.
- **Pendiente:** Collective de 10–22 € de proveedores que no son OH! beauty (419 productos) y todo lo de 22 € o más (unos 5.000 productos, de ellos 1.756 de OH! beauty).

## 27-12 · Collective de 10 a 22 € (proveedores que no son OH! beauty) · Subida de precios
- Revisados los 419 productos activos de este grupo (todas sus variantes leídas en vivo, 5 páginas).
- La mayoría de marcas coreanas (coste ≈ 65–70 % del precio) ya ganaban más de 1 €, así que esas no se tocan.
- **Subidas 59 variantes de 39 productos.** No se ha ocultado ninguno. Antes, 53 de ellas perdían dinero y 6 ganaban menos de 1 €.
- Las peores: MOOD Earplugs (rebajados por debajo del coste) y un producto de sallunabeauty con variantes que perdían hasta 9 €.
- También 4 variantes donde el proveedor pone el precio igual al coste (10,80 / 18,00 / 25,20 / 16,80).
- Subida media: +2,87 € por variante (+14 %). Beneficio medio nuevo: 1,46 € por venta. 1 tachado quitado (quedaba por debajo del precio nuevo).
- Ninguno tiene precio fijo en la lista de España. 0 errores. Las 59 variantes comprobadas en vivo con el precio nuevo.
- Detalle y valores para deshacer: `docs/collective_10a22_subida_2712.csv`.
- **Aviso:** el producto 11238834340177 (sallunabeauty) muestra un tachado de 95 € en variantes de 23–30 €. Ya estaba así y no se ha cambiado, pero ese «descuento» parece exagerado; conviene revisarlo.
- **Pendiente:** todo lo de 22 € o más (unos 5.000 productos, de ellos 1.756 de OH! beauty).

## 28-12 · OH! beauty de 22 € o más · Subida de precios (caso sin deducir IVA)
- Revisados los 1.756 productos activos de OH! beauty en Collective con precio de 22 € o más (18 páginas, todas las variantes leídas en vivo).
- La mayoría (coste ≈ 55–70 % del precio) ya ganaban más de 1 € por venta y no se tocan.
- **Subidas 67 variantes de 65 productos.** No se ha ocultado ninguno. Antes, 34 perdían dinero y 33 ganaban menos de 1 € por venta.
- Las peores: un producto de 216,29 € que perdía 21,57 € por venta (ahora 244,95 €) y tres de 61,95 € que perdían 15,63 € (ahora 82,95 €). En ellos el proveedor pone un precio por debajo o muy cerca del coste.
- Subida media: +4,50 € por variante (+11 %). Beneficio medio nuevo: 1,47 € por venta (mínimo 1,09 €).
- 20 tachados quitados (quedaban por debajo del precio nuevo). Los demás tachados se mantienen.
- Ninguno tiene precio fijo en las listas de precios (España, UE e internacional).
- **Comprobado en vivo:** las 67 variantes tienen el precio nuevo; 0 errores en los 2 lotes.
- 10 variantes que parecían dudosas ganaban justo 1,01–1,05 €: se dejan como están.
- Detalle y valores para deshacer: `docs/collective_oh22_subida_2812.csv`.
- **Para deshacer:** `productVariantsBulkUpdate` con price = precio_antes y compareAtPrice = tachado_antes de cada fila.
- **Pendiente:** los demás proveedores de Collective de 22 € o más (unos 3.250 productos).

## 28-12 · Resto de proveedores Collective de 22 € o más · Subida de precios (caso sin deducir IVA)
- Revisados todos los productos activos de Collective de 22 € o más que no son de OH! beauty (30 páginas, todas las variantes leídas en vivo, también las de productos con más de 8 variantes).
- La mayoría ya ganaban más de 1 € por venta y no se tocan.
- **Subidas 1.298 variantes de 908 productos.** No se ha ocultado ninguno. Antes, 573 perdían dinero y 725 ganaban menos de 1 € por venta.
- Las peores: variantes caras donde el proveedor pone el precio casi igual al coste (una de 871,86 € con coste 818 € perdía 119,50 € por venta; ahora 1.022,95 €).
- Subida media: +5,16 € por variante (+7,9 %). Beneficio medio nuevo: 1,41 € por venta (mínimo 1,00 €).
- 9 tachados quitados (quedaban por debajo del precio nuevo). Los demás tachados no se han tocado.
- Ninguno tiene precio fijo en las listas de precios (España, UE e internacional).
- **Comprobado en vivo:** cada lote devolvió el precio nuevo de cada variante; 0 errores en los 19 lotes ni en el de tachados.
- Detalle y valores para deshacer: `docs/collective_otros22_subida_2812.csv`. En las filas con «sin cambio» el tachado no se tocó.
- **Para deshacer:** `productVariantsBulkUpdate` con price = precio_antes y compareAtPrice = tachado_antes de cada fila (en las filas «sin cambio», solo el precio).
- **Pendiente:** revisión de los 3 días (31-12) para ver si algún proveedor revierte precios.
