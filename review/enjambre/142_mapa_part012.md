# 142 · Mapa de `Part012.lean`

Autor: un agente (Fable 5.2), sesión reanudada el 24/12; **sin gate**. Fuente: `~/howe82/Conjectures/Erdos/P82/Part012.lean`
(2112 líneas, 29 secciones `Source*`, 130 declaraciones: 88 `theorem`, 35 `def`, 7 `structure`). Sólo lectura; no se
recompiló nada. De la sesión cortada no había archivo guardado: este informe se rehizo entero.

**Leído en la fuente:** el archivo completo (enunciados y pruebas), más los enunciados de `eventually_room`
(Part011:2045), `senders`, `width`, `raw` (Part003:616–635), `log_power_large` (Part003:994), `log_power`, `cutoff`,
`cutoff_large`, `senders_upper`, `log_count` (Part008:881–945), `Budget` (Part009:1119), `variance_small`
(Part003:1214) y los tres sitios de uso en Part013/Part014. **Dado por bueno sin leer:** todo lo demás de Part000–011
(`Bounds`, `Room`, `sample`, `Trials`, `Checks.Safe`, `marked_bounds`, `pivot_tail`, `moment_exposed`,
`characteristic_lip`, `ClassBudget`, `ordinary_counts`…).

## 1. Qué hace el archivo

1. Es un archivo de **empalme y de parámetros**: fija las escalas con las que se aplica el lema de muestreo con tilt
   («QE», `Tilt.sample` de Part010) y deja todo en la forma `∀ᶠ L, …` con `L = log n` y `K = A·L` el tamaño de muestra.
2. Prueba la pieza analítica nueva del archivo: la cota «lejos» (`Spectrum.far_moment` → `far_uniform` → `far_global`),
   un momento `2r` de la función característica tilteada, con red sobre los ángulos `θ` y unión sobre tilts, remitentes
   y caracteres.
3. Arma la **batería de chequeos** (`MarkedQC.suite` = regular ∪ marcados ∪ lejos) y prueba que es segura
   (`suite_safe`) con costo local `exp(−ξL/4)` y global `exp(−4AL)`.
