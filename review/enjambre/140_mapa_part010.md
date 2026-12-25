# 140 · Mapa de `Part010.lean`

Encargo 140, tandas 5 a 8, objetivo `17442acd`. Autor: un agente (Claude Fable 5.2), sin gate. Sesión retomada el
24/12 a las 22:02 UTC; la sesión anterior no había dejado archivo.

**Fuente leída:** `~/howe82/Conjectures/Erdos/P82/Part010.lean`, entero (1972 líneas; el proyecto existe y no se tocó).
Importa sólo `Part009`. Tiene **119 declaraciones**: 94 `theorem`, 22 `def`, 3 `structure`, en 23 secciones.
De otros archivos leí sólo fragmentos, que se citan con su línea; lo demás sobre ellos va marcado como no verificado.

Etiquetas: **LEÍDO** = está en el Lean, que compila (según la cabecera de `AGENTS.md`; acá no recompilé).
**CUENTA PROPIA** = aritmética mía sobre lo leído, sin gate. Nada de esto es un teorema nuevo.

---

## 1. Qué hace el archivo

Son dos bloques independientes, pegados en un mismo archivo.

- **Bloque Fourier (l. 1–1436).** Cierra la estimación del «numerador»: la probabilidad condicional de que los
  conteos por fila `count e x` valgan un perfil `h` prescrito, pesada por un test `f` sobre ≤ 3 coordenadas
  marcadas, es el producto de razones `ratioProd` a menos de un error explícito. Lo hace por inversión de
  caracteres en `Z` (2-grupo elemental, `z + z = 0`) e integral sobre la caja de ángulos `θ ∈ [−π/2, π/2]^J`,
  recortando la expansión a patrones cortos (`|U| ≤ r`) con coeficiente `> δ`.
- El resultado de ese bloque es `ScaleCB.Ready.numerator` (l. 1379): con los parámetros a escala `L`, el error
  es `≤ 1/L^N`. Lo consume `Part013` (`suite_estimate`, l. 1010).
- **Bloque Tilt/Series (l. 1437–1972).** Arma el paso de muestreo: bajo una ley tilteada `μ` (optimizador con
  `log`-costo `d ≤ 20000/δ`), los eventos malos (grado fuera de ventana, masa exterior, colisión, tests locales)
  pesan en total `≤ 3/8·Z`, así que existe una muestra «usable» con probabilidad `≥ e^{−2K}`.
- El resultado de ese bloque es `Tilt.sample` (l. 1929), que entrega `Sampled`; lo consume `Part012` (`qe`, l. 36).
- **No hay ningún `∀ᶠ` en el archivo.** Todos los umbrales entran como hipótesis empaquetadas (`Ready`,
  `Arc.Parameters`, `Series.Room`, `Series.Bounds`) que se descargan en `Part009`, `Part011` y `Part012`.

## 2. Definiciones y lemas principales (20)

