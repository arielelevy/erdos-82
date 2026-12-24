# Encargo 01 · Tasa: la ventana de inclinación (`CBS.tilt_window`)

24/12/2026. Autor: frente 01 del enjambre (Claude Fable 5.2), solo, sin subagentes. **Sin gate.**
Lectura a mano del Lean en `~/howe82` (existe; sólo lectura). Nada formalizado ni recompilado.

**BORRADOR EN CURSO (primera hora).** Lo de abajo es lo leído hasta ahora; se reemplaza al avanzar.

## Leído en la fuente hasta ahora
- `tilt_window` (Part008:1032): para `A ≥ 1`, `η > 0`, eventualmente en `L`, todo `h` real con
  `|h − t/2| ≤ 3·tol(A,L)` cumple `|2h/t − 1| ≤ η`, con `t = senders L ≥ L/(log L)^24` y
  `tol(A,L) = AL/(log(AL))^80 ≤ A·L/(log L)^80`. La prueba usa sólo `(log L)^56 ≥ 6A/η` (56 = 80 − 24).
- La tolerancia `80` no nace en `tilt_window`: es el exponente `B` de `Series.eventually_scales` (Part012:9),
  llamado con `B = 80` (Part012:196). Ahí `δ = (log K)^{−B}`, `m ∈ [(log K)^{B+2}, 3(log K)^{B+2}]` bloques,
  `J = (log K)^{4B+5}`, `R = (log K)^{10B+20}`, `W = (log K)^{2B+2}`, `K = AL`.
- Los bloques salen de `Pool.Conclusion.ordinary` con `⌈(log log n)^B⌉` bloques, `B = 83`, y norma
  `exp(−(log log n)^M)`, `M = 1100` (Part001:1374).
- En `pool_lemma` (Part015:113) `D` y `ξ` salen de `get_smalls`/`get_blocks` y **no dependen de `B`**;
  `B` entra sólo en `get_ordinary` (Part015:62).

ESTADO: PARCIAL — borrador; falta revisar los lemas que dependen de `B` y `M`.