4. Cierra la selección: `Tilt.select_for_moments` da `Selected G Q (suite …) A L` a partir de `SamplingScale`.
5. Define las constantes del módulo `Condition` (`alpha`, `theta`, `column`, `tiny`, `prior`, `qeBound`, `sideSize`,
   `gpSize`, `gpFraction`, `momentLimit`, `gamma`) y prueba que su contabilidad cierra para `L` grande
   (`eventually_allowed`).

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 9 | `Series.eventually_scales` | Para `B>1`, `c,e>0`: `∀ᶠ K`, todo `m ∈ [(log K)^{B+2}, 3(log K)^{B+2}]` da `Bounds K (K/m) α δ W m R J c e` con `δ=(log K)^{−B}`, `α=10⁶/δ²`, `J=(log K)^{4B+5}`, `R=(log K)^{10B+20}`, `W=(log K)^{2B+2}`. |
| 36 / 50 | `Tilt.qe`, `eventually_qe` | Envoltorio de `sample` (Part010:1929): con átomos `≤ exp(−cK)`, cruces `Op … exp(−R)`, tests locales chicos `exp(−eK)` y evento global `≤ exp(−4K)`, hay `Sampled`. |
| 93 | `eventually_power` | `∀ᶠ L`: `1 ≤ log(AL)^a ≤ (log L)^b` si `a<b`. |
| 116 | `eventually_class_count` | `∀ᶠ L` hay `N ≤ ⌈(log L)^83⌉` con `2N ∈ [log(AL)^82, 3·log(AL)^82]` (número de clases). |
| 175 / 189 | `MaySelect`, `eventually_select` | Con `B=80` fijo: `∀ᶠ L` existe `N` tal que toda familia de pools `Q i` con `|Q i| ≥ exp(cK)` y cruces `≤ exp(−(log K)^820)` que pase `Trials` queda `Selected`. |
| 221 / 228 | `Support82.Window`, `eventually_window` | `1 ≤ AL`, `cutoff ≥ 3`, `cutoff+1 ≤ ⌊AL/log(AL)^325⌋`, `20000·log(AL)^80 ≤ ξL`; vale `∀ᶠ L`. |
| 279 | `eventually_tests` | `∀ᶠ L`: el número de tests `1+t+2t²+t³+2tk+tk²+1 ≤ exp(ξL/4)` si `t ≤ L`, `k ≤ 2AL`. |
| 349 | `Spectrum.exception_tail` | La masa de «hay `u` pivotes de excepciones (`|signMean|>τ`)» es `≤ C(|I|,u)·(|J|·2^{|I|}·R/τ²)^u`. |
| 442 | `good_row` | Sin `u` pivotes, `‖row‖ ≤ ‖b‖^{2r}·(exp(2r·e^{−d}+ud) + 2^{2r}τ)`. |
| 489 / 531 | `net_tail`, `moment_tail` | Red de `m^{|J|}` cajas sobre `θ ∈ [−π/2,π/2]^J` más Lipschitz; Markov de orden `n`. |
| 553–561 | `rowCost`, `pivotCost`, `momentBound` | `momentBound = exp(−D/64)^{2r}·rowCost^k + pivotCost·W^{2r}`. |
| 618 | `far_moment` | Si `Σθ_j² ≥ D` y `p_j ∈ [¼,¾]`: `E‖characteristic‖^{2r} ≤ momentBound(|J|, r, u, d, τ, R, D, W)`. |
| 651 / 707 | `far_uniform`, `far_global` | Uniforme en `θ` lejano: masa `≤ m^{|J|}·momentBound/a^{2r}`; con unión sobre `I × Z × P`: factor `|I|·|Z|·|P|`. |
| 742–759 | `tiltChoices`, `tilt_card`, `tilt_bounds` | Rejilla de tilts `h/t` con `|2q−1| ≤ ρ`; cardinal `≤ (t+1)^{|J|}`; amplificación `≤ exp(|J|ρ)`. |
| 780 / 798 | `MarkedQC.FarCost`, `far_safe` | `FarCost`: existen `r,u,m,d,τ,δ` con el costo total `≤ exp(−5AL)` y umbral `a = exp(−(log L)^27)/2`; entonces `farChecks` es `Safe … 0 exp(−5AL)`. |
| 912 / 1068 | `CBS.far_constants`, `far_global_cost` | Elige `α=ξ/16`, `d=1024M/η`, `β`, `σ`; existe `ρ=σ/M ∈ (0,½]` con `FarCost` `∀ᶠ L` para `k ≤ 2AL`, `z ≤ exp(DL)`, `p ≤ (senders+1)^k`. |
| 1115 / 1144 / 1155 | `SuiteScale`, `SamplingScale`, `eventually_sampling` | Empaquetan `Window` + `FarCost` + `MaySelect A L c (ξ/(4A)) N`; existe `ρ>0` con `∀ᶠ L ∃N, SamplingScale`. |
| 1176–1291 | `TestData`, `Short/Many/Good`, `TestData.safe` | Marco de un test: `Good` = toda excepción no vacía tiene `≥ h` coordenadas y hay `≤ e·(|I|+1)^u`; `safe` lo reduce a `marked_bounds`. |
| 1423 / 1513 | `suite`, `suite_safe` | La batería regular + marcados + lejos es `Safe μ d exp(−ξL/4) exp(−4AL) z`. |
| 1559 / 1596 | `suite_trials`, `select_for_moments` | La batería cumple `Trials` con `δ=log(AL)^{−80}`, `J=log(AL)^{325}`, `e=ξ/(4A)`; de ahí `Selected G Q (suite …) A L`. |
| 1969 / 2062 / 2080 | `Caps`, `Allowed`, `eventually_allowed` | Contabilidad de `Condition`: la suma de pérdidas es `< 1`, `classes` da `ClassBudget` para todo `N ≤ ⌈(log L)^83⌉`; vale `∀ᶠ L` si `A ≥ 1`, `0<σ<¼`, `ξ>0`. |

