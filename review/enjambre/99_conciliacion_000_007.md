# Encargo 99 · Conciliación de umbrales, Part000 a Part007

24/12/2026. Un agente (`claude-opus-5-6`), sin subagentes, en dos sesiones. **Sin gate.** Todo es lectura del código:
ninguna altura es un enunciado de Lean. Fuente: `~/howe82/Conjectures/Erdos/P82/`, sólo lectura; las líneas son de ahí.
`Flat03` es `_gate_lean/Flat03.lean`. **No fue ciego:** antes de decidir leí los informes 16, 45, 46 y 48.

Notación: `X = C⁵log⁶C`; altura `k` = `exp_k(O(X))`; altura 0 = polinomio en `C` acotado por `O(X)`; `L = log n`. Una
condición `L ≥ y` con `y` de altura `j` da `n ≥ exp_{j+1}`, y `log L ≥ y` da `exp_{j+2}`.

## Primero lo malo

**El resultado depende de qué `target` se mire.** Las dos tablas usan las alturas del informe 16, que son con los
recortes 02 (`choose_sparse` logarítmico) y 03 (extracción simultánea).

| Prueba | Filas `> exp₄` en el camino | Máximo |
|---|---|---|
| Con 02 y 03 (convención de las tablas 20 y 21) | **ninguna** | `exp₄` |
| `target` literal de Howe (Part036:261), sin recortes | **tres**: Part000:142, Part001:1371 y Part003:995 | `exp₇` (§4) |

El criterio del encargo dice «en el camino a `target`». Lo apliqué con los recortes, que es lo que las tablas miden.
**Tomado a la letra sobre Part036:261, daría REFUTADO**, por la lectura `exp₇` ya conocida, no por un hallazgo nuevo.

**Filas que siguen SIN DECIDIR: ninguna.** Las cuatro que venían así están decididas en §3.

## 1. Conteo

`grep -c "∀ᶠ"` da 6, 4, 3, 18, 4, 0, 0, 1 = **36**. Cada tabla trae 36 filas. Las 36 líneas de la tabla de §5 coinciden
una por una con las del `grep` (controlado por script). Las dos tablas marcan sin uso las mismas 10 filas. Repetí el
`grep -w` de `strengthen`, `eventually_good`, `eventually_rounded`, `ordinary_balance`, `fair`, `enlarged_sublinear` y
`eventually_ordinary_counts`, y coincide; para `Scale.budget`, un `grep` de «budget» en Part003–009 y 012–017 no muestra usos.

## 2. Discrepancias

- **Part003:995, `log_power_large`.** La tabla a pone `≤ exp₂` para las llamadas de su rango y avisa de `exp₄` en las de
  afuera; b pone `exp₄`. **Decido `exp₄`**, la peor llamada. El lema pide `log L ≥ max(x, 1)`, así que suma 2 a la
  altura de `x`. Son 11 llamadas en 8 lemas. En nueve, `x` es de altura 0 (`4`, `8`, `4A²`, `512A/c²`, `MA`, `A`, `2C'`).
  Quedan `6A/η` (Part008:1037) y `8·2^{d+1}a/δ` (Part013:238), las dos de altura 2 (§3.3).
- **Part000:142, `Exclusion`.** La tabla a la llama «no es umbral propio» y b, SIN DECIDIR. Es sólo rótulo: la decido en §3.4.
- **Part004:1718, `enlarged_sublinear`.** La tabla a la llama paramétrica y b, `≤ exp₂` condicional. Es la misma cuenta,
  `log L ≥ c/ε`, y no tiene llamadas.

No hay otra discrepancia de altura.

## 3. Las cuatro filas SIN DECIDIR

### 3.1 Part000:547, `SplitLemma`: `exp₃`

**Cadena:** `split_of_trials` (Part017:524) ← `direct_trials` (Part036:253) ← `trials_of_single` (Part035:2019) ←
`direct_strong` (Part035) ← `choose_types` + `direct_for_types` + `type_priority_cost` + `sample_growth`.
`SingleLists` no tiene filtros en su enunciado: vale para todo `n` que cumpla `Eligible`, `SelectionWindow` y `Pretrial`.

