# Encargo 62 · `choose_depth`: ¿la profundidad puede ser logarítmica?

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Leer.** `review/enjambre/16_umbral_con_los_dos_recortes.md` y, en `~/howe82/Conjectures/Erdos/P82/`, las líneas citadas.

**Tarea.** `prior_density` (`Part013:235`) pide `(log L)⁴ ≥ 8·2^{d+1}·a/δ` con `d` de `choose_depth` (`Part008:417`). Decidí si `d` puede tomarse `O(log(1/δ))` con constante chica o `O(log log)`, de modo que `2^{d+1}` sea polinomial en `1/δ`. Leé la prueba de `choose_depth` y quién usa `d`.

**Criterio.** `ESTADO: PROBADO` sólo con la cuenta completa escrita y cotejada contra el Lean línea por línea; `ESTADO: REFUTADO` con la obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/62_cuello_choose_depth.md`.