Los otros ~70 lemas son aritmética de apoyo (`choose_count`, `test_poly`, `two_exp`, `row_estimate`, `pivot_estimate`,
`moment_estimate`, `net_estimate`, `far_grid`, `far_exponents`, `scaled_bounds`, `grid_all`, `rounds`, `budget`,
`restrict_cost`, `sides_size`, `gp_comparison`, `prior_small`, `word_factor`, `risk_factor`, `data_factor`,
`caps_of_growth`…) o validez de datos (`reg_valid`, `mark_valid`, `reg_relations`, `mark_relations`).

## 3. Constantes y parámetros fijados

| Línea | Constante | Valor |
|---|---|---|
| 11–16 | escalas QE | `δ=(log K)^{−B}`, `α=10⁶/δ²`, `J=(log K)^{4B+5}`, `R=(log K)^{10B+20}`, `W=(log K)^{2B+2}`, `m ∈ [1,3]·(log K)^{B+2}` |
| 196, 178–180 | **`B = 80`** | `δ=log(AL)^{−80}`, clases `≈ log(AL)^{82}`, `J=log(AL)^{325}`, `R=log(AL)^{820}` |
| 42 | factibilidad | `Feasible base ν (2/(δ/10000))`; evento global `≤ exp(−4K)` (43) |
| 46 | `Z_lower` | `1/3 ≤ 3/8` |
| 117, 1147 | tope de clases | `N ≤ ⌈(log L)^83⌉` |
| 127, 129 | cruce | `exp(−(log L)^840) ≤ exp(−log(AL)^820)` |
| 146, 199 | **`A ≤ (log L)^72`** | hipótesis de `selected_of_sample` (viene de `ordinary_counts`, Part007:1055) |
| 224–225 | ventana | marcas `≤ ⌊AL/log(AL)^325⌋`; densidad `20000·log(AL)^80 ≤ ξL` |
| 264, 281 | tests | `≤ L⁶ ≤ exp(ξL/4)` |
| 562 | decaimiento | `exp(−D/64)` por copia (de `norm_b_decay`); `p_j ∈ [¼,¾]` (595) |
| 782, 795 | umbral lejano | `a = exp(−(log L)^27)/2`; costo `exp(−5AL)` (785) |
| 917–923 | `far_constants` | `α=ξ/16`, `d=1024M/η`, `β=αη/(1024Md)`, `σ=min(ξ/8, M/2, αη/(2048M), ξβ/(48M))`; factores 2048, 48, 256 |
| 978 | red | `m=⌈exp(4X)⌉`, `δ=exp(−3X)`, con `X=σL` |
| 1077, 1083 | | `M = 2A + D + ξ`, `ρ = σ/M`; `τ = exp(−ξL/8)` (1100) |
| 1152, 1161 | | `e = ξ/(4A)` en `MaySelect` |
| 1464, 1466 | costos | `τ=exp(−δL)`; local `exp(−ξL/2)`, global `exp(−6AL−ξL)`; salida `exp(−ξL/4)`, `exp(−4AL)` (1527) |
| 1476, 1480 | aridad | `|H| ≤ 3`, `|T| ≤ 2` |
| 1629–1635 | `Condition` | `gpFraction=exp(−L/log L)`, `opCost=exp(−ξL/4)`, `wordCost=exp(−ξL/8)` |
| 1726–1735 | | `sideSize=exp(L(1−σ/64))`, `gpSize=exp(L(1−σ/32))`, `classSize=exp(L/2)`, `qeBound=exp(−log(AL)^820)` |
| 1830–1845 | | `alpha=exp(−(log L)^1098)`, `theta=alpha^{1/2}`, `column=alpha^{1/4}`, `tiny=alpha^{1/8}`, `prior=exp(−(log L)^1099)`, `momentLimit=(width/5000)²/128` |
| 1798, 2074 | | `exp(−(log L)^1100) ≤ qeBound` |
| 2059 | | `gamma = 8(log L)⁴/L` |
| Part003:622,635 | (heredado) | `senders ≈ L/(log L)^24`, `width ≈ L/(log L)^8` (diádico) |

