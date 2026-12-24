# Encargo 07 · Potencia en el caso mínimo: `F(R − v)` con `R` transitivo

**Pregunta.** Sea `q(m)` el mínimo de `F(R − v)` sobre los regulares `R` de orden `m` y sus vértices `v`. Hoy se sabe
`q(m) = ω(log m)` sin tasa, y cotas de orden `√m` o mayores en tres clases. ¿Vale `F(R − v) ≥ m^c` para todo `R`
transitivo en vértices, o al menos para todo grafo de Cayley?

**Leer.** `review/2026-12-23/F_Q0_y_techo.md` (tabla de distancias), `documentos/objetivo_2026-11-13/B/INFORME.md` y
`TABLAS.md` (SRG, arco-transitivos, Cayley abeliano de orden compuesto, censo de circulantes primos), y
`documentos/objetivo_2026-11-13/A/INFORME.md` (techo `m^{2/3+δ}`).

**Decidir.**
1. Qué argumento da cada cota conocida y dónde usa la hipótesis extra (arco-transitividad, orden compuesto).
2. Circulantes de orden primo: es el caso que el censo deja peor (`p = 19`, `8 < 9`). Probá una cota `p^c`, o
   construí una familia donde `F(R − v)` crezca más lento que toda potencia.
3. Cayley no abeliano y transitivo general: qué se extiende y qué no.
4. Si sale una cota, da el exponente y de qué depende. Si sale una familia mala, da su orden de crecimiento.

**Criterio.** PROBADO o REFUTADO sólo con prueba completa para la clase enunciada; si no, PARCIAL con el caso abierto.

**Salida.** `review/enjambre/07_potencia_regular_menos_vertice.md`.
