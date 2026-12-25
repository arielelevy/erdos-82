# Encargo 170 · Gate del veredicto de la línea 1

ESTADO: PASA como lectura, no como teorema. Con los recortes 02 y 03 no encontré ninguna altura sobre `exp₄`: ni en
las filas `exp₄`, ni en la muestra de 28, ni en los `∀ᶠ` de `Flat03.lean` y `Sparse02.lean`. Gate de un agente
(claude-sonnet-5-6), **no ciego** (ver al final). Sin VM, sin compilar, sin subagentes.

## Convención

`X = C⁵log⁶C`. «Altura `k`» es `n ≥ exp_k(O(X))`. Con `L = log n`: un umbral `L ≥ x` suma 1 a la altura de `x`, y un
umbral `log L ≥ x` suma 2. «≤ `exp₂`» incluye las constantes absolutas.

## Fuentes

`sha256sum -c review/2026-12-23/fuentes_sha256.txt` desde `.temp/A/p82`: 38 correctos, 0 fallas (`Part000`–`Part036`
y `P82.lean`).

## `Flat03.lean` y `Sparse02.lean`

`Sparse02.lean` no tiene ningún `∀ᶠ`. `Flat03.lean` tiene tres:

| Línea | Lema | Filtros leídos | Altura |
|---|---|---|---|
| 351 | `const_split` | `local_splits` con `τ = σ/2048`; `error_window` con `M+2`; `power_cost(σ/16384)`; `wide ≥ 4` | ≤ `exp₃` |
| 390 | `four_at_once` | `const_split`; `piece_dichotomy`; `power_cost(σ/1024)`, `power_cost(2ξ)` con `1/ξ = exp(poly C)`; `err < ρ`, `err < 1/1000` | ≤ `exp₃` |
| 547 | `pool_explicit` | `four_at_once`; `get_ordinary` | ≤ `exp₃` |

`pool_lemma_flat` no llama a `get_blocks`, `get_smalls`, `Extraction` ni `fixed_piece_rate`.

## Alturas de los parámetros, rehechas

- `D` del corte es `poly C`. `packet_rank_bound` (`Part033:551`) toma el logaritmo del umbral `exp(poly C)`.
- `1/ξ` tiene altura 1 (`xi_inv_le`, `Flat03.lean`). `capRate`, por lo tanto, también.
- El primer `m` de `parameters` es `2^{j+1}` con `j` de altura 1: altura 2. Entonces `δ = ξ/100/(m+1)` tiene altura 2.
- `u ≥ (12A+2ξ)/ξ` tiene altura 1.
- El segundo `g = 2^{j+1}` tiene altura 2 (`j` usa `log(1/δ)`, de altura 1).
- `η` de `choose_width` tiene altura 2. Con el recorte 02, `e^{2δ/α}` es polinomial en `1/δ`.
- `ρ` de `eventual_suite` (vía `far_constants`, `Part012:912`) es `σ/M` con `σ ~ αη²`: `1/ρ` tiene altura 2.

## Las 19 filas `exp₄` de 45 (las 16 de 116 son estas menos 000:142, 001:1371 y 003:995)

| Fila | De dónde sale | Mi altura |
|---|---|---|
| Part013:22 `envelope` | `tilt_window A ρ`: `log L ≥ (6A/ρ)^{1/56}` | `exp₄` |
| Part009:1834 `parameter_window`; Part008:1033 `tilt_window` | `log L ≥ (6A/η)^{1/56}` | `exp₄` en esa instancia |
| Part013:236, 249, 266, 274, 399, 414 | `log L ≥ (8·2^{d+1}a/δ)^{1/4}`, con `1/δ` de altura 2 | `exp₄` |
| Part008:946 `sender_log_small` | `log L ≥ 2C/ε`, con `ε = δ/200` | `exp₄` |
| Part008:1340, 1356; Part009:653 | pasan por `sender_log_small` con `C = u+1` y el `δ` chico | `exp₄` |
| Part009:1890, 1904; Part014:1526 | componen las anteriores | `exp₄` |
| Part003:995 `log_power_large` | genérico; la instancia mayor es la de `tilt_window` y `prior_density` | `exp₄` |
| Part000:142; Part001:1371 | enunciados que juntan toda la cadena | `exp₄` |

Coincido en las 19. No discrepo en ninguna.

## Las cinco del camino original (45 las dejó sin decidir; 102 las decide)

