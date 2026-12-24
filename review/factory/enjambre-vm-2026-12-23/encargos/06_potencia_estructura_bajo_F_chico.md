# Encargo 06 · `F(n) ≥ n^c`: qué estructura fuerza `F(G) < n^c`

**Pregunta.** Las reducciones del repo se escribieron bajo `F(G) ≤ K log n` y con `K` fijo hoy son vacuas para `n`
grande. ¿Cuáles sobreviven bajo la hipótesis `F(G) < n^c`, con `c > 0` chico, y cuál es el lema abierto más limpio
que daría una contradicción?

**Leer.** `documentos/caminos_nuevos_2026-12-14.md`, `review/2026-12-14/caminos/` (B₂, E₁, (P), `GATE_B2_E1.md`,
`GATE_P.md`), `review/2026-12-23/ramas_RV/` y la sección de descomposición modular de `MAPA.md`.

**Decidir.**
1. Punto de partida: una clique o un independiente son regulares, así que `F(G) < n^c` obliga a `hom(G) < n^c`.
   Escribí qué más obliga, con exponentes: densidad, cocientes primos, lejanía modular, ediciones.
2. Para B₂ simétrico, E₁ y (P): el enunciado cuantitativo exacto bajo `F(G) < n^c`, o el paso que deja de valer.
3. La cota de ancho modular `n ≤ (αω)^{log₂ s}`: qué tamaño de cociente primo fuerza cuando `α, ω < n^c`.
4. El lema que falta, escrito como enunciado cerrado sobre grafos primos lejos de toda estructura modular, y si se
   sigue de algo conocido para `c` chico.

**Criterio.** PROBADO para cada reducción reescrita con su prueba; PARCIAL para el resto, con el lema que falta.

**Salida.** `review/enjambre/06_potencia_estructura_bajo_F_chico.md`.