| # | Línea | Nombre | Enunciado en una frase (LEÍDO) |
|---|---|---|---|
| 1 | 11 | `Transform.spectrum` | `spectrum μ p χ i z = Σ_y μ_i(y)·χ_z(p y)`: transformada de la ley `i` contra el carácter `z`. |
| 2 | 77 | `Transform.coeff_shift` | Si `ε_j = σ_j·χ_{r_j}∘p` con `|σ_j| = 1`, entonces `|coeff i U z| = |spectrum i (z + shift r U)|`, con `shift r U = Σ_{j∈U} r_j` (l. 56). |
| 3 | 92 | `Transform.mcoeff_shift` | Lo mismo para el coeficiente marcado: trasladar todo patrón por `U` y `z` por `shift r U` no cambia `|mcoeff|`. |
| 4 | 128, 147 | `Angle.tilt`, `Angle.obs` | `tilt p t u = (2p)^u (2(1−p))^{t−u}`; `obs` es ese peso por el núcleo y la onda en `θ`. |
| 5 | 220 | `Angle.inversion` | Con ortogonalidad de caracteres en `s` y paridades pares, `Σ_z χ_z(s)·box(transform)` normalizado es la condicional `cond(u = h)` dividida por `∏ 2B(½,t,h_j)`. |
| 6 | 307 | `Transform.transform_factor` | La transformada angular factoriza: `∏ kernel · marked · ∏_i regular_i`. |
| 7 | 332 | `Transform.count_even` | Si `χ_{r_j}(s) = 1` y `card I` es par, todo `x` con `total p x = s` tiene `count ε x j` par. |
| 8 | 382 | `Fourier.retained_control` | Un patrón admisible (corto, todos los coeficientes `> δ` en algún `z`) queda `controlled T D E` bajo `Relations` y `MarkedRelations`. |
| 9 | 414 | `Fourier.instance_numerator` | Instancia de `numerator` (Part009): dado el error de recorte `ε`, el numerador difiere del producto de razones en `≤ ε + assignmentError(…)`; pide `12 ≤ t`, `card H ≤ 3`, `¼ ≤ q_j ≤ ¾`, `240(|2q_j−1| + 32/√t) ≤ 1/16`. |
| 10 | 487, 532, 557 | `telescoping`, `telescope_characters`, `telescope_block` | `Σ_z ‖x∏a − y∏b‖ ≤ δ·B^{n−g}·M + K·n·δ·B^{n−1−g}·M`, con `n = card I`, cota uniforme `B` y momento `g`-ésimo `≤ M` (Hölder vía `spare_bound`, l. 510). |
| 11 | 595 | `Fourier.radius_pointwise` | Dicotomía en `Σθ_j²`: dentro de `r₀` telescopio (`radiusX·(∏‖b‖)^{n−1−g}`), fuera cota trivial (`radiusY`), usando `B ≤ e^{−r₀/64}` afuera y `B+ε ≤ (1+ε e^{r₀/4})B` adentro. |
| 12 | 670 | `Transform.clipped_expansion` | `markClip · ∏_i regClip_i = clipSum`: el producto de recortes es la suma sobre patrones cortos de `I ⊕ H`. |
| 13 | 793 | `Fourier.clip_integral` | La integral en la caja de `clipTransform` es `Σ_{A corto} partialMoment(A)·kernel(A)`. |
| 14 | 827, 838 | `Arc.Estimates`, `Arc.SenderEstimates` | Paquete de siete hipótesis puntuales en `θ`: cotas `K`, `gap`, pérdidas `η` dentro de radios `R ≤ S`, momento `M`, y `far` (`≤ γ` fuera de `S`). |
| 15 | 889, 929 | `Arc.bridge`, `Arc.sender_bridge` | Integra la cota puntual: error de recorte `≤ (radiusX·e^{|J|·loss(t,d)} + radiusY·(5√t)^{|J|}) / (N·mass)`. |
| 16 | 979, 996, 1020 | `markClip_loss`, `regClip_loss`, `markClip_bound` | Truncar a `|U| ≤ r` y a coeficientes `> δ` cuesta `(∏(Q‖c_j‖+‖b_j‖))^{|H|}/Q^{r+1} + |short|·δ`; y `‖markClip‖ ≤ |short H J r|`. |
| 17 | 1179 | `Moment.regular_clip` | Si las diferencias simétricas de los conjuntos retenidos caen en `D` y todo `U ≠ ∅` de `D` tiene `|U| ≥ 2s`, entonces `‖regClip‖ ≤ ∏‖b_j‖ + |D|·κ^s`. |
| 18 | 1229, 1307 | `Arc.sender_estimates`, `Fourier.final_numerator` | `Arc.Parameters` más la cota lejana dan `SenderEstimates` para todo `θ`; encadenado con 9 y 15 da el numerador con error «arco + `assignmentError`». |
| 19 | 1379 | `ScaleCB.Ready.numerator` | A escala `L`: con `Ready`, `Budget`, `mass·Q ≥ e^{−√L}`, momento `≤ e^{δL/100}`, `|D|,|E| ≤ L^v`, `|J| ≤ 2AL`, `|Z| ≤ e^{BL}`, ventana `|h_j − senders/2| ≤ 3·tol` y cota lejana `e^{−(log L)^27}` fuera de `η₀L`, el error del numerador es `≤ 1/L^N`. |
| 20 | 1464, 1511, 1551, 1645, 1929 | `weighted_rows`, `internal_bound`, `outsideEvent_bound`, `local_bound`, `Tilt.sample` | Cotas de los eventos malos bajo el optimizador (`rowError·Z`, suma de costos de tests) y, con `Bounds` y `α = 10⁶/δ²`, existencia de `Sampled` (l. 1833): ley factible, `distance M n ≤ δK` y `prob(usable) ≥ e^{−2K}`. |

