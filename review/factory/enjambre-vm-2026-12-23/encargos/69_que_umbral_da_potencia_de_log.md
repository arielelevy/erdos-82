# Encargo 69 · ¿Qué umbral haría falta para `(log n)^{1+c}`?

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** Si la prueba diera `F(n) ≥ C log n` para `n ≥ N(C)`: qué forma de `N(C)` da `F(n) ≥ (log n)^{1+c}`
(respuesta esperada: `N(C) ≤ exp(C^{1/c})`; confirmala o corregila). Después, contra el Lean: qué parámetros
tendrían que ser polinomiales en `C` para llegar ahí, y cuáles hoy son exponenciales (lista con línea).

**Criterio.** `ESTADO: PROBADO` sólo con la cuenta completa escrita y cotejada contra el Lean línea por línea; `ESTADO: REFUTADO` con la obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/69_que_umbral_da_potencia_de_log.md`.
