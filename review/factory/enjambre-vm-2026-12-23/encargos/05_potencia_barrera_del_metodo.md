# Encargo 05 · `F(n) ≥ n^c`: ¿qué le impide llegar a la prueba de Howe?

**Pregunta.** La prueba da `F(n) ≥ C log n` para todo `C`. ¿En qué paso el tamaño del inducido regular queda atado a
`log n`, y hay algún régimen de parámetros o cambio de arquitectura que dé `(log n)^{1+c}` o una potencia de `n`?

**Leer.** `review/2026-12-23/C_primera_mitad.md` y `D_segunda_mitad.md` (la arquitectura explicada), `E_tasa.md`,
`L_tasa_umbrales.md` y `F_Q0_y_techo.md`. En el Lean, el enunciado final (`P82.lean`, `Bounty.target`) y los lemas
donde se fija el tamaño del conjunto que se construye.

**Decidir.**
1. Dónde entra `L = log n` como tamaño: qué objeto tiene `Θ(L)` vértices y por qué no más.
2. Qué parte es de tipo Ramsey (conjuntos homogéneos de tamaño logarítmico) y qué parte es el ajuste de grados.
3. Un enunciado de barrera lo más preciso posible: «con esta arquitectura no se pasa de `X`», con prueba, o bien un
   cambio concreto que sí lo permitiría, con el primer lema que habría que demostrar.
4. Si el esquema da algo mejor en una clase restringida (por ejemplo, grafos sin conjuntos homogéneos de tamaño
   `n^ε`), decilo con cuantificadores.

**Criterio.** PROBADO si la barrera tiene demostración; PARCIAL si queda como diagnóstico con el paso señalado.

**Salida.** `review/enjambre/05_potencia_barrera_del_metodo.md`.
