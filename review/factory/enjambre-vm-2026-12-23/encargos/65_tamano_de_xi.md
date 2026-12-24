# Encargo 65 · ¿Puede `1/ξ` ser polinomial en `C`?

**Plazo: 30 minutos; el proceso se corta solo a las 13:34 UTC.** Creá el informe a los 5 minutos y actualizalo cada tanto. Tandas 5 a 8 del enjambre, 24/12, objetivo `17442acd`. En `review/enjambre/` de tu carpeta están los informes que otros frentes ya habían entregado cuando arrancaste; puede faltar alguno.

**Leer.** `review/enjambre/16_umbral_con_los_dos_recortes.md` y, en `~/howe82/Conjectures/Erdos/P82/`, las líneas citadas.

**Tarea.** Con el recorte de 03, `1/ξ ≤ 128·exp(2 log 2·(100·H·log 8·(1 + 16384·log 2·D/σ) + 1))`: exponencial en `H·D/σ`. Decidí si `depth = ⌈100·H·log 8/capL⌉` puede bajarse (otra norma, otra extracción) para que `1/ξ` sea polinomial en `H·D/σ`, y qué altura ganaría el umbral final.

**Criterio.** `ESTADO: PROBADO` sólo con la cuenta completa escrita y cotejada contra el Lean línea por línea; `ESTADO: REFUTADO` con la obstrucción probada; `ESTADO: PARCIAL` en otro caso.

**Salida.** `review/enjambre/65_tamano_de_xi.md`.