**Parámetros,** con elecciones mínimas:
1. `d_q` sale de `packet_log` (Part033:445): `d^{α/2} ≥ poly(C)`, con `1/α_q ≍ q³` (`entropyConstant = 64q³`, Part034:220;
   `eps`, Part005:606) y `q ≤ Q = O(C log C)`. Entonces `d_q = exp(O(C³log⁴C))`: altura 1.
2. `divisor = ∏(2d_q)!` (`fixedUnit`, Part034). `log divisor ≤ Σ 2d_q·log 2d_q = exp(O(C³log⁴C))`: `divisor` es de altura 2.
3. La escala binaria es `b(L) = ⌈D₀·τ^{−2/α₂}⌉`, con `D₀` de altura 1 y `α₂` absoluta. `reserve_large` (Part029:429)
   sólo pide a `D₀` un polinomio en `Q` y `1/ρ`.
4. `H(L) = (4b+2s)·divisor·b⁵` (`length`, Part029). Es `const·(log L)^p`, con `const` de altura 2 y `p` absoluto.
   En las dos llamadas, `1/τ` es `2048/σ` (`Flat03`) o `(log L)^{87}` (Part015:70, con `B = 83`).

**Umbrales:**
- **Filtros `Tiny`** (Part028–030, 032, 034, 035). Todos se reducen a `const·(log L)^p ≤ L^a`, con `p` y `a` absolutos.
  `const` es polinomial en `divisor`, `D₀`, `Q`, `A`, `1/ρ` y `1/σ`: los lemas `Tiny.mul`, `add`, `pow` y `rpow` sólo
  parten `a` en fracciones absolutas. Basta `log L ≥ O(log const) = exp(O(C³log⁴C))`. Eso da **`n ≥ exp₃`**, y es el máximo.
- **`densityCap^H`** (Part030:693) es una exponencial de `H`, pero sólo entra por su logaritmo, polinomial en `H` y `J`.
- **`tail_large`** (Part029:550) pide `log L ≥ 2·triangles(ρ/100)`, y `triangles θ = ⌈2/θ⌉` es de altura 0: `exp₂`.
- **Tests de primos `q ≥ 3`** (`coset_scales`, Part033:1649): `L ≥ 16·4^j·log(2/cos(π/q))`, con
  `j ≍ q³·rankRate·log q/σ = C¹¹·polylog C`. Da `n ≥ exp₂(C¹¹·polylog C)`. Supera a `exp₂(O(X))`, pero cabe en `exp₃(O(X))`.
- **`local_splits`** eleva el umbral a `1/(1−σ/16) < 64/63`: no cambia la altura.

### 3.2 Part000:557, `PoolLemma`: `exp₃` (con 03)

`pool_explicit` (`Flat03`) junta `four_at_once` y `get_ordinary`. Leí todos sus filtros:

| Filtro | Pide | Altura en `n` |
|---|---|---|
| `local_splits`, dos llamadas | §3.1 | `exp₃` |
| `power_cost` con `2ξ`, `σ/1024`, `σ/16384` | `log n ≥ c/ξ`, con `1/ξ` de altura 1 | `exp₂` |
| `error_window`, `step_cost` | `log log n ≥` constante absoluta | `≤ exp₂` |
| `err_vanishes`, dos veces | `(log log n)^M ≥ log(1/ρ)` | `≤ exp₂` |
| `piece_dichotomy`, `affine_tiles` | `log n ≥ c/σ` | `exp₁` |
| los de `σ` en `get_ordinary` | `log log n ≥ 32/σ` | `≤ exp₂` |
| `reassembly_budget` (Part015:1836) | `log log n ≥ O(b log b)`, `b = O(D/σ) = O(X)` | `exp₂(O(X log X))`, dentro de `exp₃` |

La última fila explica una diferencia entre las tablas de Part015 (`exp₃` contra `exp₂`): el argumento pasa a `X` por un logaritmo.

### 3.3 Part001:1371, `SampleConstruction`: `exp₄` (con 02 y 03)

`construct_sample` (Part017:544) es la intersección de tres filtros:

