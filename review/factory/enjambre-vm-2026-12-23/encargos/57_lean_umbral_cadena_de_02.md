# Encargo 57 · Lean: el umbral de la cadena de `choose_sparse` (informe 02)

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** El gate 15 (`review/enjambre/15_gate_lean_choose_sparse.md`, carpeta `review/enjambre/_gate15/` si está)
confirmó que el testigo logarítmico llega al teorema final y dejó `exp₆` como lectura. En
`review/enjambre/_gate57/Umbral02.lean`, importando `Part036`, seguí la cadena `choose_sparse` → `choose_budget` →
… → `target` y probá con `N₀` explícito el primer `∀ᶠ` que dependa del testigo; listá el resto con línea y altura.
Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`.

**Criterio.** `ESTADO: PROBADO` si el archivo compila con los tres axiomas habituales y el enunciado dice lo pedido; `ESTADO: REFUTADO` si el enunciado es falso, con el motivo; `ESTADO: PARCIAL` en otro caso, con el error de Lean o el paso que falta.

**Salida.** `review/enjambre/57_lean_umbral_cadena_de_02.md`.
