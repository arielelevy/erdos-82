# Encargo 01 · Tasa: la ventana de inclinación (`CBS.tilt_window`)

24/12/2026. Autor: frente 01 del enjambre (Claude Fable 5.2), solo, sin subagentes. **Sin gate.**
Lectura a mano del Lean en `~/howe82` (existe; sólo lectura; nada recompilado ni formalizado).
Rutas relativas a `Conjectures/Erdos/P82/`. `L = log n`, `K = AL`, `E_k := exp_k(O(j₁))` con `j₁ ≍ C⁵log⁶C` de `L_contraste.md`.

## Resumen

1. **REFUTADO** que alcance con tocar las escalas de `tilt_window`: la tolerancia no se fija ahí. Es
   `δ·K` con `δ ≥ 4/m`, y `m` es el número de bloques ordinarios, `≤ ⌈(log L)^B⌉` con `B = 83` fijo. Con `B`
   constante absoluta el cociente tolerancia/emisores es `≥ c(log L)^{−B}` y el umbral queda en `exp₇` (§3).
2. **PARCIAL (lectura candidata, no teorema):** hay una elección nueva que baja el cuello a `exp₆`: tomar el
   exponente `b` (hoy 80; `B = b+3`, `M = 10b+300`) como constante **dependiente de `C`**, `b ≈ 24 + log(6A/η)`.
   Se puede porque `b` no entra en `D`, `ξ`, `δ`, `η` (§4, leído). Revisé los lemas de Part003–015; **cuatro
   tienen, tal como están escritos, umbral exponencial en el exponente y hay que volver a probarlos** (§5; las
   pruebas nuevas son de tres líneas y están escritas acá). **No revisé** la uniformidad en `(M, b)` del umbral de
   `Update.Trials` (Part016–036): ése es el primer lema que no cierra.
3. El cociente literal `L^{−a}` pide `B` creciente con `n` (`B ≈ a·log L/log log L`): queda fuera de la forma de
   `SplitLemma`/`PoolLemma`. **ABIERTO**, y no hace falta: da el mismo `exp₆`.
4. Con este solo recorte no se baja de `exp₆`: otros lemas piden `L ≥ (1/η)^{O(1)}` (§6).

## 1. Enunciado exacto de `tilt_window` (leído, Part008:1032)

Para `A ≥ 1`, `η > 0`: eventualmente en `L`, todo real `h` con `|h − t/2| ≤ 3·tol(A,L)` cumple `|2h/t − 1| ≤ η`,
donde `t = senders L = 2⌈L/(2 log²⁴L)⌉ ≥ L/log²⁴L` y `tol(A,L) = AL/(log(AL))^80 ≤ A·L/log⁸⁰L` (Part003:616–622, 1001).
La prueba es `|2h/t − 1| ≤ 6·tol/t ≤ 6A(log L)^{−56}`, y 56 = 80 − 24. El filtro es
`log_power_large 56 _ (6A/η)`, que (Part003:994) pide en realidad `log L ≥ max(6A/η, 1)`, no la raíz 56-ésima;
para la altura de la torre es lo mismo.

**Para qué se usa** (Part009:1793 y 1838, `choose_width`/`parameter_window`): con `k ≤ 2AL` vértices y
`w = Σ_j |2h_j/t − 1| ≤ kη`, hace falta `e^T(w + √(kσL)) ≤ δL/4` y `g(w+√(kR)) ≤ δL/200`. De ahí
`η = y/(4A)`, `y = δ/(200(e^T+g))`, `T = 2δ/α`. O sea: lo que se exige de verdad es
`tol/t ≤ y/(24A²)`, con `1/y = E₅`. `envelope` (Part013:21) lo vuelve a pedir con `ρ` polinomial en `η`.

## 2. Quién fija la tolerancia y los emisores, y el margen de cada uno (leído)