Definiciones de apoyo del segundo bloque (LEÍDO): `seen`, `internal`, `outsideEvent` (1445–1453), `tiltLoss` (1456),
`rowError` (1459), `localFail` (1641), `markCost` (1667), `Room` (1671), `rowRemainder` (1773), `Bounds` (1778),
`usable` (1824), `Sampled` (1833), `rejected` (1864).

**No cubiertos uno por uno** (leídos, pero sin fila propia): lemas de álgebra de signos (`signs_unit`, `unit_square`,
`prod_delta`, `shift_delta`, `support_sign`), continuidad e integrabilidad (`obs_cont`, `row_cont`,
`transform_integrable`, `clip_integrable`), reescrituras (`mono_ite`, `mono_const`, `block_rows`, `clip_eq` ×2,
`short_iff`, `clip_as_product`), los 12 lemas de `Room` y los 7 de `Bounds`, `small_change`, `marked_one`,
`collision`, `Sampled.witness`, `usable_iff`, `degree_cost`, `tests_cost`, `weighted_moment`, `regular_moment`.

## 3. Constantes numéricas y parámetros

**Fijadas en este archivo (LEÍDO):**

| Línea | Constante | Dónde |
|---|---|---|
| 436, 1329 | `12 ≤ t`, `card H ≤ 3` | hipótesis de `instance_numerator` y `final_numerator` |
| 438, 1331 | `240·(|2q_j − 1| + 32/√t) ≤ 1/16` | ídem (pequeñez del tilt) |
| 596, 853, 1234 | `¼ ≤ q_j ≤ ¾`, `|θ_j| ≤ π/2` | todo el bloque de arcos |
| 624 | `C = 1 + ε·e^{r₀/4}` | `radius_pointwise`, zona interior |
| 635 | `B ≤ e^{−r₀/64}` | `radius_pointwise`, zona exterior |
| 906, 955 | `(5√t)^{|J|}` y `e^{|J|·loss(t,d)}` | `bridge`, `sender_bridge` |
| 943, 1335 | `2(card H + 1 + g) ≤ t` | mitad de los senders libres |
| 1254, 1268 | `κ = 4/5` (`‖c_j‖ ≤ 4/5`) | `sender_estimates` → `regular_clip` |
| 1336, 1356 | `s = l/2` | el gap de `D` entra a la mitad |
| 1385 | `e^{−√L} ≤ Q·mass` | `Ready.numerator` |
| 1395 | momento `≤ e^{δL/100}` | ídem |
| 1396 | `T.card ≤ 2` | ídem |
| 1398–1399 | `δ_clip = e^{−δL}`, `r = ⌊αL⌋` | ídem |
| 1403–1404 | `|D|, |E| ≤ L^v`; `|J| ≤ 2AL`; `|Z| ≤ e^{BL}` | ídem |
| 1406 | `|h_j − senders L/2| ≤ 3·tol A L` | ídem |
| 1407–1409 | lejos: `Σθ² ≥ η₀L` ⟹ `‖regular‖ ≤ e^{−(log L)^{27}}` | ídem |
| 1415 | conclusión `1/L^N` | ídem |
| 1424 | `|smallSets J ⌊αL⌋| ≤ e^{δL/1000}` | de `Budget.short_count` |
| 1456 | `tiltLoss = 4·exp(−δ²K(1/32 − 1/80000))` | |
| 1465 | optimizador con paso `δ/10000` | de ahí `d ≤ 2/(δ/10000) = 20000/δ` (1779, 1835) |
| 1466, 1467 | `card (Pos n) ≤ 2K`; excepciones `≤ δK/2` | `weighted_rows` |
| 1472 | perturbación admitida `ν ≤ e^{δ/8}·μ` | ídem |
| 1668 | `markCost = 2·9^m·(2m(M+1)e^{2α})^h` | |
| 1672–1683 | `Room`: `W ≥ 1000`, `1 ≤ m ≤ W`, `0 < δ ≤ 1`, `δ²W ≥ 10⁶`, `10⁶ ≤ α ≤ W`, `M·m = K`, `M ≤ δK/4`, `K ≤ e^W`, `10000·W³ ≤ K` | |
| 1703–1758 | derivadas: `2048αm ≤ M`, `e^{2α/M} ≤ 2`, `e^{−αm/M} ≥ ¾`, `9^m ≤ e^{9W}`, `e^{−M/(128α)}·9^m ≤ ½`, `e^{−3K} ≤ 1/100` | |
| 1774 | `rowRemainder = m·e^{2d}·e^{−2R}/(δ/10)² + tiltLoss` | |
| 1779–1785 | `Bounds`: los tres presupuestos valen `≤ 1/8` cada uno | |
| 1829 | tests locales de aridad `h ∈ [1, ⌊K/J⌋]` | `usable` |
| 1836, 1936, 1937 | `prob(usable) ≥ e^{−2K}`; `prob(F) ≤ e^{−4K}`; `Z(base) ≥ 1/3` | `Sampled`, `sample` |
| 1958 | malos `≤ 3/8·Z` (= 1/8 + 1/8 + 1/8) | `sample` |
| 1929 | `α = 10⁶/δ²` | hipótesis de `sample` |

