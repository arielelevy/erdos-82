# Encargo 56 · Lean: el umbral `exp₅` del informe 03, explícito

Autor: un agente (Fable 5.2), sin gate. `~/howe82` existe y se usó sólo para leer y como biblioteca compilada.
Archivo: `review/enjambre/_gate56/Umbral03.lean` (importa `Part036`); salida en `_gate56/Umbral03.log`.

## Qué queda probado

Compila con los tres axiomas habituales (ver «Resultado de Lean»). Enunciados del archivo:

1. `power_cost_explicit`: para `α > 0`, `K > 0` y todo `n : ℕ` con `n ≥ exp(2 log K / α)`,
   `K · power n α ≤ power n (α/2)`. Es `power_cost` (Part014:1265) sin `∀ᶠ`.
2. `err_lt_explicit`: para `M > 0`, `0 < ε < 1` y todo `n ≥ exp(exp((log(1/ε))^{1/M} + 1))`, `err n M < ε`.
   Es `err_vanishes` (Part015:1551) sin `∀ᶠ`.
3. `four_elementary_explicit`: con
   `N0 ρ σ M H D = max(2, e^{2 log 4/(σ/1024)}, e^{2 log 6/(2ξ)}, e^{e^{(log(1/ρ))^{1/M}+1}}, e^{e^{(log 1000)^{1/M}+1}})`
   y `ξ = xi H σ D` (definición copiada literal de Flat03.lean:305-309), para todo `n ≥ N0` valen a la vez los cinco
   filtros elementales que `four_at_once` pone en su `filter_upwards` (Flat03.lean:404-408): `1 < n`, los dos
   `power_cost` y los dos `err_vanishes`. Cuantificadores: todo `0 < ρ < 1/4`, `σ > 0`, `M > 0`, `H`, `D` reales.

Altura del eslabón probado: el término dominante es `exp(log 6/ξ)`; con `xi_inv_le` (Flat03.lean:316, ya compilado
ahí) `1/ξ ≤ 128·exp(O(H·D/σ))`, o sea `N0 ≤ exp₂(O(H·D/σ))` en `D`. Coincide con la fila «`power_cost` con `ξ`:
`exp₂`» del informe 03.

## Qué no

- **No hay `N₀` explícito para `four_at_once` entero, ni para `target_flat`.** De los siete filtros de
  `four_at_once` se hicieron los cinco elementales; faltan `hsplit` (`const_split`) y `piece_dichotomy`.
- **`N0` es explícito en `D`, no en `C`.** `D` sale de `const_split` → `local_splits` → `SplitLemma` con
  `obtain`/`.exists`; el término compilado no lo acota (misma salvedad que 03, l. 167). «`exp₂` en `C`» sigue siendo
  lectura (`D = C^{O(1)}` leído, no formalizado).
- El umbral `exp₅` del informe 03 **sigue siendo lectura candidata, no teorema**. Este encargo no lo sube ni lo baja.

## Eslabones restantes (línea y altura LEÍDA en el informe 03; no reverificadas acá salvo donde dice «leído acá»)

| # | Eslabón `∀ᶠ` | Dónde | Altura en `n` (lectura) | Estado |
|---|---|---|---|---|
| 1a | `eventually_gt_atTop 1`, `power_cost` ×2, `err_vanishes` ×2 | Flat03:404-408; Part014:1265; Part015:1551 | `exp₂` en `D` | **PROBADO acá** (compila) |
| 1b | `const_split`: `local_splits`, `error_window`, `power_cost (σ/16384) 6`, `wide_lim ≥ 4` | Flat03:361-363; Part014:1143, 1797 | `error_window`: `log log n ≥ 1+2log 2+√(2^M(3+log 2000))`, `exp₂` absoluto en `C` (leído acá); `local_splits`: `exp₁` más `SplitLemma` (`exp₃`, rama `direct_trials`, Part028–035) | ABIERTO (explicitable el trozo elemental; `SplitLemma` no) |
| 1c | `piece_dichotomy` | Part015:1562 | sin altura propia leída acá | ABIERTO |
| 2 | `pool_explicit`: `get_ordinary` | Flat03:555 | `exp₂` | lectura |
| 3 | `m = 2^{j'+1}` | Part013:397, Part008:417 | cantidad `exp₂` | lectura |
| 4 | `1/δ`, `g` | Part009:1134, Part014:1524 | cantidad `exp₂` | lectura |
| 5 | `tuningA`, `eventually_slack`, `ratio_lean`, `eventually_room`, `eventually_poly`, `sender_range`, `arc_loss_small` | Part008/009/014 | `exp₃` | lectura |
| 6 | `1/η` por `e^T` | Part009:1793 | cantidad `exp₃` | lectura |
| 7 | `prior_density` | Part013:235 | `exp₄` | lectura |
| 8 | `pattern_uniform` | Part008:1339 | `exp₄` | lectura |
| 9 | `gap_window`, `far_global_cost` | — | `exp₄` | lectura |
| 10 | `tilt_window` (`(log L)^56 ≥ 6A/η`), `envelope` | Part008:1032 | **`exp₅`** (cuello) | lectura |
| 11 | `conditional_limit`, `construct_sample` (cierre de `target_flat`) | Flat03:577-579 | no leído acá | ABIERTO |

## Primer paso que falla o falta

El primero que no se puede hacer explícito sin reescribir módulos de Howe es `hsplit`: `const_split` obtiene `D` y su
`∀ᶠ` de `local_splits`/`SplitLemma` por `obtain`, de modo que ni `D` ni ese umbral tienen testigo en el término.

## Siguiente paso concreto

Versión explícita de `error_window` (Part014:1797; su prueba ya da el umbral
`log log n ≥ 1 + 2 log 2 + √(2^M(3+log 2000))`) y de `wide_lim ≥ 4`, para cerrar el trozo elemental de 1b; después,
`tilt_window` (Part008:1032), que es el cuello y decide la altura.

## Resultado de Lean

`bash review/factory/enjambre-vm-2026-12-23/lean_suelto.sh review/enjambre/_gate56/Umbral03.lean`, Lean 4.36.0, contra
los módulos compilados de `~/howe82`. Primera corrida: un error (línea 42, un `rw` de `M⁻¹ * M` en
`err_lt_explicit`); corregido con `one_div_mul_cancel`. Segunda corrida, sin errores ni avisos
(`_gate56/Umbral03.log`, 24/12 16:51 UTC):

```
'Bounty.Regular82.Pool.power_cost_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounty.Regular82.Pool.err_lt_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Bounty.Regular82.Pool.four_elementary_explicit' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Sin `sorry`. Salvedades de alcance, que no cambian con la compilación: (i) `xi`, `capL` y `depth` están **copiadas** de
`Flat03.lean` (no es módulo importable); la igualdad con las de 03 es por lectura, texto idéntico. (ii) «Primer
eslabón» se tomó como los cinco filtros elementales de `four_at_once`, entre ellos el `power_cost` con `ξ` que 03
lista primero; `four_at_once` entero **no** tiene `N₀` (faltan 1b y 1c). (iii) `N0` depende de `D`, sin testigo en `C`.
(iv) Sin gate de otro agente.

ESTADO: PROBADO, sólo para el primer eslabón (los cinco filtros elementales de `four_at_once`, con `N0` explícito en `ρ, σ, M, H, D`, tres axiomas); el `exp₅` de `target_flat` sigue siendo lectura y los demás eslabones van listados, no probados.