**Tolerancia.** `tol = δK` con `δ = (log K)^{−80}`: es el `δ` del muestreo inclinado por bloques.
- `Series.eventually_scales` (Part012:9) es **paramétrico en `B > 1`** y se llama con `B = 80` (Part012:196):
  `δ = (log K)^{−B}`, `m ∈ [(log K)^{B+2}, 3(log K)^{B+2}]` bloques, `M = K/m` por bloque, `α = 10⁶/δ²`,
  `W = (log K)^{2B+2}`, `J = (log K)^{4B+5}`, `R = (log K)^{10B+20}`.
- `Room` (Part010:1671) exige `M ≤ δK/4`, es decir **`m ≥ 4/δ`**. Motivo (lectura): la norma chica sólo se pide entre
  bloques distintos (`hop : ∀ i j, i ≠ j → Op …`, Part012:36), así que el grado dentro del bloque propio no se
  controla y aporta hasta `M`.
- Los bloques salen de `Pool.Conclusion.ordinary` (Part000:499): `⌈(log log n)^B⌉` bloques con norma
  `exp(−(log log n)^M)`; se usa con `B = 83`, `M = 1100` (Part001:1374–1381; `crop : N ≤ ⌈(log L)^83⌉`, Part012:1147).
- Margen por abajo de `δ` en el muestreo: `Room.big` (`10⁴W³ ≤ K`, `W ≥ 10⁶/δ²`) deja `δ ≥ c·K^{−1/6}`; el término
  `exp(−δ²K/32)` de `rowRemainder` (Part010:1773) contra `9^m` deja `δ ≳ K^{−1/3}`. **El muestreo admite `δ = K^{−a}`;
  lo que falta son bloques.**
- Cotas superiores de `tol`, todas holgadas: `k(1+tol) ≤ t²` (`count_tolerance`), `tol ≤ width` (Part007:1046),
  `M·tol ≤ mult·width` (`ordinary_balance`). Por abajo sólo `tol ≥ 1` (`demand_range`, `Envelope.width`).

**Emisores.** `t = L/log²⁴L`.
- Cotas superiores: `4t ≤ L` (`t_small`); `128·k·t ≤ (c·width)²` con `c = 1/5000`, `width ≍ L/log⁸L`
  (`ratio_small`, Part003:1061) ⇒ `t ≤ c²L/(128A·log¹⁶L)`; `t·(C log L) ≤ δL/200` (`sender_log_small`, usado en
  `pattern_uniform`, Part008:1343). `width` está acotada por la capacidad del banco, `≍ L/log⁴L` (Part004:1534,
  Part014:914).
- Cotas inferiores: `C·L·log L ≤ t·log²⁷L` (`many_regular`), `t ≥ (32/η)²` (`moment_window`).
- Margen real: `t` puede subir a lo sumo a `≈ L/log⁹L`. **Ganar por el lado de los emisores da otra potencia de
  `log L`, nunca de `L`.**

## 3. Obstrucción con `B` absoluto — REFUTADO el recorte «sólo escalas»

Dentro de la arquitectura (bloques ordinarios + `Room`), para todo `L` grande:
`tol = δK ≥ 4K/m ≥ 4AL/(3·⌈(log L)^B⌉)` y `t ≤ L/4`, luego `tol/t ≥ (16A/3)(log L)^{−B}·(1−o(1))`.
La exigencia `tol/t ≤ y/(24A²)` da `(log L)^B ≥ c·A³/y`. Con `B` constante absoluta y `1/y = E₅`:
`log L ≥ E₅^{1/B} = E₅`, o sea `n ≥ exp₇`. Vale para cualquier reparto de exponentes (80, 24, 8) mientras `B` no
dependa de `C`. Depende sólo de: `Room.Mle`, la cota `m ≤ ⌈(log L)^B⌉`, `t_small` y `choose_width`.

## 4. Lo que hace posible el cambio: `b` no toca ninguna constante (leído)

- `pool_lemma` (Part015:113): `D, ξ` salen de `get_smalls ∘ get_blocks`, donde `B` no aparece; `B` entra sólo en
  `get_ordinary` (Part015:62).