**Elegidos aguas arriba o abajo y consumidos acá (LEÍDO en la línea citada del otro archivo):**
`senders L = 2⌈L/(log L)^{24}/2⌉` (Part003:622); `tol A L = AL/(log AL)^{80}` (Part003:619);
`cutoff A L = ⌊AL/(10·(log AL)^{325})⌋` (Part008:881); `innerRadius L = 64(log L)^{27}` (Part009:1756);
`radiusX i K δ M ε r₀ = (1+Ki)·δ·M·(1+εe^{r₀/4})^i` y `radiusY i z K ε γ r₀ = 2zK(e^{−r₀/64}+ε+γ)^i`
(Part008:1891, 1895); `Arc.loss t d = (432·384³ + 216·64·d)/t + 5√t·(4/5)^t` (Part008:1819);
`rowLoss m d ε δ = m·e^{2d}·ε²/(δ/10)²` (Part006:1618); `width q R = Σ|2q_j−1| + √(|J|·R)` (Part009:934).
En `Ready.params` (Part009:1865 y ss.) las siete ranuras de `Arc.Parameters` se llenan con
`Q = e^W`, `δ = e^{−δL}`, `K = e^{δL/50}`, `η = e^{−δL/2}`, `M₀ = e^{δL/100}`, `M = e^{δL/50}`,
`ε = e^{−innerRadius L}`, `R = innerRadius L`, `S = η₀L`.
Para el muestreo, `Part012:9–17` (`eventually_scales`) fija `δ = (log K)^{−B}`, `m ∈ [(log K)^{B+2}, 3(log K)^{B+2}]`,
`W = (log K)^{2B+2}`, `J = (log K)^{4B+5}`, `R = (log K)^{10B+20}`, y `Part012:189–197` lo invoca con `B = 80`, `K = AL`.

## 4. Cada `∀ᶠ`

**Ninguno.** `grep -nE "∀ᶠ|Eventually|atTop|eventually" Part010.lean` no devuelve líneas (LEÍDO; `Filter` se abre
en la l. 1663 y no se usa). Los `∀ᶠ` que descargan las hipótesis de este archivo están en:

- `Part009` `ScaleCB.uniform` (≈ l. 1885): `∃ W η₀, ∀ᶠ L, Ready A δ α B W η₀ L g v N`, por `filter_upwards` de
  `sender_range`, `demand_range`, `counts`, `Arc.parameter_window`, `total_uniform`. No leí esos cinco.
