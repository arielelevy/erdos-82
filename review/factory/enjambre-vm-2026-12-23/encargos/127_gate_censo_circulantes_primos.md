# Encargo 127 · Gate parcial del censo de B: circulantes de orden primo

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Tarea.** El censo de `documentos/objetivo_2026-11-13/B/` sigue sin gate. Con instrumento propio (Python puro,
escrito por vos, sin abrir el código del autor en `codigo/objetivo_2026-11-13/`), y hasta cuatro núcleos y pocos
minutos: para cada circulante de orden primo `p ≤ 23` (y hasta 31 si da el tiempo), calculá `F(R − v)` exacto por
búsqueda exhaustiva con poda. Confirmá o refutá: el primer `p` con un circulante donde `F(R − v) < (p−1)/2` es
`p = 19`, conexión `±{2,4,5}`, con `8 < 9`. Pegá el script.

**Criterio.** Por punto: pasa, falla o no se pudo decidir. `ESTADO: PROBADO` si todo pasa; `ESTADO: REFUTADO` con el paso que falla; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/127_gate_censo_circulantes_primos.md`.