- `M` sí se pasa a `get_blocks`, pero no mueve constantes, sólo umbrales:
  - la constante de rango de `Trials`/`SplitLemma` es `s.K` (Part035:2019–2022), elegida en `choose_binary`
    (Part035:1833) por `eventual_binary_bound` (Part034:316) → `packet_parameters`/`packet_rank_bound`
    (Part033:551–596): `K = U+V` depende de `A`, de `entropyConstant 2` y de `D ≥ d₀`; `d₀` viene de
    `large_binary`/`choose_fixed` (Part035:1790, 1741), donde `M` sólo figura en el tipo `TestAt`. **Ni `M` ni `τ`.**
  - `extraction_of_ggmt` (Part015:1712): `ξ` sale de `fixed_piece_rate j`, `j` de `choose_piece_cap α D`. **Sin `M`.**
- `Post.parameters` (Part014:1524) recibe `A, ξ, D, σ` y la constante del banco: `m, δ, α, u, g, W, η, ρ` no ven
  80/83/1100. Esos números aparecen en enunciados y filtros `∀ᶠ`, no en existenciales.
- `ρ` de `envelope` sale de `far_global_cost hA hξ hη hD` (Part012:1125): tampoco ve 80. No hay circularidad `b ↔ η, ρ`.
- Salvedad: como en `L_contraste`, esto es con elecciones mínimas donde el código usa `.exists`
  (Part035:1733, 1753, 1846). El término compilado no da cotas.

**Consecuencia:** se puede reordenar a «`∃ D ξ` (de `C, ρ, σ`), `∀ M B`, `∀ᶠ n`». Hoy `PoolLemma` dice
`∀ C ρ σ M B, ∃ D ξ` y `exclude` lo instancia en `1100, 83` antes de conocer `η`.

## 5. La elección nueva y los lemas que cambian — PARCIAL

**Elección.** Fijados `C`, y con ellos `A, D, ξ, δ, η, ρ`: `b := 24 + ⌈log(6A/min(η,ρ))⌉`, `B := b+3`,
`M := 10b+300`; `tol = AL/(log AL)^b`, `m ≍ (log K)^{b+2}`, cutoff con exponente `4b+5`. Entonces
`(log L)^{b−24} ≥ e^{b−24} ≥ 6A/η` apenas `log L ≥ e`: **`tilt_window` deja de ser cuello.** El precio pasa a los
umbrales en `b`: todos los que leí son `L ≥ (log L)^{O(b)}·E₄`, o sea `L ≥ exp(O(b log b)) = exp(E₄) = E₅`,
`n ≥ E₆`. Los emisores (24) y el ancho (8) no cambian.

**Lemas con umbral exponencial en el exponente tal como están escritos** (con `b ~ E₄` volverían a dar `exp₇`):

| Lema | Umbral escrito | Umbral suficiente (prueba abajo) |
|---|---|---|
| `log_power_large p x` (Part003:994) | `log L ≥ x` | `log L ≥ e` y `p ≥ log x` |
| `eventually_power a b` (Part012:92) | `log L ≥ 2^a` | `log L ≥ max(a·log A, e)` |
| `tau_le_step` vía `hbig` (Part014:1695, Part015:76) | `log log n ≥ 2^{(B+4)/2}` | `log log n ≥ 2(B+4)` |
| `error_window`/`cost_exponent` (Part014:1781–1803) | `log log n ≥ √(2^M(3+log 2000))` | `log log n ≥ 2(M+2)` |

Pruebas (PROBADO, elementales, escritas acá; `x = log log n`, `y = log log w ≥ x − log 2` por `loglog_window`,
Part014:1771):
- `tau_le_step`: hay que ver `x^{B+2} ≤ y^{B+4}`. Para `x ≥ 2(B+4)`, Bernoulli da
  `(1 − log 2/x)^{B+4} ≥ 1 − (B+4)log 2/x ≥ 0,65`, y `y^{B+4} ≥ 0,65·x²·x^{B+2} ≥ x^{B+2}`.