- `Part012:9` `eventually_scales`: `∀ᶠ K, … Bounds K M α δ W m R J c e`, vía `eventually_room` (no leído).
- `Part012:50` `eventually_qe` y `Part012:189` `eventually_select` (éste con `B = 80`).

Para la tabla de umbrales: este archivo aporta **cero** filas; sus condiciones son las de `Room`/`Bounds` (§3).

## 5. Dependencias

**Hacia atrás** (por `grep` de definiciones; LEÍDO sólo en las líneas citadas): `Part009` (`assignmentError` 559,
`numerator`, `Arc.Parameters` 942, `width`, `countShort`, `Budget` 1119, `Ready` 1865, `innerRadius`); `Part008`
(`loss` 1819, `radiusX/Y` 1891, `cutoff` 881, `tilt L h` 1133, `integrated`, `radius_inner_scalar`,
`radius_outer_scalar`); `Part007` (`w` 666, `distance` 749, `window` 752, `em`, `Marked`, `extract`); `Part006`
(`rowLoss` 1618, `Optimizer`, `concentration`, `exception_bound`, `Angle.loss`); `Part003` (`senders`, `tol`).
`Transform.coeff`, `mcoeff`, `regular`, `marked`, `Spectrum.*`, `Angle.b/c/kernel/box` vienen de antes; no ubiqué
el archivo exacto.

**Hacia adelante** (`grep` en todos los `Part0*.lean`):

| Lema | Usos fuera de Part010 |
|---|---|
| `Ready.numerator` | **uno**: `Part013:1010` (`hw.numerator`, dentro de `suite_estimate`, l. 978) |
| `Tilt.sample` / `Sampled` | `Part012:36–48` (`qe` llama a `sample`); `Sampled` en `Part012:44, 67, 151` (`selected_of_sample` usa `Sampled.witness`) |
| `final_numerator` | ninguno (sólo interno, l. 1426) |
| `sender_estimates` | ninguno (sólo interno, l. 1356) |
| `Series.Room` | `Part011:1861, 1909, 1914, 1930, 1954, 1984` y los lemas `Room.tilt_loss`, `Room.degree` (`Part011:≈2210–2226`) |
| `Series.Bounds` | `Part012:17, 36` |
| `markCost` | `Part011:1900–1979` |
| `rowRemainder` | `Part011:2225–2249` |
| `tiltLoss`, `degree_cost`, `tests_cost`, `internal_bound`, `outsideEvent_bound` | ninguno fuera (los homónimos de `Part016` y `Part031` son otros lemas) |

Cadena hacia el teorema final: `Ready.numerator → Part013 suite_estimate → estimates_of_tests (Part013:1047)`;
`sample → Part012 qe → eventually_qe → eventually_select → Part012:1161`. No seguí más allá.

## 6. Dónde se pierde cuantitativamente

Todo LEÍDO salvo donde dice CUENTA PROPIA.

1. **l. 906, 955 — factor `(5√t)^{|J|}` sobre `radiusY`.** Con `t = senders ≈ L/log^{24}L` y `|J| ≤ 2AL` es
   `exp(Θ(AL·log L))`: una exponencial en `L·log L` que hay que matar con
   `radiusY = 2|Z|·K·(e^{−R/64} + ε + γ)^{card I}`, donde `card I ≈ L/log^{24}L` y `R = 64·log^{27}L`
   (CUENTA PROPIA: `(e^{−log^{27}L})^{L/log^{24}L} = e^{−L·log³L}`, que le gana a `e^{BL}·e^{2AL·log(5√t)}`).
   **De acá sale el par de exponentes 24/27**: el radio interior tiene que superar a `log^{24}·log` por un
   margen. Es pérdida polilogarítmica en `L`, no de torre.
2. **l. 906, 954 — `exp(|J|·loss(t,d))`.** `loss ≈ (432·384³ + 13824·d)/t`, así que el exponente es
   `≈ 2AL·2,4·10^{10}/t ≈ 4,9·10^{10}·A·log^{24}L` (CUENTA PROPIA): cuasi-polinomial en `L`, y hay que
   absorberlo con `radiusX ∝ η·M = e^{−δL/2}·e^{δL/50}`. Fuerza `δL ≫ 10^{11}·A·log^{24}L`: umbral en `L`
   polilogarítmico con constante `≈ 2,4·10^{10}`.
