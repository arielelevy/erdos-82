# Encargo 21 · Umbrales de Part000 a Part007 (lector b)

24/12/2026. Autor: frente 21 b (`claude-opus-5-6`), un agente, sin subagentes. **Sin gate.**
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura, nada editado ni recompilado). `Flat03` es
`review/enjambre/_gate_lean/Flat03.lean`. No abrí ningún otro informe `2x_` ni `3x_`. Todo es lectura, no teorema.

## Respuesta corta

- **Conteo:** `grep -c "∀ᶠ"` da 6, 4, 3, 18, 4, 0, 0, 1 = **36**. Coincide con el encargo. Hay 36 filas abajo.
- **Filas `> exp₄`: ninguna.**
- **Filas SIN DECIDIR: 4**, las cuatro son `def` de proposiciones, sin prueba en mi rango (detalle en la sección siguiente).
- **Filas en `exp₄`: 1**, `log_power_large` (Part003:995). Es genérica en `x`; llega a `exp₄` por sus llamadas desde
  `tilt_window` y `prior_density`, ya listadas en el informe 16.
- **Filas `≤ exp₂`: 28.** **No son umbral en `n`: 3** (`strengthen`, filtro genérico).
- **Código sin uso: 10 de las 36** no las usa nadie en el proyecto (marcadas «no» en la última columna).

## Primero lo malo

**`> exp₄`:** ninguna.

**SIN DECIDIR (las cuatro están en el camino a `target`):**

| Fila | Qué falta | Hasta dónde llegué |
|---|---|---|
| Part000:547 `SplitLemma` | Su umbral se fija en `Update.Trials` (Part017:512 y 524; `direct_trials`, Part036:253), fuera de mi rango | Con qué parámetros se la llama (nota A). El informe 16 toma `exp₃` de 03 y 04 sin releerlo; yo tampoco lo verifiqué |
| Part000:557 `PoolLemma` | Hereda `SplitLemma`; no leí `piece_dichotomy` (`Flat03`) ni `Reassembly` | Los demás filtros que leí son `≤ exp₂` (nota B) |
| Part001:1371 `SampleConstruction` | Se prueba en Part017:544: `bank_preparation` ∩ `eventually_matrix` ∩ `Post.parameters` | `Post.parameters` contiene `envelope → tilt_window`, así que **pide al menos `exp₄`**. No decidí que no pida más: los otros dos filtros no los leí completos |
| Part000:142 `Exclusion` | Es el máximo de las dos anteriores y `reservoir` | La combinación no agrega altura (nota C) |

No son sospechas de que algo supere `exp₄`: no encontré indicio de eso. Son enunciados cuya cuenta está en otros rangos.

## Convenciones

- `X := C⁵log⁶C`. Altura 0: polinomio en `C` acotado por `O(X)`; altura `k`: `exp_k(O(X))`. `C` grande.
- `L = log n`. Si `y` tiene altura `j`: `L ≥ y` da `n ≥ exp_{j+1}` y `log L ≥ y` da `n ≥ exp_{j+2}`.
- **«abs»**: la condición sólo tiene constantes absolutas. En la columna de altura cuenta como `≤ exp₂`, porque no crece con `C`.
- `q = width L ∈ [L/log⁸L, 2L/log⁸L]`: un `∀ᶠ q` se usa a través de `width_tendsto` (Part003:919), y `q ≥ q₀` equivale a
  `L ≥ q₀·polilog(q₀)`. Con `q₀` absoluto, el umbral en `n` es absoluto.
- `t = senders L`, `raw L p = L/(log L)^p`. Las condiciones `raw L p ≥ const` son abs.
- `‖·‖` es el cardinal en las tablas (valor absoluto cuando adentro hay una resta).
- P = primitivo, D = derivado, P+D = las dos cosas.
- «Camino» se decidió con `grep` del nombre en los 37 archivos. Los usos se siguieron hasta `target` (Part036:261).

## Tabla

### Part000 (6)

