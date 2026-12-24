# Encargo 11 · Gate a ciegas: ¿los enunciados formales dicen lo que creemos?

**Tarea.** Revisión adversaria de la fidelidad de dos enunciados en Lean, no de sus pruebas: el teorema final de la
prueba de Howe, Huffman, Kohlmeyer y Kruer para el problema 82, y el corolario Q₀ del repo.

**Lectura ciega.** No abras `review/nube/`, ningún `GATE*.md` ni `gate_*.py`, ni `Gate.lean`, ni los informes A y B de
`review/2026-12-23/` (son los del cotejo anterior). De `AGENTS.md` leé sólo las reglas de trabajo, no la cabecera.

**Leer.** En `~/howe82`: `P82.lean`, el enunciado final (`Bounty.target` o como se llame) y **todas** las
definiciones de las que depende, hasta llegar a Mathlib. En el repo: el `Q0.lean` que haya en `review/2026-12-23/` y
la definición de Q₀ de `documentos/objetivo_2026-11-13/OBJETIVO.md` §3.2.

**Decidir.**
1. Qué dice el enunciado final, desplegando cada definición: qué es «regular», si el subgrafo es **inducido**, sobre
   qué tipo de grafos cuantifica, cómo se mide el orden y qué significa «`F(n)/log n → ∞`» en la formalización
   (filtro, base del logaritmo, casos `n` chico, grafo vacío, conjunto vacío).
2. Si alguna definición hace el enunciado más débil que el problema: por ejemplo, regular de grado 0 admitido de una
   forma que lo trivialice, subgrafo no inducido, o un `F` que no sea el mínimo sobre todos los grafos de `n` vértices.
3. Si hay `axiom`, `sorry`, `native_decide`, `unsafe`, `opaque` o `implemented_by` en los archivos del proyecto.
   Buscalo con `grep`; no recompiles.
4. Lo mismo para Q₀: si el enunciado de `Q0.lean` es el de OBJETIVO §3.2 y si de verdad se sigue del teorema final.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si los dos enunciados son fieles;
`ESTADO: REFUTADO` con la definición que falla; `ESTADO: PARCIAL` si no pudiste desplegar alguna.

**Salida.** `review/enjambre/11_gate_ciego_enunciados_lean.md`.
