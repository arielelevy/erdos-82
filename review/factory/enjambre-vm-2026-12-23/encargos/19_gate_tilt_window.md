# Encargo 19 · Gate: sacar el cuello de `tilt_window` con `b = b(C)` (frente 01)

**Plazo: 60 minutos.** Creá el informe a los 10 minutos y actualizalo. Segunda tanda del enjambre, 24/12.

**Tarea.** Revisión adversaria de `review/enjambre/01_tasa_tilt_window.md` (de otro agente y de otro modelo). Dice
que el cuello de `CBS.tilt_window` (`Part008:1032`) se puede sacar tomando `b = b(C)`, y que queda PARCIAL porque no
leyó varios lemas. Leelos vos y decidí.

**Leer.** El informe 01 entero. En `~/howe82/Conjectures/Erdos/P82/`: `Part008` alrededor de `tilt_window`, y los
que el informe deja sin leer: los filtros de cada `Tiny.mono`, `explicit_prepared`, `selection_window`,
`mark_budget_eventually` y las hipótesis de `binary_test`. También `moment_window`, `gap_window` y `prior_density`.

**Decidir.**
1. Si `Trials` es uniforme en el sentido que el informe necesita. Es la condición de la que cuelga todo.
2. Para cada lema de la lista, qué umbral en `n` pide con `b = b(C)`, con archivo y línea.
3. Si `M` aparece sólo en el error de `RefSplit` y en un `cut`, como dice el informe.
4. Si es cierto que «con este recorte solo no se baja de `exp₆`» y cuál de `moment_window`, `gap_window` o
   `prior_density` manda.
5. Si se puede escribir el recorte en Lean: un archivo en `review/enjambre/_gate19/` que importe `Part036` y pruebe
   la variante de `tilt_window`. Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`.
   Con llegar al lema local alcanza.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si el recorte compila como lema local
y el punto 1 pasa; `ESTADO: REFUTADO` con el lema que lo impide; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/19_gate_tilt_window.md`.
