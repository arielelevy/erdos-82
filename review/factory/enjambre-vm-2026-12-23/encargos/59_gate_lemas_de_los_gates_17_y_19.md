# Encargo 59 · Gate: los lemas en Lean propios de los gates 17 y 19

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** Los gates 17 y 19 escribieron lemas nuevos en Lean (`avg_deficit_le_sum`, `product_bound`, `no_bound`;
el lema local de `b = b(C)`), en `review/enjambre/_gate17/` o `_gate19/` si están, o pegados en sus informes.
Recompilá cada uno con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`; para cada teorema: enunciado, axiomas, y si dice lo que el informe afirma. En
`no_bound`, comprobá que el diseño `D` es fijo y que `|X|` es de verdad arbitrario.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si todo pasa; `ESTADO: REFUTADO` con el paso que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/59_gate_lemas_de_los_gates_17_y_19.md`.