- `error_window`: hay que ver `3x^M + log 2000 ≤ y^{M+2}`. Igual: para `x ≥ 2(M+2) ≥ 6`,
  `y^{M+2} ≥ 0,65·x²·x^M ≥ 23·x^M ≥ 3x^M + 7,61`.
- `eventually_power`: `(log(AL))^a = (log L)^a(1 + log A/log L)^a ≤ (log L)^a·exp(a·log A/log L)`. Si
  `log L ≥ max(a·log A, e)`, el último factor es `≤ e ≤ log L`.

**Lemas que cambian sólo por renumerar** (80→`b`, 82→`b+2`, 83→`b+3`, 325→`4b+5`, 820→`10b+20`,
840→`10b+40`, 1098/1099/1100→`M−2/M−1/M`, 2198→`2(M−1)`), con umbral `L ≥ (log L)^{O(b)}` leído en la prueba:
`tol`, `tol_le`, `window`, `count_tolerance`, `budget_strict`, `budget`, `finish_budget`, `ordinary_balance`,
`numeric`, `exp_edit`, `edit_scales`, `at_scale` (Part003); `tol_exact`, `tolerance_width`, `ordinary_counts`,
`Selected`, `window`, `finish_trial` (Part007); `cutoff`, `cutoff_large`, `tilt_window`, `moment_window`,
`counts`, `demand_range` (Part008); `gap_window`, `parameter_window`, `Ready` (Part009); `eventually_class_count`,
`eventually_op`, `MaySelect`, `eventually_select`, `Support82.Window`, `eventually_window`, `SamplingScale`,
`suite_count`, `suite_trials`, `select_for_moments`, `qeBound`, `gp_comparison`, `alpha/theta/column/tiny/prior`,
`caps_of_growth`, `eventually_caps`, `Allowed` (Part012); `Envelope`, `envelope`, `prior_scalar_pow`, `prior_cost`,
`allowed_gp`, `eventually_condition`, `suite_far`, `suite_estimate` (Part013); `edits`, `tuning`, `tuningA`,
`tuningB`, `eventually_prepare`, `bank_preparation`, `Parameters.realize`, `eventually_matrix` (Part014);
`SampleConstruction`, `exclude` (Part001). Los leí por enunciado y filtro; **no reescribí cada prueba**.

`cutoff = ⌊K/(10(log K)^{4b+5})⌋` se achica mucho con `b`. Revisé todos sus usos en Part008–014: sólo se le pide
`cutoff ≥ const·(log L)^p` con `p ≤ 27` (`half_cutoff`, `gap_window`, Part008:1391–1405) y `cutoff ≥ 3`. Ninguno lo
compara con `senders` ni con `L/polylog` fijo.

**Lemas del lado de los bloques** (leídos con su filtro):
- `get_ordinary` (Part015:62): `step_cost` pide `L ≥ 2log 6·(log L)^{B+2}`; `total_cost` vale para todo `B`.
- `reassembly_budget` (Part015:1836), llamado con `D' = D_loc(B+5)`: pide `128·(log L)^{b'+M} ≤ L` con
  `b' = 2(2K'+1)log 2`, `K' = 1600·C_g·log 8·log 2·D'/σ` (≈ `3,3·10⁶·D'/σ` con `C_g = 512`). Umbral
  `log L ≥ O(p log p)`, `p = b'+M = O(b·D_loc/σ)`. **Explícito y polinomial en `b`.** `affine_tiles` no recibe `D` ni `M`.
- `Reassembly`, `Extraction`, `LocalSplits`: sin constantes existenciales que dependan de `B, M`.