| Línea · lema | Variable | Condición garantizada | Umbral y parámetros | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|
| 142 · `Exclusion` (def) | `n` | ningún `G` en `n` vértices cumple `Bad C G` | `C`; se prueba en `exclude` (Part001:1378) | D: 1325, 557, 1371 | **SIN DECIDIR** (nota C) | sí: `from_exclusion`, `exact_limit` |
| 547 · `SplitLemma` (def) | `n = ‖W‖` | en `W` rico hay regular `≥ A log n`, o un `RefSplit` con rango `C(1+log 1/τ)log n` | `ρ, σ, A, M` y la función `τ`; se fija en `Update.Trials` | enunciado | **SIN DECIDIR** (nota A) | sí: Part014:1143, Part015:62 y 113, `Flat03` |
| 557 · `PoolLemma` (def) | `n = ‖R‖` | `R` rico y sin regulares `> C log n` da `Conclusion … D ξ M B` | `C, ρ, σ`, con `M = 1100`, `B = 83`; `1/ξ` de altura 1 | D | **SIN DECIDIR** (nota B) | sí: `exclude` |
| 2136 · `strengthen`, hipótesis | filtro `l` arbitrario | `u n k ≤ (d²)^k` para `0 < k ≤ t n` | es hipótesis: no fija umbral | — | no es un umbral en `n` | no: sin usos |
| 2138 · `strengthen`, conclusión | `l` | `u n k ≤ d^k·b` para `0 < k ≤ t n` | `N` con `d^N < b` y convergencia de `u · k` para `k < N` | D: 2136 ∩ 2141 | no es un umbral en `n` | no: sin usos |
| 2141 · `strengthen`, `have h` interno | `l` | lo mismo para `k < N` | intersección finita de los `hsmall k` | D | no es un umbral en `n` | no: sin usos |

### Part001 (4)

| Línea · lema | Variable | Condición garantizada | Umbral y parámetros | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|
| 1290 · `Rich.scales` | `N`, el `n` final | existe `Scale C ρ σ N` | `log N ≥ 256`, `log N ≥ 64/ρ`; `1/ρ = O(C²log C)` (nota D) | P | `≤ exp₂` (es `exp₁`) | sí: 1328 |
| 1325 · `Rich.reservoir` | `N` | si `Bad C G`, hay `R` rico con `‖R‖ ≥ √N` | igual, más `N > 0` | D: 1290 | `≤ exp₂` (es `exp₁`) | sí: 1380 |
| 1371 · `SampleConstruction` (def) | `n = ‖R‖` | `R` rico con `Conclusion` da `HasSample G (A/2·log n)` | `A = 4(C+1)`, `ρ, σ, D, ξ`; adentro, `η` y `ρ` de altura 2 | D (Part017:544) | **SIN DECIDIR**; al menos `exp₄` | sí: `exclude` |
| 1612 · `Matrix82.eventually_scale` | `q = width L` | `Round82.Scale t q m (m/8) B r` si `t ≤ q/log³q`, `m ≥ 20 log q` | `q ≥ 16`, `q ≥ 49π²B`, `q > 1/r²`, `log q ≥ max(10⁶, 20000/r², N)`; `B = opConstant`, `r` y `N` abs (nota E) | P | `≤ exp₂` (abs) | sí: Part003:827 |

### Part002 (3)

| Línea · lema | Variable | Condición garantizada | Umbral y parámetros | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|
| 404 · `grid_asymptotic` | `q` | `(2(100000t+2))^t ≤ e^{cq/2}` si `t ≤ q/log³q` | `log q ≥ max(200004, 4/c)`; `c = min(10⁻⁴, e^{−b})`, `b` abs | P | `≤ exp₂` (abs) | sí: 435 |
| 428 · `eventually_error` | `q` | `errorRate t q b < δ` | 404 y `q > 2 log(3/δ)/c`; en el camino `δ = 1/32` | P+D: 404 | `≤ exp₂` (abs) | sí: Part003:878 |
| 461 · `eventually_good` | `q` | `av(¬Good b) < δ` | el de 428 | D: 428 | `≤ exp₂` (abs) | no: sólo lo usa Part003:833, sin usos |

### Part003 (18)