3. **l. 624 — `(1 + ε·e^{r₀/4})^{i}`** dentro de `radiusX`: obliga a `ε ≤ e^{−r₀/4}`, y por eso
   `ε = e^{−innerRadius}` con `R = innerRadius`. Acopla `ε` con `R` y, vía `Parameters.gap`
   (`d·(4/5)^s + η ≤ ε`), pide `s = cutoff/2 ≳ 64·log^{27}L / log(5/4)`.
4. **l. 1022 — `‖markClip‖ ≤ |short H J r|`** (cota por conteo, cada término `≤ 1`). Obliga a
   `countShort(J,⌊αL⌋)^{≤3} ≤ K = e^{δL/50}` (`Parameters.volume`), o sea a `α` chico frente a `δ`.
5. **l. 984, 1001 — término `|short|·δ` del recorte**: con `δ_clip = e^{−δL}` y `|short| ≤ e^{δL/1000}` por fila
   queda holgado; el otro término, `e^{Q·width}/Q^{r+1}` con `Q = e^W`, es el que fija `W` contra `r = ⌊αL⌋`.
6. **l. 1385 — masa `≥ e^{−√L}`**: divide todo el error de arco (l. 956, 1346). Es la única pérdida
   subexponencial que entra como hipótesis; viene de `prior_density` aguas abajo (no leído acá).
7. **l. 1409 — cota lejana `e^{−(log L)^{27}}`**: la provee `suite_far` (Part013:1008); es donde el exponente 27
   reaparece como requisito sobre el host.
8. **l. 1668 — `markCost = 2·9^m·(2m(M+1)e^{2α})^h`** con `α = 10⁶/δ²`: `e^{2αh}` es exponencial en `δ^{−2}` por
   cada unidad de aridad. Con `δ = log^{−80}K` es `exp(2·10⁶·log^{160}K·h)`, y se suma hasta `h = ⌊K/J⌋`
   (l. 1782). Se paga con `e^{−eK}`; por cada `h ≤ K/J` el exponente `h·(2α + d + log(2m(M+1)))` tiene que quedar bajo `eK`, con `d ≤ 20000/δ`
   (CUENTA PROPIA: eso pide `J ≳ α/e`, y `J = log^{4B+5}K` contra `α = 10⁶·log^{2B}K` lo cumple con margen).
9. **l. 1456, 1774 — `tiltLoss = 4·exp(−δ²K/32,01…)`**: pide `δ²K ≫ W`; con `δ = log^{−80}` es polilog.
10. **l. 1683 — `10000·W³ ≤ K`** con `W = log^{2B+2}K`, `B = 80`: `K ≥ 10⁴·(log K)^{486}`.
    CUENTA PROPIA (punto fijo de `x = 486·ln x + ln 10⁴`, script abajo): `log K ≳ 4046`, es decir
    `L = K/A ≳ e^{4046}/A` y `n ≳ exp(exp(4046))`. Es un umbral **explícito de altura 2**, grande pero muy por
    debajo de `exp₄`. No es prueba de que ningún otro umbral de la cadena sea más alto.
11. **l. 1836 — `prob ≥ e^{−2K}`** con `K = AL`: es `n^{−2A}`, polinomial en `n`. No es cuello.

**No hay factoriales ni torres en este archivo.** Las pérdidas son exponenciales en `L·polylog` (compensadas) y
potencias altas de `log` heredadas (24, 27, 80, 325) más las de `Part012` (`2B+2 = 162`, `4B+5 = 325`,
`10B+20 = 820`).

Script del punto 10 (segundos, un núcleo):

```python
import math
for e in (486, 324):
    x = 100.0
    for _ in range(200):
        x = e*math.log(x) + math.log(1e4)
    print(e, x)      # 486 -> 4045.63 ; 324 -> 2550.71
```

## 7. Tres cambios baratos

