---
type: "resumen"
status: "current"
summary: "Hay una prueba formal ajena de #82 (Howe y otros) que compila, recompilada el 23/12/2026 con gate de un agente. Es cualitativa: siguen abiertas una tasa explícita y F(n) ≥ n^c."
tags: ["Ramsey", "Q₀", "Lean", "tasa"]
sources: ["AGENTS.md", "MAPA.md", "review/2026-12-23/B_recompilacion.md", "review/2026-12-23/GATE_coordinadora.md", "review/2026-12-23/GATE_L.md"]
id: "estado-erdos82"
fecha: "2026-12-23"
tema: "Erdős #82 y estado de la cota inferior"
procedencia: "Coordinadora de Factory del objetivo 2f665948 (claude-fable-5-2), 23/12/2026, desde las cabeceras de AGENTS.md y MAPA.md"
valido_desde: "2026-12-23"
revisar_el: "2027-01-23"
---

# Erdős #82 y estado de la cota inferior

F(G) es el orden del mayor inducido regular. f(n) es el mínimo de F(G) sobre los grafos de orden n. La conjetura pide f(n)/log n → ∞.

Estado al 23/12/2026, según las cabeceras de `AGENTS.md` y `MAPA.md`:

- **Prueba formal ajena.** Howe, Huffman, Kohlmeyer y Kruer tienen una prueba en Lean de F(n)/log n → ∞. Se recompiló en erdos4 con Lean 4.36.0 y usa sólo `propext`, `Classical.choice` y `Quot.sound`. El enunciado se cotejó con `formal-conjectures`.
- **Límites de esa verificación.** Lo recompilado es un port público, no el original. No hay artículo ni revisión por pares. El gate es de un agente.
- **Es cualitativa.** No da tasa. Siguen abiertas una tasa explícita y F(n) ≥ n^c. El techo O(√n) no cambia. La tasa leída de la prueba es una lectura candidata, no un teorema, y quedó sin decidir.
- **Q₀** pide, en un regular de orden m, un inducido regular de orden ω(log m) que evite un vértice dado. Quedó probada como corolario (`Q0.lean`). El filtro Q₀ ⇒ #82 queda sin objeto; TR no se probó.
- **Lo propio.** Las hipótesis 4.1 y 4.3 de la v2 del paper y la nota N (F(G) ≥ c√n en el modelo aleatorio, con c sin calcular) están probadas en notas internas. Cada una tiene un gate local y un segundo gate de una sesión en la nube (`review/nube/`), los dos de un agente. **El gate multiagente no está cumplido** y nada de eso sale del repo.

Informes en `review/2026-12-23/`.

Reemplaza la versión del 10/12/2026, que daba #82 por abierto.