| Línea · lema | Variable | Condición garantizada | Umbral y parámetros | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|
| 752 · `Scale.matrix` | `L` | `0 < t ≤ q/log³q` y `20 log q ≤ mult L` | `log L ≥ 2`, `log q > 0`, `raw L 8 ≥ 1`, `raw L 24 ≥ 2` | P | `≤ exp₂` (abs) | sí: 802, 919 |
| 795 · `Scale.bank h₀` | `L` | `t` par, `t ≤ qm = 2^h`, `h ≥ max(2,h₀)`, `32(⌊10t log q⌋+1) ≤ qm` | `log q ≥ 32`, `t ≥ 2^{max(2,h₀)}`; se llama con `h₀ = 0` | P+D: 752 | `≤ exp₂` (abs) | sí: Part004:1702 |
| 822 · `eventual_lift` | `q` | `Good b` implica `Rounded w m (q/5000)` | el de Part001:1612 con `r` de `choose_radius rho_pos` | D: 1612 | `≤ exp₂` (abs) | sí: 876 |
| 833 · `eventually_rounded` | `q` | `av(¬Rounded) < δ` | 822 y Part002:461 | D | `≤ exp₂` (abs) | no: sin usos |
| 859 · `bit_error` | `q` | `4/q¹⁹ < δ` | `q > 4/δ`; en el camino `δ = 1/32`, `q > 128` | P | `≤ exp₂` (abs) | sí: 878 |
| 872 · `eventually_rounded_balanced` | `q` | `av(¬(Rounded ∧ Balanced)) < δ` | 822, Part002:428 y 859 con `δ/2`; `q ≥ 2` | D | `≤ exp₂` (abs) | sí: 908 |
| 904 · `eventually_uniform_words` | `q` | lo mismo como probabilidad uniforme | el de 872 | D: 872 | `≤ exp₂` (abs) | sí: 919 |
| 915 · `scaled_words` | `L` | lo mismo con `t, q, m` a escala `L` | 752 y 904 en `q = width L`; `δ = 1/16` | D | `≤ exp₂` (abs) | sí: Part014:1655 |
| 995 · `log_power_large p x` | `L` | `x ≤ (log L)^p` | **`log L ≥ max(x,1)`**: umbral `exp₂(x)`, según quién llama (nota F) | P | **`exp₄`** en la peor llamada | sí |
| 1094 · `budget_strict A c` | `L` | siete cotas de tamaño y `Moment.cost < 1` | `L ≥ max(16, 32A)`; `log L ≥ max(8, 4A², 512A/c²)`; `raw L 24 ≥ 2`, `raw L 80 ≥ 1`; `A ≍ C`, `c = 1/5000` | P+D: 995 | `≤ exp₂` (`4A² = O(C²)`) | sí: 1260 |
| 1134 · `budget A c` | `L` | 1094 con `≤` en vez de `<` | el de 1094 | D: 1094 | `≤ exp₂` | no: sin usos (nota G) |
| 1168 · `edit_scales` | `L` | `e^{−(log L)^{1098}} ≤ 1/8`, `e^{−(log L)^{1098}/2} ≤ 1/L²` | `L ≥ 8`, `log L ≥ 4` | P | `≤ exp₂` (abs) | sí: 1260 |
| 1184 · `test_bound` | `L` | `t² + t ≤ L³` | `L ≥ 2`, `log L ≥ 2`, `raw L 24 ≥ 2` | P | `≤ exp₂` (abs) | sí: 1260 |
| 1215 · `variance_small M d` | `L` | `t² + t³·M(log L)⁴/L ≤ d·q²` | `log L ≥ max(2, 4(1+M)/d)`, `raw L 24 ≥ 2`; única llamada `M = 8`, `d = 1/(1024·5000²)`: `log L ≥ 9,216·10¹¹` | P | `≤ exp₂` (abs) | sí: `variance_fits`, Part012:1902 → 2083 |
| 1249 · `finish_budget A c` | `L` | 1094 con los errores `α, β, η, ε, σ` ya sustituidos | 1094, 1168, 1184, `L ≥ 5` | D | `≤ exp₂` | sí: 1342 |
| 1280 · `ordinary_balance A M` | `L` | `‖2p − k‖ ≤ 2·mult·width` | `log L ≥ max(MA, 1)`, `mult L ≥ 1` | P+D: 995 | `≤ exp₂` si `M` es de altura 0; no hay llamada que lo fije | no: sin usos |
| 1321 · `Post.fair` | `L` | `P(¬wordOK) ≤ 1/16` | el de 915 | D: 915 | `≤ exp₂` (abs) | no: sin usos |
| 1341 · `eventually_numeric A` | `L` | `numeric A L` | 1249 con `c = 1/5000`: `log L ≥ O(A²)` | D: 1249 | `≤ exp₂` | sí: Part013:24 |

### Part004 (4), Part005 (0), Part006 (0), Part007 (1)