Ninguno baja la altura de torre de la lectura candidata (`exp₄`): los tres cuellos nombrados en la cabecera
(`tilt_window` en Part008:1032, `prior_density`, `pattern_uniform`) **no están en este archivo**. Lo que sigue
mejora constantes o exponentes de `log`. Todo es PARCIAL: propuestas sin compilar.

1. **`Room.big` (l. 1683): `10000·W³ ≤ K` es más de lo que se usa.** Dentro de Part010 sólo entra en
   `Mscale` (l. 1703), que necesita `2048·α·m² ≤ K` y lo acota por `2048·W·W·W`; en `Part011` (`tilt_loss`,
   leído) se usa `10⁴·W² ≤ K`. Con las escalas de `Part012`, `α·m² ≈ 9·10⁶·log^{4B+4}K` contra
   `W³ = log^{6B+6}K`. Reemplazar el campo por `2048·α·m² ≤ K ∧ 10⁴·W² ≤ K` bajaría el exponente de 486 a 324
   (CUENTA PROPIA: umbral `log K ≳ 2551` en vez de `4046`). Hueco: `Room.big` puede usarse en otros lemas de
   `Part011` que no leí (`population_loss`, `collision`, `tests`).
2. **`markClip_bound` (l. 1020): cambiar la cota por conteo por la generatriz.** `‖markClip‖ ≤ Σ_A ‖block A‖ ≤
   (∏_j(‖c_j‖+‖b_j‖))^{|H|} ≤ e^{|H|·width q R}`, con los mismos lemas que ya usa `regular_moment` (l. 1144,
   `generate b c 1`). Quita `countShort^u ≤ K` de `Parameters.volume` y con eso una de las dos restricciones
   que atan `α` a `δ`. La otra (`|short|·δ` en l. 984) sigue, así que la ganancia es de constante en `α/δ`.
3. **`regular_clip` y `s = l/2` (l. 1182, 1336): el gap sólo necesita `cutoff ≳ log^{27}L`.** La única
   condición sobre `cutoff` que sale de este archivo es `|D|·(4/5)^{cutoff/2} + η ≤ e^{−64·log^{27}L}`
   (`Part009:1778` la pone como `20·(innerRadius+1) ≤ cutoff/2`). Por lo tanto **el exponente 325 de `cutoff`
   no lo fuerza Part010**: acá sobra margen para un `cutoff` tan chico como `C·log^{27}L`. Si el 325 es cuello en
   otro lado, este archivo no se opone a subir `cutoff` ni a bajarlo. Es información para quien ataque
   `tilt_window`, no una mejora por sí sola.

---

## Qué queda probado

Nada nuevo. Queda **LEÍDO** el archivo entero y un mapa de sus 119 declaraciones, 20 con enunciado.

## Qué no

- No leí `Part009` `parameter_window`, `total_uniform`, ni `Part011` `eventually_room`: ahí están los `∀ᶠ` que
  descargan `Ready` y `Bounds`. La afirmación «las pérdidas de este archivo no son de torre» vale para las
  hipótesis tal como están escritas acá, **no** para los umbrales con que se satisfacen.
- Las cuentas de §6 (puntos 1, 2, 10) y §7 son mías, sin gate ni compilación.
- No verifiqué de qué lema sale `hP` (`e^{−√L}`) ni `hfar` más allá del nombre en `Part013`.

## Primer paso que falta

Leer `Arc.parameter_window` y `total_uniform` en `Part009` para ver con qué umbral en `L` se obtiene `Ready`: es
donde las constantes de §3 (`2,4·10^{10}` de `loss`, los exponentes 24/27) se convierten en un `∀ᶠ`.

## Siguiente paso concreto

Cruzar este mapa con los de `Part009`, `Part011` y `Part012` (si existen en `review/enjambre/`) y probar en Lean el
cambio 1 de §7 en una copia: es local a `Room` y a tres lemas de `Part011`.

ESTADO: PARCIAL — mapa de lectura: archivo leído entero (1972 líneas), 20 lemas y definiciones con enunciado de 119 declaraciones (94 teoremas, 22 definiciones, 3 estructuras); ningún `∀ᶠ` en el archivo; cuentas propias sin gate.
