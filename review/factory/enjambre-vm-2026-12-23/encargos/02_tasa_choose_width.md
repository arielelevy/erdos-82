# Encargo 02 · Tasa: el peso exponencial de `choose_width`

**Pregunta.** En `choose_width` aparece `η = δ/(800A(e^T + g))` con `T ≍ A/δ`. ¿Se puede reemplazar la cota `e^T` por
una polinomial en `1/δ`? Eso ahorraría una exponencial de la torre.

**Leer.** `review/2026-12-23/L_tasa_umbrales.md` (filas 4 y 5 y «Dónde se puede recortar», punto 2), `L_contraste.md`
y `GATE_L.md`. En el Lean: `Part009:1134–1148` (`Support82.choose_delta`, `choose_sparse`) y `Part009` cerca de la
línea 1793 (`Arc.choose_width`), más los lemas que consumen `η`.

**Decidir.**
1. Qué cantidad acota `e^T`, con su enunciado exacto, y si la cota es ajustada para lo que se usa después.
2. Si hay una cota polinomial válida, con qué hipótesis, y qué lemas aguas abajo habría que rehacer.
3. Qué umbral en `n` queda con ese cambio solo, y combinado con el del encargo 01 si aquél fuera posible.

**Criterio.** PROBADO si la cota nueva está demostrada y los consumidores revisados; REFUTADO si hay un ejemplo donde
la cantidad acotada es de verdad exponencial en `A/δ`; PARCIAL en otro caso.

**Salida.** `review/enjambre/02_tasa_choose_width.md`.
