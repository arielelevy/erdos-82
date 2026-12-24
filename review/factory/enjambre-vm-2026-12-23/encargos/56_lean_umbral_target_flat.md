# Encargo 56 · Lean: el umbral `exp₅` del informe 03, explícito

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** El informe `review/enjambre/03_tasa_get_smalls.md` lee un umbral `exp₅` en `n` para `target_flat`
(`review/enjambre/_gate_lean/Flat03.lean`). En `review/enjambre/_gate56/Umbral03.lean`, importando `Part036`,
seguí la cadena de `∀ᶠ` de `four_at_once` a `target_flat` y probá una versión con `N₀` explícito de al menos el
primer eslabón; para los demás, la lista con su línea y su altura leída. Compilá con `bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh <archivo>`.

**Criterio.** `ESTADO: PROBADO` si el archivo compila con los tres axiomas habituales y el enunciado dice lo pedido; `ESTADO: REFUTADO` si el enunciado es falso, con el motivo; `ESTADO: PARCIAL` en otro caso, con el error de Lean o el paso que falta.

**Salida.** `review/enjambre/56_lean_umbral_target_flat.md`.
