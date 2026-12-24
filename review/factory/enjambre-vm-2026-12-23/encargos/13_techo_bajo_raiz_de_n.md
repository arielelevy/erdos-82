# Encargo 13 · El otro lado de la brecha: ¿se puede bajar el techo de `√n`?

**Pregunta.** Se sabe `F(n) = O(√n)`. La nota N prueba que en el modelo aleatorio del borrador `F(G) ≥ c√n` a.a.s.,
o sea que ese modelo no baja de `√n`. ¿Qué tipo de construcción podría dar `F(G) = o(√n)`, y qué lo impide?

**Leer.** `review/2026-12-23/N_solapamiento_lineal.md` (qué usa del modelo), `F_Q0_y_techo.md`,
`documentos/objetivo_2026-11-13/A/INFORME.md` (techo `m^{2/3+δ}` con grados de spread ≤ 2) y lo que `MAPA.md` diga de
las construcciones de orden `√n`.

**Decidir.**
1. Por qué `√n` es el orden natural de los modelos aleatorios con grados dispersos: el argumento de primer momento
   que da el techo y el de N que da el piso, lado a lado, con las hipótesis de cada uno.
2. Qué familia de modelos queda fuera del piso de N: enumerá las hipótesis de N y, para cada una, qué modelo la viola.
3. Para los candidatos más prometedores (grados muy dispersos con correlaciones, productos, sustituciones, grafos
   algebraicos), una cuenta heurística de `F` y, si se puede, una cota probada.
4. Un enunciado de barrera, si sale: «todo modelo con tales propiedades tiene `F ≥ c√n`», con prueba.

**Criterio.** PROBADO para cada cota o barrera con demostración completa; el resto, PARCIAL, separando heurística
de prueba. No presentes una cuenta de primer momento como cota inferior.

**Salida.** `review/enjambre/13_techo_bajo_raiz_de_n.md`.
