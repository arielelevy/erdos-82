# Encargo 70 · El techo real de la interfaz `HasSample`

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** El gate 17 (`review/enjambre/17_gate_barrera_cuadratica.md`) da `k·t < (s+1)²` y `k < (s+1)^{4/3}` para
`HasSample`. Decidí cuál es el exponente óptimo: construí un ejemplo que alcance `k ≍ s^{4/3}` o bajá la cota.
Después traducí a `n`: con `s < (ξ/4)·log₂ n`, qué tasa máxima certifica la interfaz.

**Criterio.** `ESTADO: PROBADO` sólo con la cuenta completa escrita y cotejada contra el Lean línea por línea; `ESTADO: REFUTADO` con la obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/70_techo_real_de_HasSample.md`.
