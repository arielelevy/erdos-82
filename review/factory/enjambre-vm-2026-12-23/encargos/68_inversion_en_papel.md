# Encargo 68 · La inversión `N(C)` → tasa, con todos los pasos

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** Escribí con todos los pasos, sin «es fácil ver»: si `F(n) ≥ C log n` para `n ≥ exp₄(K·C⁵log⁶C)` y todo
`C ≥ C₀`, entonces `F(n) ≥ c·log n·(log₄ n)^{1/5}/(log₅ n)^{6/5}` para `n ≥ n₀`. Decí si el exponente `6/5` del
`log₅` es exacto o se puede mejorar, y repetí la cuenta para umbrales `exp₃`, `exp₂` y `exp₁` de la misma forma.

**Criterio.** `ESTADO: PROBADO` sólo con la cuenta completa escrita y cotejada contra el Lean línea por línea; `ESTADO: REFUTADO` con la obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/68_inversion_en_papel.md`.
