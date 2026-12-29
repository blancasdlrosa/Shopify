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

**Pendiente de Blanca:** guardar los costes (72 variantes) y elegir cómo dejar de perder:
1. Subir los precios (50 productos), o
2. Subir el envío de Korealy desde 0,3 kg (un solo cambio que arregla los 26 que pierden).

No se ha tocado ningún precio ni ningún coste.