1. **`bank_preparation`**: `exp₃`. `Bank.scaled` es absoluto; `tuningA` pide `log log n ≥ 8/ξ` y `tuningB`, `log L ≥ c/ξ`.
2. **`eventually_matrix`**: `exp₃`. `eventually_allowed` pide `log L ≥ 64/ξ` y `32/ξ`; `scaled_words(1/16)` es absoluto.
3. **`Post.parameters`** (Part014:1526): `exp₄`. Con `1/ξ` y `1/l` de altura 1:
   - `m = 2^{j+1}`, `j ≍ (D/ξ)·log(D/ξ)`: altura 2. `δ = ξ/800/(m+1)`: `1/δ` de altura 2. `g`: altura 2.
   - Con 02, `T = 40000·log(1+4000A/δ)` es de altura 1 y `e^T`, de altura 2. Por eso `1/η` y `1/σ_w` son de altura 2
     (Part009:1800–1802) y `1/ρ` también (`far_constants`, Part012:912: sólo productos y cocientes).
   - Piden `log L ≥` altura 2, o sea `exp₄`: `tilt_window` con `η` y con `ρ`, `prior_density` y `pattern_uniform`.
   - Los demás piden `L ≥` altura 2 o `log L ≥` altura 1: `exp₃`. Incluye `eventually_select` con `e = ξ/(4A)`, que 16
     dejó sin decidir: `eventually_room` (Part011:2045) pide `log K ≥ 100/e`, con exponentes absolutos.

Para los filtros de Part008 y Part009 que no abrí tomo la altura en la que coinciden sus dos lectores (`M_umbrales.md`).

### 3.4 Part000:142, `Exclusion`: `exp₄` (con 02 y 03)

`exclude` (Part001:1378) toma `n₀`, el umbral conjunto de §3.2 y §3.3, y pide `N ≥ n₀²`, `reservoir` y `N > 1`. El
cuadrado duplica `log n₀` y no cambia la altura. Queda `max(exp₃, exp₄, exp₁) = exp₄`.

## 4. Las mismas filas sin recortes

- `get_smalls` (Part014:1931) se llama con `m = 3` y hace tres extracciones. Cada una da
  `ξ_{i+1} = 1/(128·4^j)` con `j ≍ D/α_i` (Part015:1539 y 1713), y `α_{i+1} ≤ ξ_{i+1}/8`. Las alturas de `1/ξ₁`, `1/ξ₂` y
  `1/ξ₃` son 1, 2 y 3. Como `ξ` es el mínimo, `1/ξ` es de altura 3.
- Entonces `m`, `1/δ` y `g` son de altura 4. Con el `α = δ²/(8·10⁷A)` original, `T = 2δ/α ≍ A/δ` es de altura 4 y `e^T`, de
  altura 5. `tilt_window` pide `log L ≥ 6A/η`, de altura 5: **`n ≥ exp₇`**.
- Con un solo recorte, la misma cuenta da `exp₆` (sólo 02) y `exp₅` (sólo 03).
- Suben Part000:142, Part001:1371 y Part003:995. Las otras 33 filas no pasan de `exp₄`. En particular `PoolLemma` original
  pide `log n ≥ c/ξ`, que es `exp₄`; su rama `SplitLemma` recibe un `1/τ` de altura hasta 2, que entra como constante en
  los `Tiny` y no pasa de `exp₃`.

## 5. Tabla única (con 02 y 03)

«Absoluta»: el umbral no depende de `C`, aunque el número sea enorme. «Los dos»: coinciden las tablas 20 y 21.