| Línea · lema | Variable | Condición garantizada | Umbral y parámetros | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|
| 004:1535 · `trial_estimates` | `L` | si `s·log⁵L ≤ C_b L`: `trials` alcanza y el banco ampliado es `≤ expandedBound·L/log⁴L` | `log L ≥ max(1, 2C_b)`, `raw L 8 ≥ 1`; `C_b` abs | P | `≤ exp₂` (abs) | sí: 1702 |
| 004:1605 · `Scale.slots K` | `L` | `N·log⁵L ≤ (3068+4320K)L` | `log L ≥ 80`, `raw L 8 ≥ 1`, `raw L 24 ≥ 2`, `log q ≥ 1`, `t ≥ 1`; no depende de `K` | P | `≤ exp₂` (abs) | sí: 1700 |
| 004:1697 · `Bank.scaled` | `L` | existe un banco con `AtScale C_b L` | 795 con `h₀ = 0`, 1605 y 1535; `K` de `universal` (1303), abs | D | `≤ exp₂` (abs) | sí: Part014:1474 |
| 004:1718 · `enlarged_sublinear` | `L` | `‖Enlarged‖ ≤ εL` | `log L ≥ max(1, expandedBound(C_b)/ε)` | P | `≤ exp₂` si `1/ε` es de altura 0; no hay llamada que lo fije | no: sin usos |
| 007:1075 · `eventually_ordinary_counts` | `L` | cuenta de ordinarios a `tol A L` y balance | `log L ≥ max(A, 1)` | P+D: 995 | `≤ exp₂` | no: Part012:161 usa `ordinary_counts` directo |

## Notas con las cuentas

**A. `SplitLemma`.** `local_splits` (Part014:1143) la llama con `ρ`, `σ/4`, `A = 4(2C+1)` y `M = 1102`. `τ` es constante
(`σ/2048` en `Flat03`:356) o `(log log n)^{−87}` (`get_ordinary`, Part015:62). `local_splits` exige `n^{1−σ/16} ≥ N`, o sea
`n ≥ N^{1/(1−σ/16)}`, con exponente menor que `64/63`: no cambia la altura. Ningún argumento es de altura mayor que 0. Lo que
falta es cómo crece `N` con ellos: `choose_fixed`, `choose_binary` y `large_binary` (Part035) eligen constantes en cadena.

**B. `PoolLemma`.** Con `Flat03` es `four_at_once` ∩ `get_ordinary`. Filtros leídos:
- `power_cost` con `2ξ` (Part014:1265): `log n ≥ log 6/ξ`, da `exp₂`.
- `error_window` con `M = 1100` (Part014:1797): `log log n ≥ 1 + 2log 2 + √(2^{1100}(3+log 2000))`. Es absoluto, aunque
  del orden de `2^{550}`: `exp₂` de una constante.
- En `get_ordinary`: `log log n ≥ max(32/σ, 2^{87/2})`, da `exp₂`.

Sin leer: `piece_dichotomy`, `Reassembly` y lo que hereda de `SplitLemma`.

**C. `Exclusion`.** `exclude` toma `n₀` = máximo de los umbrales de `PoolLemma` y `SampleConstruction` y pide `N ≥ n₀²`, más
`reservoir` y `N > 1`. Elevar al cuadrado duplica `log n₀`; para `k ≥ 1` queda en altura `k`. Esta composición no sube nada.

**D. `1/ρ` en `scales`.** `d = 1/(128C)`, `a = −log(1−e^{−d}) = O(log C)`, `K > max(1, 128aC)`, `σ = 1/(8K)`, `β = σ/(64(C+2))`,
`ρ = (1−e^{−β})/4`. Como `β ≤ 1`, `1/ρ ≤ 8/β = 4096·K(C+2)`, y con `K` mínimo `1/ρ = O(C²log C)`. Entonces
`N ≥ exp(O(C²log C))`: altura 1. **Salvedad:** `K` sale de `exists_nat_gt`; el valor mínimo es una elección mía, no del término.

**E. La constante absoluta más grande de mi rango.** `choose_radius` (Part002:382) da `b ≈ 23,9` y `r² ≈ 2,56·10⁻¹⁷`, así que
1612 pide `log q ≥ 20000/r² ≈ 7,8·10²⁰`, es decir `log log n ≳ 7,8·10²⁰`. No depende de `C`, no afecta la altura y sí el `n₀`
de cualquier versión explícita.

**F. `log_power_large`: todas sus llamadas (`grep`, 11 en 8 lemas).** El lema pide `log L ≥ max(x,1)` y no usa la raíz `p`-ésima;
usarla no cambiaría la altura.