## 4. Cada `∀ᶠ` (línea y condición)

Todos son `atTop` en `L` real (o en `K = AL`). «Umbral» = lo que pide el `filter_upwards` leído.

| Línea | Lema | Umbral que pide |
|---|---|---|
| 10 | `eventually_scales` | el de `eventually_room` (Part011:2045): `log K ≥ 1000`, `log K ≥ 100/c`, `log K ≥ 100/e`, y `(log K)^{3(2B+2)} ≤ K/10000` por `isLittleO…bound` (**sin testigo explícito**) |
| 51 | `eventually_qe` | el de 10 |
| 94 | `eventually_power` | `L>0`, `log L ≥ max(log A, 2^a)` |
| 117 | `eventually_class_count` | 94 con `a=82`: `log L ≥ 2^82` |
| 127 | `eventually_op` | 94 con `a=820`: **`log L ≥ 2^820`** |
| 190 | `eventually_select` | 10 en `K=AL` con `B=80`; 117; `log L > 0`; `A ≤ (log L)^72` (vía `log L ≥ max(A,1)`, Part003:994) |
| 229 | `eventually_window` | `AL>1`; `3 ≤ cutoff A L`; `(20000A/ξ)·log(AL)^80 ≤ AL` |
| 280 | `eventually_tests` | `L ≥ 2A`; `(24/ξ)·log L ≤ L`; `L ≥ 9` |
| 943, 952 | `rounds`, `even_rounds` | `αL ≥ 1` (resp. `αL/2 ≥ 1`) |
| 961 | `budget` | `σL ≥ max(2 log M, 4)`; `(2/σ)·log L ≤ L`; `(2/σ)(log L)^27 ≤ L` |
| 1070 | `far_global_cost` | 952 con `α=ξ/16`, 943 con `β`, 961, `senders L ≤ L`, `L ≥ 1` |
| 1124 | `eventual_suite` | 229, 1070, `log(AL) ≥ 1` |
| 1157 | `eventually_sampling` | 1124, 190 con `e=ξ/(4A)`, 280, `senders L ≤ L` |
| 1647 | `countWords_le` | `raw L 8 ≥ 1`; `log L ≥ max(1, 64/ξ)` |
| 1666 | `ratio_lean` | `L ≥ 512/ξ`; `log L ≥ 32/ξ` |
| 1739 | `sides_size` | `L ≥ 64`; `L ≥ 512/σ`; `log L ≥ 8` |
| 1764 | `nClass_bound` | `L/(log L)^83 ≥ 2`; `log L ≥ 1` |
| 1778 | `sender_bound` | `senders L > 0`; `log L ≥ 2`; `L/(log L)^24 ≥ 2` |
| 1789 | `sum_penalty` | `L ≥ 256` |
| 1797 | `gp_comparison` | 127 (`log L ≥ 2^820`, `log L ≥ log A`); `log L ≥ 64` |
| 1849 | `log_power_le` | `L/(log L)^k ≥ 1/c` |
| 1856 | `small_tiny` | `L ≥ 8`; `log L ≥ 32` |
| 1900 | `variance_fits` | `variance_small 8 ((1/5000)²/1024)` (Part003:1214, no leído por dentro); `width L > 0` |
| 2045 | `eventually_caps` | `L ≥ 1`; `log L ≥ 4`; `(log L)^1099 ≤ L/2`; `(log L)^1099 ≤ ξL/8`; 1856 |
| 2082 | `eventually_allowed` | 2045, 1739, 1778, 1900, 1647, 1666, 1764, 1797, `log L > 0` |

