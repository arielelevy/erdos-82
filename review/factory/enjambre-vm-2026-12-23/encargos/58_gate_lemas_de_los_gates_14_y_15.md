# Encargo 58 · Gate: los lemas en Lean propios de los gates 14 y 15

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** Los gates 14 y 15 escribieron lemas nuevos en Lean (`review/enjambre/_gate14/`, `_gate15/`) que nadie
cotejó. Recompilá cada archivo con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`; para cada teorema nuevo: enunciado, axiomas (`#print axioms`), y si dice
lo que el informe del gate afirma en palabras. Buscá hipótesis de más que lo vuelvan vacuo.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si todo pasa; `ESTADO: REFUTADO` con el paso que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/58_gate_lemas_de_los_gates_14_y_15.md`.