| Fila | Mi lectura en el camino original | Contra 102 |
|---|---|---|
| Part014:1865 `get_blocks` | incluye la tasa de `Extraction`; en el nivel más hondo `α` tiene altura 2: `exp₄` | coincide |
| Part014:1933 `get_smalls` | `power_cost ξ 2` con `1/ξ` de altura 3: `exp₄` | coincide |
| Part014:1931 | es una hipótesis, no un umbral propio | coincide |
| Part014:1200 `Extraction` | es una definición; vale lo que su instancia: `exp₄` | coincide |
| Part015:1540 `fixed_piece_rate` | `log n ≳ 4^j`, con `4^j` de altura 3: `exp₄` | coincide |

`pool_lemma` (`Part015:112`) llama a `get_smalls` con `m = 3` y `α = σ/1024`: de ahí las tres extracciones
encadenadas. Son alturas propias. Las filas que consumen ese `ξ` sí pasan de `exp₄` sin el recorte 03.

## `local_splits` (`Part014:1147`–`1154`): ≤ `exp₃`

El umbral es el `N` de `split`, o sea el de `direct_trials`. Las constantes de esa rama son `poly C` o `exp(poly C)`
(las escalas `d` de los primos `q`, con entropía `64q³`). Los filtros que extraje son potencias de `L`, o
`log L ≥ poly C`, o absolutos. El peor que vi es `coset_scales` (`Part033:1651`): `L ≳ 4^j` con `j = poly C`, o sea
`n` en `exp₂`. No vi un `log L ≥ exp(poly C)`, que haría falta para pasar de `exp₃`, ni un `log log L` con esa
constante. 46 lo dejó sin decidir; la conciliación dice `exp₃`. Doy una cota, no el valor exacto. No leí cada lema
auxiliar de `Part028`–`Part033`: de varios leí sólo las líneas de `filter_upwards`.

## Muestra de 28 filas

Regla, escrita antes de abrirlas: por cada uno de los siete rangos de los informes 20 a 33, tomar las líneas con `∀ᶠ`
del Lean del rango, ordenadas por (archivo, línea), sacar las 19 de `exp₄`, las cinco del camino original y
Part014:1147 y 1150; de las `n` que quedan, tomar las posiciones `⌊(k+½)·n/4⌋`, `k = 0…3`.

| Fila | Mi altura | `M_umbrales.md` |
|---|---|---|
| 000:2141 `strengthen` | sin umbral propio; no vi llamadores | NU: coincide |
| 003:795 `bank` | ≤ `exp₂` (se usa con `h₀ = 0`) | coincide |
| 003:1134 `budget` | genérico en `c`; no vi llamadores | ≤ `exp₂`: compatible, para `c` polinomial |
| 004:1535; 008:928; 008:1165; 008:1948 | ≤ `exp₂` | coincide |
| 009:1760 `dominates_log` | ≤ `exp₃` (`σ` de altura 2) | coincide |
| 012:94 `eventually_power` | ≤ `exp₂` (se usa con 82 y 820) | coincide |
| 012:961 `budget` | ≤ `exp₃` | coincide |
| 012:1764 `nClass_bound` | ≤ `exp₂` | coincide |
| 012:2082 `eventually_allowed` | `log L ≥ 64/ξ`: `exp₃` con `1/ξ` de altura 1 | coincide |
| 014:1266 `power_cost` | `log n ≳ 1/α`; con 03, ≤ `exp₂` | coincide |
| 015:65 `get_ordinary` | ≤ `exp₃` (`B = 83`, `M = 1100`, absolutos) | coincide |
| 032:1982; 033:597 | ≤ `exp₂` en la instancia; el segundo es umbral en `D` | NU: coincide |
| 028:1592; 029:837 | genéricos; no superan `exp₃` | `exp₃`: compatible |
| 028:1979; 029:551; 030:174; 030:310; 030:418 | ≤ `exp₂` | coincide |
| 030:624 `pretrial_eventually` | hipótesis heredada | coincide |
| 034:102; 034:320 | el `∀ᶠ` externo es en `d` o `D`, no en `n` | NU: coincide |
| 035:1694; 035:1844 | absolutos | coincide |

No encontré ninguna altura subestimada.

## Qué no cubre

- **No fue ciego.** Antes de este encargo ya había leído 45, 116, `M_umbrales.md` y el §2.5 de 102. `AGENTS.md`
  trae además el resumen. Rehíce las alturas desde el Lean, pero sabiendo el resultado esperado.
- No releí las 249 filas: sólo las de arriba. Una altura mal leída fuera de la muestra, y coincidente en los dos
  lectores, no la detectaría.
- No compilé nada. No comprobé que `Flat03.lean` compile; eso es del gate 14.
- Las alturas no están en el Lean: la prueba da `∀ᶠ` sin `N(C)` explícito. **Es lectura, no teorema.**
- No dice nada de `c` ni de una tasa con `log₄`.
