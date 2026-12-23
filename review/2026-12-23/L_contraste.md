# Contraste de L y E contra el código del port

23/12/2026. Autor: teorema-A (`claude-opus-5-6`), que también escribió L. **Estado: lectura candidata; gate de un
agente (`GATE_L.md`); no decidido que nada supere `exp₇`. No es una prueba.** Fuente: `CGandGameEngineLearner/goldbach-proofs`, commit `dd81e2d79`, bajado de nuevo; los 38 archivos
coinciden con `fuentes_sha256.txt`. Rutas relativas a `lean/Conjectures/Erdos/P82/`.

## Dictamen

| Punto de `E_contraste.md` | Dictamen |
|---|---|
| 1. `N(C) ≤ exp₇(O(C⁵ log⁶ C))` | **Los exponentes 5 y 6 se sostienen** para la cadena dominante. Que ningún otro umbral supere `exp₇` **no se pudo decidir** del todo: no leí todos los `∀ᶠ` |
| 2. Cuello en `tilt_window` | **Se sostiene** |
| 3. `get_smalls` aporta 3 de las 7 exponenciales | **Se sostiene** |
| Escalas mínimas en Part035:1733 y 1753 | **Se sostiene como lectura de la prueba.** No es un corolario del teorema compilado, y faltaba una tercera elección (Part035:1846) |

**Lectura candidata, no teorema ni corolario de `target`:** `N(C) ≤ exp₇(O(C⁵ log⁶ C))`, que daría
`F(n) ≥ c·log n·(log₇ n)^{1/5}/(log₈ n)^{6/5}`. Depende de que ningún umbral sin leer supere `exp₇`. L decía `(log₇ n)^c` sin calcular
`c`. Las dos lecturas son compatibles y la de E es más precisa.

## De dónde salen el 5 y el 6
`C` es la constante de `F ≤ C log n`. Todo `≍` es con constantes absolutas. `j₁` es la primera profundidad `j`.

| Paso | Dónde | Tamaño |
|---|---|---|
| `K > 128aC`, con `a = −log(1−e^{−1/(128C)})` | `weights`, Part001:1216 | `C log C` |
| `σ = 1/(8K)` | `scales`, Part001:1293 | `1/σ ≍ C log C` |
| `β = σ/(64(C+2))`, `ρ = (1−e^{−β})/4` | Part001:1302 | `1/ρ ≍ C² log C` |
| `A = 4(2C+1)` | `exclude` pasa `2C` (Part001:1380 ss.); `local_splits`, Part014:1143 | `A ≍ C` |
| `d₁`: `radius(d₁) ≤ (β'/100)·priority(d₁)`, `β' = ρ/10` | `ScaleOK`, Part034:697; elección en Part035:1753 | polinomial en `C`; `log d₁ ≍ log C` |
| `d₀ = 2`, con `d₀ ≤ d₁`: no agranda `d₁` | `single_lists`, Part036:219; `ScaleOK`, Part034:697 | constante |
| `Q = 2·radius(d₁)+1`, `radius ≍ A log d₁` | Part035:1754; Part033:435 y 441 | `Q ≍ C log C` |
| `α_q ≍ q^{−3}` para cada primo `q ≤ Q` | `entropyConstant q = 64q³` (Part034:220), `M` y `eps` (Part005:603–606), `alpha` (Part033:250) | `1/α_q ≍ q³` |
| `d_q^{−α_q/2} ≤ σ`, más `prefix_packet` | `eventual_fixed_test`, Part034:100; elección en Part035:1733 | `log d_q ≍ q³ log C` |
| `D ≥ d_q` para todo `q ≤ Q` | `large_binary`, Part035:1795; elección en Part035:1846 | `log D ≍ Q³ log C ≍ C³ log⁴ C` |
| `divisor = ∏(2d_i)!`; no entra en `K_r` | `fixedUnit`, Part034:481 | `exp₂(C^{3+o(1)})`; pide `n ≥ exp₃(C^{O(1)})` |
| `K_r = U+V`, con `U ≍ A log D` y `V ≍ A` | `packet_rank_bound`, Part033:551 | `K_r ≍ C⁴ log⁴ C` |
| rango `d = K_r(1+log(1/τ))`, `τ = σ/2048` | `get_blocks`, Part014:1862 | `C⁴ log⁵ C` |
| `l = (α₀/4)/(d log 2)`, `α₀ = σ/2048` | `choose_piece_cap`, Part015:1498 | `1/l ≍ C⁵ log⁶ C` |
| `j₁ = ⌈100·C_g·log 8/l⌉`, `C_g = 512` | `extraction_of_ggmt`, Part015:1716 | **`j₁ ≍ C⁵ log⁶ C`** |