| Llamada | `x` | Altura de `x` | En `n` |
|---|---|---|---|
| Part003:1105–1107 (cuatro) | `4`, `8`, `4A²`, `512A/c²` | 0 | `exp₂` |
| Part003:1284; Part007:1083 | `MA`; `A` | sin usos; 0 | —; `exp₂` |
| Part008:1951, `many_regular` | `2C'`, con `C' = 4+4·spaceRate D+δ` y `δ+16A` (Part008:2018) | 0 | `exp₂` |
| Part012:199 y Part013:26 | `A`; `4` | 0 | `exp₂` |
| **Part008:1037, `tilt_window`** | `6A/η` | **2** con `η` y con `ρ` (informe 16); 0 desde `moment_window`, con `η = 1/7680` y `1/2` | **`exp₄`** |
| **Part013:238, `prior_density`** | `8·2^{d+1}·a/δ` | **2** (informe 16) | **`exp₄`** |

La altura 2 de `1/η`, `1/ρ`, `2^{d+1}` y `1/δ` la tomo del informe 16, como pide el encargo; no la rehíce. Para superar `exp₄`
haría falta una llamada con `x` de altura 3, y no hay ninguna si esa tabla es correcta. En `prior_density`, `a` contiene
`trialFactor = 2^{648}` (Part004:1469): es absoluto y no cambia la altura.

**G. «Sin usos».** `budget` y `fair` son nombres repetidos. Las otras apariciones de `budget` son campos o lemas propios
(Part012:960 y 1084, Part027, Part028) y no `Scale.budget`; de `Scale.fair` o `Post.fair` no hay ninguna.

## Control numérico (segundos; no prueba órdenes)

```python
from math import *
gauss=sum(exp(-z*z/32) for z in range(-200,201))
mc=exp(1/16)*gauss; op=32*(mc+1)+2
rho=1/(256*exp(2))/17500
A=32*(mc+1); b=max(0,-log(rho/2/A)); D=(32*b+2)*2048*op
r=min(.5,sqrt(rho/2/D)); c=min(1e-4,exp(-b))
print(mc,op,b,r*r); print(20000/r**2, 4/c, 2*log(3*32)/c)
print(4*(1+8)*(128*8)*5000**2)
for C in (2,10,100,1e4):
    d=1/(128*C); a=-log(1-exp(-d)); K=floor(max(1,128*a*C))+1
    s=1/(8*K); be=s/(64*(C+2)); rr=-expm1(-be)/4
    print(C,K,64/rr,64/rr/(C*C*log(C)))
```

Salida: `momentConstant ≈ 10,67`, `opConstant ≈ 375,5`, `b ≈ 23,93`, `r² ≈ 2,56e−17`; `20000/r² ≈ 7,82e20`,
`4/c ≈ 9,89e10`, `2log(96)/c ≈ 2,26e11`; `variance_small`: `9,216e11`. `64/ρ` = `7,45e8`, `1,44e10`, `1,62e12`, `2,36e16` para
`C = 2, 10, 100, 10⁴`; el cociente con `C²log C` baja de `2,7e8` a `2,6e7`, compatible con la nota D.

## Qué queda probado
Nada con etiqueta PROBADO: es una tabla de lectura. **Leído en la fuente:** los 36 enunciados; las pruebas de todos los
primitivos del rango; las llamadas de `log_power_large`; `exclude`, `local_splits`, `get_ordinary`, `pool_lemma`,
`construct_sample` y `Post.parameters`.

## Qué no
- Las cuatro filas SIN DECIDIR.
- Doy por bueno, sin rehacer: la tabla de alturas del informe 16, `D/σ ≍ X` y que `D` y `1/σ` son de altura 0.
- Que las constantes elegidas con `.exists` o `exists_nat_gt` tomen su valor mínimo.

## Primer paso que falla o falta
Ninguna fila contradice la lectura `exp₄`. Lo primero que falta es el umbral de `Update.Trials` (Part017:512), que decide
`SplitLemma` y, con `piece_dichotomy` y `Reassembly`, `PoolLemma`.

## Siguiente paso concreto
1. Al unir las tablas, cerrar 547, 557, 1371 y 142 con las filas de Part012–017 y Part027–036. `Exclusion` es su máximo.
2. En Part035, seguir la cadena `choose_fixed → large_binary → choose_binary` contando exponenciales en `C`.
3. Las 10 filas sin usos se pueden excluir del máximo si el otro lector coincide en que nadie las llama.

ESTADO: PARCIAL — 36 filas de 36: ninguna `> exp₄`, 1 en `exp₄` (`log_power_large`, por `tilt_window` y `prior_density`), 28 `≤ exp₂`, 3 que no son umbral en `n` y 4 SIN DECIDIR (`Exclusion`, `SplitLemma`, `PoolLemma`, `SampleConstruction`), cuya cuenta está fuera del rango.