Lectura de alturas (**PARCIAL, cuenta mía, no teorema**): con `ξ, η, σ, D, c` fijos, ningún umbral de este archivo
pasa de `L ≥ exp(const)`, o sea `n ≥ exp₂(const)`. Las constantes son enormes pero no torres: `log L ≥ 2^820`
(l. 97/129) y `(log L)^1099 ≤ L/2`, que da `log L ≳ 1,02·10⁴`. La dependencia en `A` está en el punto 6.

## 5. Dependencias

- **Hacia atrás:** importa `Part011` (y por él todo). Usa directamente: `eventually_room` (Part011:2045); `Bounds`,
  `sample` (Part010:1778, 1929); `Budget`, `regular_cost`, `marked_cost` (Part009:1119); `cutoff`, `cutoff_large`,
  `log_power`, `senders_upper`, `log_count` (Part008:881–939); `ordinary_counts`, `good_of_pass`, `Selected`, `Checks`
  (Part007:1055–1395); `tilt_inputs` (Part006:1808); `senders`, `width`, `raw`, `raw_tendsto`, `log_power_large`,
  `variance_small` (Part003).
- **Hacia adelante** (`grep` en Part0\*.lean, sin Part012):
  - `eventually_allowed` → **Part013:587** (único uso).
  - `eventually_sampling` → **Part014:1544**, con `c = 1/(2A)`, `ξ = ξ'`, `η` de `ScaleCB.choose`, `D = B`.
  - `select_for_moments` → **Part014:1587**.
  - Las constantes `prior`, `alpha`, `theta`, `momentLimit`, `qeBound`, `classSize`, `gpSize`, `gpFraction`, `gamma`
    aparecen en Part013 (17–59, 512–536) y Part014 (1577–1651).
  - `far_global_cost`, `eventually_select`, `eventually_caps`, `suite_safe`, `far_uniform`, `exception_tail`,
    `net_tail`, `eventually_qe`, `eventually_scales`: **sin uso fuera de Part012** (`eventually_qe` no se usa ni adentro:
    `eventually_select` llama a `qe` directo).

## 6. Dónde se pierde cuantitativamente

1. **Umbral en `A` de altura `exp₂` por la constante `c = 1/(2A)` (l. 196 + Part011:2045 + Part014:1544).**
   `eventually_room` pide `log K ≥ 100/c` y `log K ≥ 100/e`. Con `c = 1/(2A)` y `e = ξ/(4A)` (l. 1161) queda
   `log(AL) ≥ max(200A, 400A/ξ)`, o sea `n ≥ exp₂(≈200A)`: `A ≲ (log₂ n)/200`. Es **el cuello de este archivo** para
   la tasa. PARCIAL: leí el `filter_upwards` de `eventually_room`, no su prueba completa.
2. **`A ≤ (log L)^72`** (l. 146, 199): `n ≥ exp₂(A^{1/72})`. Más flojo que 1; sería el cuello siguiente.
3. **Constante `2^820`** (l. 96–97, usada en 129 y 1800): `log L ≥ 2^820`, o sea `n ≥ exp₂(exp(2^820))`. No depende
   de `A`, no cambia la altura, pero vuelve vacío cualquier `n` accesible.
4. **Potencias altas de `log L`:** 80/82/83/325/820/840 (l. 117–129, 178–180, 224–225) y 1098/1099/1100
   (l. 1798, 1830–1842). Sólo entran en umbrales `(log L)^p ≤ cL`; no multiplican la tasa. `prior = exp(−(log L)^1099)`
   es la densidad que hereda `prior_density` (Part013).