| Archivo | Línea | Lema | Altura en `n` | Quién decidió | Camino |
|---|---|---|---|---|---|
| Part000 | 142 | `Exclusion` (def) | `exp₄` | yo (§3.4) | sí |
| Part000 | 547 | `SplitLemma` (def) | `exp₃` | yo (§3.1) | sí |
| Part000 | 557 | `PoolLemma` (def) | `exp₃` | yo (§3.2) | sí |
| Part000 | 2136 | `strengthen`, hipótesis | no es umbral en `n` | los dos | no |
| Part000 | 2138 | `strengthen`, conclusión | no es umbral en `n` | los dos | no |
| Part000 | 2141 | `strengthen`, `have h` | no es umbral en `n` | los dos | no |
| Part001 | 1290 | `Rich.scales` | `≤ exp₂` (es `exp₁`) | los dos | sí |
| Part001 | 1325 | `Rich.reservoir` | `≤ exp₂` (es `exp₁`) | los dos | sí |
| Part001 | 1371 | `SampleConstruction` (def) | `exp₄` | yo (§3.3) | sí |
| Part001 | 1612 | `Matrix82.eventually_scale` | `≤ exp₂` (absoluta) | los dos | sí |
| Part002 | 404 | `grid_asymptotic` | `≤ exp₂` (absoluta) | los dos | sí |
| Part002 | 428 | `eventually_error` | `≤ exp₂` (absoluta) | los dos | sí |
| Part002 | 461 | `eventually_good` | `≤ exp₂` (absoluta) | los dos | no |
| Part003 | 752 | `Scale.matrix` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 795 | `Scale.bank` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 822 | `eventual_lift` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 833 | `eventually_rounded` | `≤ exp₂` (absoluta) | los dos | no |
| Part003 | 859 | `bit_error` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 872 | `eventually_rounded_balanced` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 904 | `eventually_uniform_words` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 915 | `scaled_words` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 995 | `log_power_large` | `exp₄` en la peor llamada | yo (§2) | sí |
| Part003 | 1094 | `budget_strict` | `≤ exp₂` | los dos | sí |
| Part003 | 1134 | `Scale.budget` | `≤ exp₂` | los dos | no |
| Part003 | 1168 | `edit_scales` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 1184 | `test_bound` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 1215 | `variance_small` | `≤ exp₂` (absoluta) | los dos | sí |
| Part003 | 1249 | `finish_budget` | `≤ exp₂` | los dos | sí |
| Part003 | 1280 | `ordinary_balance` | `≤ exp₂` si `M` es de altura 0 | los dos | no |
| Part003 | 1321 | `Post.fair` | `≤ exp₂` (absoluta) | los dos | no |
| Part003 | 1341 | `eventually_numeric` | `≤ exp₂` | los dos | sí |
| Part004 | 1535 | `Bank.trial_estimates` | `≤ exp₂` (absoluta) | los dos | sí |
| Part004 | 1605 | `Scale.slots` | `≤ exp₂` (absoluta) | los dos | sí |
| Part004 | 1697 | `Bank.scaled` | `≤ exp₂` (absoluta) | los dos | sí |
| Part004 | 1718 | `enlarged_sublinear` | `≤ exp₂` si `1/ε` es de altura 0 | los dos | no |
| Part007 | 1075 | `eventually_ordinary_counts` | `≤ exp₂` | los dos | no |

**Recuento:** 28 `≤ exp₂`, 2 `exp₃`, 3 `exp₄`, 3 que no son umbral en `n`. Total 36. Treinta y una acordadas por los dos
lectores y cinco decididas por mí. Las 10 sin uso se pueden sacar del máximo.

## Qué queda probado

Como lectura, sin gate: las 36 filas tienen altura, y con 02 y 03 ninguna supera `exp₄`. Los cinco pasos que decidí llevan
la cuenta en §2 y §3. Coinciden con lo que ya había decidido el informe 45 para esas mismas filas, que leí antes.

## Qué no

- No es un teorema. `K`, `u`, `j`, `d_q` y `D₀` salen de existenciales (`.exists`, `exists_nat_gt`); las alturas suponen el
  testigo mínimo.
- `D/σ ≍ X` y `D₀` de altura 1 los tomo del informe 48, que los rehízo desde el Lean.
- No abrí todos los filtros de Part008 y Part009 (§3.3), ni las pruebas de las 31 filas acordadas, salvo `log_power_large`.
- «Camino» es por `grep` del nombre, no por el grafo de dependencias de Lean.
- 02 y 03 juntos: el informe 38 dice que compilan hasta el teorema final, también con el recorte 01. No lo recompilé.

## Primer paso que falla o falta

Con los recortes no falla ninguno. Falta cambiar los `.exists` de Part035 (`choose_prime_scale`, `choose_fixed`,
`choose_binary`) por cotas explícitas: sin eso, «altura» describe una elección posible y no el término compilado.

## Siguiente paso concreto

1. En `M_umbrales.md`, decir en la cabecera que 142, 1371 y 995 son `exp₄` sólo con 02 y 03, y `exp₇` en el `target` original.
2. Gate del otro modelo sobre §3.1, en especial que todos los exponentes `p` y `a` de los `Tiny` sean absolutos.

ESTADO: PROBADO — con los recortes 02 y 03, y sólo como lectura sin gate, las 36 filas tienen altura y ninguna supera `exp₄`; en el `target` literal sin recortes, tres filas (Part000:142, Part001:1371 y Part003:995) llegan a `exp₇`.
