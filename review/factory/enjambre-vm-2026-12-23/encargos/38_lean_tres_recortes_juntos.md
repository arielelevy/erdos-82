# Encargo 38 · Un solo archivo Lean con los tres recortes, hasta el teorema final

**Plazo: 45 minutos.** Creá el informe a los 8 minutos y actualizalo cada tanto. Tanda 3 del enjambre, 24/12, objetivo `17442acd`.

**Tarea.** Hoy hay tres recortes de la prueba de Howe y otros que compilan por separado:
`review/enjambre/_gate_lean/Flat03.lean` (extracción simultánea), `Sparse02.lean` con la cadena de
`review/enjambre/_gate15/` (testigo logarítmico) y el lema local de `review/enjambre/_gate19/` (`b = b(C)` en
`tilt_window`). Nadie comprobó que valgan **a la vez**. Armá `review/enjambre/_gate38/Tres.lean`, que importe
`Conjectures.Erdos.P82.Part036`, use los tres y llegue a `Erdos82.F n / log n → ∞`.

**Reglas.** No edites `~/howe82/Conjectures/Erdos/P82/`. Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`. Terminá el archivo con `#print axioms` de cada teorema nuevo.
Si dos recortes no encajan (por ejemplo, el orden de `∃ D ξ` y `∀ M B` que marca el informe 16 §3), ése es el
hallazgo: mostrá el error de Lean y decí qué lema habría que reescribir.

**Además.** Si llegás, intentá el paso siguiente: un enunciado con el umbral **explícito** para uno solo de los
cuellos (`tilt_window`, Part008:1032), del tipo «para todo `n ≥ N₀(C)` …» con `N₀` escrito, en lugar de `∀ᶠ`.
Con que quede para ese lema alcanza.

**Criterio.** `ESTADO: PROBADO` si `Tres.lean` compila con los tres axiomas habituales y usa los tres recortes;
`ESTADO: PARCIAL` si usa dos; `ESTADO: REFUTADO` si son incompatibles, con el error.

**Salida.** `review/enjambre/38_lean_tres_recortes_juntos.md`.