5. **Exponenciales en la cota lejana:** `2^{|I|}` subconjuntos por fila con `|I| = 2r` (l. 358, 448, 558) y red
   `m^k` con `m = ⌈exp(4σL)⌉`, `k ≤ 2AL` (l. 664, 978): factor `exp(O(σ·A·L²))`, pagado con momento `2r = Θ(ξL)` y
   `exp(−D/64)^{2r}`, `D = ηL` (l. 562). Cierra porque todo es `exp(Θ(L²))`; obliga a `σ ≲ ξ²η²/M³`
   (l. 917–923), polinomial en `A` (vía `M = 2A+D+ξ`), sin torre.
6. **Unión de tilts** `(senders+1)^k` (l. 748, 1050) `= exp(O(A·L·log L))`: absorbida por `exp(σL)^k` (l. 1053).
7. No hay factoriales en el archivo.

## 7. Cambios baratos (hasta tres)

1. **Part011:2045, umbrales `log K ≥ 100/c` y `100/e`.** La conclusión que se usa es `100 ≤ c·W` con
   `W = (log K)^{2B+2} = (log K)^{162}`; alcanza `log K ≥ (100/c)^{1/162}`. Con `c = 1/(2A)` pasaría de
   `A ≲ log₂ n/200` a `A ≲ (log₂ n)^{162}/200`, y el cuello del archivo sería `A ≤ (log L)^72`. Leído en la fuente (Part011:2069–2071): `hc'` y `he'` se usan
   una sola vez cada uno, como `(100/c ≤ log K).trans (log K ≤ W)`, para dar `100 ≤ c·W` y `100 ≤ e·W`; el recorte
   es entonces local a ese lema. **ABIERTO:** que `ξ'`, `η` de Part014:1536–1543 no dependan de `A`; no se compiló.
2. **L. 96–110, `eventually_power`.** La prueba usa `2^a ≤ log L` para `(2 log L)^a ≤ (log L)^{a+1}` y descarta el
   resto de `b−a`. Con `2^a ≤ (log L)^{b−a}` alcanza `log L ≥ 2^{a/(b−a)}`: `2^41` en vez de `2^820` (caso 820/840) y
   `2^82` igual (caso 82/83, donde `b−a=1`; subir 83 a 84 lo baja a `2^41`). Sólo mejora constantes.
3. **L. 1830–1842, exponentes 1098/1099.** En este archivo `gp_comparison` (l. 1804) sólo necesita
   `64·(log L)^840 ≤ (log L)^p`, o sea `p ≥ 841`; el 1098 está cableado en Part003:1156–1372 y Part007:1464 y el 1100
   en Part001:1374. Bajarlo mejoraría `prior`/`alpha` (densidades) en un factor `exp((log L)^{1099}−(log L)^{842})`,
   pero toca cuatro archivos y **no cambia la altura** de ningún umbral.

## Qué queda probado

Nada nuevo: es un mapa de lectura. Las tablas 2–5 son transcripción de la fuente.

## Qué no

- La lectura de alturas del punto 4 y los cuellos del punto 6 son PARCIAL: dependen de lemas de Part003–011 de los que
  leí sólo el enunciado o el `filter_upwards`.
- No se decidió si `ξ`, `η`, `D`, `σ` que llegan desde Part014 dependen de `A` (si dependen, 6.1 y 6.5 cambian).

## Primer paso que falla o falta

Leer `ScaleCB.choose` y `Ent.eventually_row_bound` (Part014:1536–1543) para ver de qué dependen
`ξ'` y `η`.

## Siguiente paso concreto

Recortar en Lean el umbral de `eventually_room` a `log K ≥ (100/c)^{1/(2b+2)}` como lema local (cambio 1) y ver si
compila contra `eventually_scales`; después cotejar con la tabla del informe 16 si este umbral figura por debajo de
`exp₄`, como sugiere esta lectura.

ESTADO: PARCIAL — mapa de lectura: leídas las 130 declaraciones del archivo (88 teoremas, 35 definiciones, 7 estructuras), 20 entradas principales tabuladas (unas 35 declaraciones) y el resto sólo nombrado; alturas de umbral y cuellos sin gate.