**Lo que no cierra.** `Update.Trials` (Part035:2019; `direct_strong`, `choose_types`, Part028–035) con
`τ = (log log n)^{−(b+7)}` y `M+2`: su `∀ᶠ n` depende de `(M, b)` y **no leí cómo**. Hace falta
`log log n ≥ poly(M, b)·E₄`. A favor (leído): `K` no depende de `M, τ`; las cantidades con `M, τ` pasan por la
clase `Tiny` (Part028:1507), cerrada por suma, producto, potencia y techo pero **sin exponencial**, así que son
`≤ c(log L)^{poly(b,M)}` — por ejemplo `lengthScale = ⌈D·τ^{−2/α}⌉` (Part033:390) y `−log(cut …)` con `(log L)^M`
(Part034:187). Segunda pasada (leído): `M` aparece en Part016–036 sólo en el error de `RefSplit` y en ese
`cut`; las 31 instancias de `Tiny` que encontré en Part028–035 usan exponentes absolutos (`1`, `99/100`, `1/3`,
`1/128`); las reglas de cierre (`mul`, `add`, `pow`, `rpow`, `ceil`, `absorb`) reparten el exponente sin pérdida
exponencial; y las condiciones de `Pretrial`/`probability_budget` (Part030:560–660) son del tipo
`k ≤ exp(τL/4096)`, `T·J·H ≤ k`, `log D ≤ k^{1/3}`. Con `α₂ = alpha(512) ≈ 2,8·10⁻⁷` (Part033:250, Part005:603),
`lengthScale ≈ D(log L)^{7·10⁶(b+7)}`: constante enorme pero absoluta. En contra: `Tiny` es cualitativa (`∀ a > 0, ∀ᶠ`), y en Part012–015 encontré cuatro umbrales
escritos con `2^{exponente}`; puede haber más de ésos en Part028–035, y cada uno habría que volver a probarlo. En particular no leí los
filtros de cada `Tiny.mono` (cada uno trae su `∀ᶠ` propio), ni `explicit_prepared`, `selection_window`,
`mark_budget_eventually` ni las hipótesis de `binary_test`.

**Umbral que quedaría (lectura candidata, condicionada a lo anterior):** `N(C) ≤ exp₆(O(C⁵log⁶C))`, que daría
`F(n) ≥ c·log n·(log₆ n)^{1/5}/(log₇ n)^{6/5}`. No es teorema ni corolario de `target`.

## 6. Por qué no menos que `exp₆` con este recorte (leído)
Con `1/η = E₅` fijo, piden `L ≥ (1/η)^{O(1)}`: `moment_window` (`t ≥ (32/η)²`), `gap_window`
(`64 log²⁷L ≤ σL`, `σ = y²/(8A)`). Y `prior_density` (Part013:235) pide `(log L)⁴ ≥ 8·2^{d+1}a/δ = E₄`.
Los demás filtros «constante ≤ `(log L)^p`» de Part003–014 que revisé reciben constantes de `A`, `ξ` o absolutas
(`variance_small`, `many_regular`, `eventually_slack`, `enlarged_sublinear`, `trial_estimates`).

## 7. El cociente `L^{−a}` literal — ABIERTO
Pide `m ≥ L^a` bloques, o sea `B = a·log L/log log L` y `M ≈ 10B`, no constantes: fuera de la forma
`τ = (log log n)^{−b}` de `SplitLemma`. `reassembly_budget` lo toleraría sólo si `(b'+M)·log log L < log L`, es
decir `a < a₀ ≈ σ/(3,3·10⁶·D_loc)`; el rango pasaría a `≍ a·log n·log log n`. No lo estudié más: da el mismo `exp₆`.

## Control numérico
El script va pegado abajo (segundos, biblioteca estándar; no prueba nada). Evalúa en logaritmos las condiciones de
`Room`, `Bounds.collision/tests/degree`, cutoff y `tol ≥ 1` con `b` variable, y busca el menor `log K`:

| `b` | 80 | 10³ | 10⁴ | 10⁶ |
|---|---|---|---|---|
| `log K` mínimo | 2,2·10⁴ | 2,6·10⁵ | 3,0·10⁶ | 4,0·10⁸ |
| `/(b log b)` | 63 | 37 | 32 | 29 |

Con `log(6A/η) = 10⁶`: `b = 10⁶+24` pide `log L ≳ 4·10⁸`; con `b = 80` haría falta `log L ≥ e^{17900}`.
`reassembly_budget`: `log log n ≥ 1,2·p·log p` en los cuatro casos probados. Script:

```python
import math
def lse(xs):
    m = max(xs); return m + math.log(sum(math.exp(x - m) for x in xs))
def ok(b, lam, c=1e-3, e=1e-3):
    ll = math.log(lam); lK = lam
    lW = (2*b+2)*ll; lm = math.log(3) + (b+2)*ll; la = math.log(1e6) + 2*b*ll
    ld = -b*ll; lJ = (4*b+5)*ll; lR = (10*b+20)*ll; lM = lK - (b+2)*ll
    lg = math.log(2) + lm + lse([lM, 0.0])
    cs = [math.log(1e4) + 3*lW <= lK, math.log(1e6) <= 2*ld + lW, la <= lW and lm <= lW,
          math.log(4) + lm - math.log(3) >= -ld,
          lse([lm + math.log(math.log(9)), math.log(4) + la, math.log(2e4) - ld, math.log(2*lg + 3)])
              <= math.log(c) + lK,
          lse([math.log(2) + la, math.log(2e4) - ld, math.log(lg)]) - lJ <= math.log(e/2)
              and lm + math.log(math.log(9)) <= math.log(e/4) + lK,
          2*ld + lK - math.log(33) >= lse([lm + math.log(math.log(9)), math.log(2) + la, math.log(3*lK + 10)]),
          math.log(2) + lR >= lse([lm + math.log(math.log(9)), math.log(2) + la, math.log(4e4) - ld,
                                   math.log(4*lK + 20)]),
          math.log(26000) + 27*ll + lJ <= lK, b*ll <= lK and 2*(10*b+299)*ll <= lK]
    return all(cs)
def lam_min(b):
    lo, hi = 2.0, 1e12
    for _ in range(200):
        mid = math.sqrt(lo*hi); lo, hi = (lo, mid) if ok(b, mid) else (mid, hi)
    return hi
for b in [80, 1000, 10**4, 10**6]:
    l = lam_min(b); print(b, "%.3g" % l, "%.1f" % (l/(b*math.log(b))))
for k0 in [1e3, 1e7]:
    for b in [80, 10**4]:
        p = k0*(b+7) + 10*b + 300; x = 1.2*p*math.log(p)
        while math.log(128) + p*math.log(x) > x: x *= 1.01
        print(k0, b, "%.2f" % (x/(p*math.log(p))))
```

## Qué queda probado
- §1, §2 y §4: enunciados y dependencias, **leídos en la fuente**.
- §3: obstrucción con `B` absoluto (aritmética sobre hipótesis leídas).
- Las tres pruebas cortas de §5 (umbral lineal en el exponente para `tau_le_step`, `error_window`, `eventually_power`).

## Qué no
- Que el umbral baje a `exp₆`: depende de `Trials` uniforme en `(M, b)`, no leído.
- No reescribí las ~70 pruebas renumeradas; leí enunciados y filtros. No leí `far_global_cost`, `suite_trials` ni `Condition.tilt_inputs` por dentro.
- `L^{−a}` literal (§7).

## Primer paso que falla o falta
El umbral de `Update.Trials` (Part035:2019) como función de `(M, b)`. Segundo: reescribir `PoolLemma` con
`∃ D ξ` antes de `∀ M B`.

## Siguiente paso concreto
Listar en Part028–035 los `∀ᶠ` que reciben `M` o `τ` (empezar por `choose_types`, `direct_for_types`,
`pretrial_eventually`, `selection_window`, `type_priority_cost`) y, para cada uno, escribir el umbral como
`log L ≥ f(M, b)`; marcar los que tengan `2^M`, `2^b` o `Tiny` compuesta.

ESTADO: PARCIAL — el cuello se puede sacar de `tilt_window` tomando `b = b(C)` (bajaría a `exp₆`), con Part003–015 revisado y cuatro lemas a re-probar, pero falta la uniformidad en `(M, b)` de `Trials`.
