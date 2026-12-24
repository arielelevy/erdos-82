# Encargo 55 · Lean: el tamaño de `D` en `C` dentro del recorte de 03

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Para qué.** El gate 14 aceptó `review/enjambre/_gate_lean/Flat03.lean` y dejó afuera el tamaño de `D` (y de `H`,
`σ`, `capL`) en términos de `C`: sin eso, «`1/ξ` en `exp₁`» depende de una lectura.

**Tarea.** Leé `Flat03.lean` y de dónde salen `D`, `H` y `σ` en `~/howe82/Conjectures/Erdos/P82/`. En `review/enjambre/_gate55/DenC.lean`,
importando `Part036`, probá cotas explícitas de `D`, `H`, `1/σ` y `1/ξ` como funciones de `C`, o decí en qué lema
la dependencia deja de ser explícita. Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`.

**Criterio.** `ESTADO: PROBADO` si el archivo compila con los tres axiomas habituales y el enunciado dice lo pedido; `ESTADO: REFUTADO` si el enunciado es falso, con el motivo; `ESTADO: PARCIAL` en otro caso, con el error de Lean o el paso que falta.

**Salida.** `review/enjambre/55_lean_D_explicita_en_03.md`.
