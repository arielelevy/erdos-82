# Encargo 48 · Gate: la tabla de alturas de parámetros del informe 16

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Para qué.** Las catorce tablas de umbrales (informes 20 a 33) usan la tabla de alturas del informe 16 §1: `1/ξ`,
`m`, `1/δ`, `g`, `T`, `1/η`, `1/ρ`, `u`, `b`, `d`, `D`, `H`, `σ`. Si una altura está mal, todas las tablas heredan el error.

**Tarea.** Parámetro por parámetro: dónde se elige en `~/howe82/Conjectures/Erdos/P82/` (archivo y línea de la definición o del `obtain`),
de qué depende, y su altura como `exp_k(O(X))` con `X = C⁵log⁶C`, con los recortes de 02 y 03 aplicados. Rehacé cada
cuenta desde el Lean; no copies la del 16. Marcá las que no coincidan y qué filas de las tablas cambiarían.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si todo pasa; `ESTADO: REFUTADO` con el paso que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/48_gate_alturas_de_parametros.md`.