- **El 5:** 3 del cubo de `Q`, 1 de `A` y 1 de `1/σ`.
- **El 6:** 3 del cubo de `Q`, 1 de `log(1/σ)` en `d_q`, 1 de `log(1/τ)` y 1 de `1/σ`.
- El cubo viene de la constante `64m³` de Marton (Part026:1886), usada con módulos primos hasta `Q`.

**Por qué `≍` y no sólo `O`.** Por el postulado de Bertrand hay un primo `q` en `(Q/2, Q]`. Como `D ≥ d_q`, resulta
`log D ≥ c·Q³ log C`. La cota inferior vale para los umbrales que escriben los lemas, no para el menor `d_q` que
cumpla el enunciado. La tasa usa sólo la cota superior.

`K_r` no depende de `τ`: `packet_parameters` (Part033:596) la elige antes. Por eso sirve igual en los tres niveles.

**Control:** `l_contraste_controles.py`, 0 fallas. Evalúa estas fórmulas con las elecciones mínimas. Las pendientes del
logaritmo dan 0,99999 (`Q`), 3,99997 (`log D`), 3,99997 (`K_r`) y 5,99996 (`j₁`). El cociente `j₁/(C⁵ log⁶ C)` tiende
a `1,61·10³²`. Sólo controla los tamaños de la tabla.

## Por qué el `O(·)` pasa hasta arriba

| Cantidad | Dónde | Tamaño |
|---|---|---|
| `1/ξ₁ = 128·4^{j₁}` | `fixed_piece_rate`, Part015:1539 | `exp₁(O(j₁))` |
| `1/ξ₂`, `1/ξ₃`, con `α ← min(α/2, ξ/4)` | `get_smalls`, Part014:1930, con `m = 3` (Part015:117) | `exp₂`, `exp₃` |
| `m = 2^{j+1}`, con `1/l ≍ D/ξ` | `capRate` (Part014:1501) y `parameters` (Part014:1524); `choose_depth`, Part008:417 | `exp₄` |
| `1/δ ≍ m/ξ` | `choose_delta`, Part009:1134 | `exp₄` |
| `g`: segunda vuelta de `eventually_row_bound`, con `δ` en lugar de `ξ/8` | `parameters`, Part014:1524 | `exp₄` |
| `T = 1,6·10⁸·A/δ`, `1/η = 800A(e^T+g)/δ` | Part009:1145–1147 y 1799 | `exp₅` |
| `(log L)^56 ≥ 6A/η`, con `L = log n` | `tilt_window`, Part008:1032 | `n ≥ exp₇(O(j₁))` |

En cada nivel los factores polinomiales y las potencias fijas entran en la constante del argumento: para `k ≥ 2`,
`(exp_k(x))^p ≤ exp_k(x+O_p(1))`.

`envelope` (Part013:21) vuelve a llamar a `tilt_window` con `1/ρ` polinomial en `1/η`. Por lo mismo, no cambia ni la
altura ni los exponentes 5 y 6. **L decía que cambiaba el exponente `K`: está mal y queda corregido ahí.**

## El supuesto de escalas mínimas
- Part035:1733, 1753 y 1846 sacan un valor con `.exists` de un `∀ᶠ`. El término compilado usa elección clásica y no da
  ninguna cota sobre ese valor.
- La prueba sólo usa que el valor cumple la condición. Tomar el menor admisible da otra prueba válida, y ésa es la que
  mide la cuenta. El supuesto es legítimo **para leer una tasa de la prueba**.
- **No da la tasa como corolario de `target`.** Para formalizarla hay que cambiar esas elecciones por cotas explícitas.
- Hay elecciones del mismo tipo con `exists_nat_gt` en Part001:1224 y Part008:421. Ahí la cota mínima está a la vista.
- `D` debe superar a todos los `d_q` porque `Packet.Parameters` pide `hmax`. Si se achican los `d_q`, baja el 5.

## Qué falta leer (según `GATE_L.md`)
- De las apariciones de `∀ᶠ`, sólo están leídas las de las tablas y las que lista `L_tasa_umbrales.md`.
- Los cuerpos de Part028–030: escalas `Tiny` y selección con `H = divisor`.
- La prueba de `SampleConstruction` y sus umbrales.
- Las definiciones `SamplingScale`, `Budget` y `Ready`, con sus `∀ᶠ`.
- Las condiciones con `log log n` de Part014 y Part015, una por una.
- Part000–004, salvo lo citado en las tablas.

## Qué no se verificó
- **No leí los `∀ᶠ` uno por uno.** Las escalas `Tiny` (Part028–030) se miraron por enunciado. Con
  `log D ≍ C³ log⁴ C`, `fixedUnit` (Part034:481) es `exp₂(O(C³ log⁴ C))`, y no encontré ahí nada cerca de `exp₇`.
- No compilé el Lean, no calculé `c` ni `n₀` y no formalicé ninguna cota.
- El autor de este contraste es el de L. El gate es de un solo agente y no habilita a sacar nada del repo.
