# Encargo 61 · `tilt_window`: ¿es necesario un umbral `exp₄`?

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Leer.** `review/enjambre/16_umbral_con_los_dos_recortes.md` y, en `~/howe82/Conjectures/Erdos/P82/`, las líneas citadas.

**Tarea.** Decidí si **cualquier** prueba de un enunciado con la interfaz de `tilt_window` (`Part008:1032`) necesita `n ≥ exp₄(…)`, o si es una pérdida de la prueba escrita. Buscá el paso exacto donde aparece cada exponencial y si alguna es evitable con una desigualdad más fina (Chernoff en lugar de Chebyshev, unión más cuidadosa, etc.).

**Criterio.** `ESTADO: PROBADO` sólo con la cuenta completa escrita y cotejada contra el Lean línea por línea; `ESTADO: REFUTADO` con la obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/61_cuello_tilt_window_necesidad.md`.
