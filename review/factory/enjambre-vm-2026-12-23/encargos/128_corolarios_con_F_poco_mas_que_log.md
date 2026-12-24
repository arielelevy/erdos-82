# Encargo 128 · B₂, E₁ y (P) cuando `F ≤ ω(n)·log n`

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** Los corolarios «si `F ≤ K log n`…» de B₂, E₁ y (P) (`review/2026-12-14/caminos/`) son vacuos para `n`
grande desde que se sabe `F(n)/log n → ∞`. Re-enunciá cada uno con la hipótesis `F(G) ≤ ω(n)·log n`, `ω → ∞`
lento: qué conclusión sale, con qué dependencia de `ω`, y hasta qué `ω` la conclusión no es trivial.

**Criterio.** `ESTADO: PROBADO` sólo con la cuenta completa escrita y cotejada contra el Lean línea por línea; `ESTADO: REFUTADO` con la obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/128_corolarios_con_F_poco_mas_que_log.md`.
