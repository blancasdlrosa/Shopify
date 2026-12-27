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
