# Encargo 125 · Refutador: no hay construcción con `F = o(√n)` en modelos con simetría

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Núcleo a matar.** «Existe un modelo de grafos aleatorios con dependencia (Cayley, geométrico, producto) con
`F(G) = o(√n)` a.a.s.»

**Tarea.** Mostrá que los candidatos naturales fallan: en Cayley, las órbitas y los subgrupos dan regulares
grandes (ver `review/enjambre/07_…`); en geométricos, las bolas; en productos, `F(G₁∗G₂) ≥ F(G₁)F(G₂)` (informe 13).
Enunciá la barrera más general que puedas probar.

**Criterio.** `ESTADO: REFUTADO` con el contraejemplo o el entierro que mata el núcleo; `ESTADO: PROBADO` si el núcleo sobrevive a todos tus ataques, diciendo cuáles; `ESTADO: PARCIAL` si no pudiste decidir.

**Salida.** `review/enjambre/125_refutador_construccion_bajo_raiz.md`.
