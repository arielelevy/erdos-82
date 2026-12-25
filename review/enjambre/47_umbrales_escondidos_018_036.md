# Encargo 47 · Umbrales que no se escriben con `∀ᶠ`: Part018 a Part036

24/12/2026. Autor: frente 47 (`claude-opus-5-6`), un agente, sin subagentes. **Sin gate.** Fuente: `~/howe82` (existe;
sólo lectura, nada recompilado). Todo es lectura; nada de esto es un teorema. Alturas con la notación de
`16_umbral_con_los_dos_recortes.md` §1; suponen los recortes 02 y 03 y escalas mínimas (§5).

## Respuesta corta

- **Umbrales `> exp₄`: ninguno encontrado. En `exp₄`: ninguno.** El máximo es `exp₃(O(C³ log⁴ C))`, heredado de
  `H(L)`. No hay refutación.
- **SIN DECIDIR para el término compilado: 3 elecciones de escala** (Part035:1733–1734, 1753 y 1846–1847, todas
  `.exists` sobre un filtro). El código no acota los valores elegidos. Con la elección mínima quedan en altura 1.
- **206 líneas** tienen algún patrón del encargo y no tienen `∀ᶠ`: 61 en Part018–025 (ninguna es umbral en `n`) y 145
  en Part027–036. De esas 145, **66 introducen una condición propia** (en `L`, `n` o una escala auxiliar `d`, `D`, `b`),
  y casi siempre es la prueba de un enunciado `∀ᶠ` ya contado.
- **Lo que el `grep` de `∀ᶠ` sí se pierde son enunciados cuyo filtro está dentro de una definición**: `Tiny`, `Small`,
  `FixedTest`, `FixedOK`, `BinaryOK`, `Trials`. Son **36 lemas** (§3). Los que están en el camino quedan en `≤ exp₃`.

## 1. Conteo de las 206 líneas

| Archivo | Líneas | Condición propia | Combina filtros ya dados | Traslado `log n → ∞` | Otras |
|---|---|---|---|---|---|
| 018, 019, 020, 021 | 5, 23, 7, 4 | 0 | — | — | 39: filtro `ae` de una medida |
| 022, 023, 024, 025 | 5, 7, 9, 1 | 0 | — | — | 22: `ae`, `of_forall`, o `Tendsto` con filtro genérico |
| 026, 031 | 0, 0 | 0 | 0 | 0 | 0 |
| 027 | 1 | 0 | 0 | 0 | 1: enunciado final (`from_direct`, l. 7) |
| 028 | 25 | 11 | 14 | 0 | 0 |
| 029 | 16 | 11 | 5 | 0 | 0 |
| 030 | 25 | 7 | 10 | 8 | 0 |
| 032 | 4 | 2 | 2 | 0 | 0 |
| 033 | 21 | 16 | 0 | 4 | 1: extracción (602) |
| 034 | 29 | 12 | 9 | 6 | 2: `of_forall` (17, 780) |
| 035 | 23 | 7 | 8 | 4 | 4: `of_forall` (1724, 1896), `eventually_all` finito (1766), extracción (1842) |
| 036 | 1 | 0 | 0 | 0 | 1: `target` (261) |
| **Total** | **206** | **66** | **48** | **22** | **70** |

- «Traslado» es `tendsto_log_atTop.comp tendsto_natCast_atTop_atTop`: pasa de `L` a `n = e^L`. Suma una exponencial,
  ya contada en la altura en `n`; no agrega condición.
- `∃ N`, `∃ n₀`, `∀ n ≥`, `IsBigO`, `=o[`, `=O[`: **0 apariciones** como umbral. `isLittleO_…` aparece dos veces
  (Part028:1520, Part033:447). También busqué `limsup`, `liminf`, `cofinite`, «sufficiently» y «for large»: nada.
- Part018–025: las 61 se clasificaron por el renglón y el lema que lo contiene, no leyendo cada prueba. Los `Tendsto` de Part022:646–677
  y Part023:146–171 son continuidad en medidas de probabilidad, con filtro `L` o `l` arbitrario.

## 2. Las 66 líneas con condición propia

Parámetros de la rama `SplitLemma` (los `ρ`, `b`, `d` de acá no son los de la tabla de 16). Tamaños de `d_q`, `Q` y
`1/α_q` tomados de los informes 31 y 33, contrastados con las definiciones: `Div = ∏(2d_i)!`, altura 2;
`H = (4b+2s)·Div·b⁵`, altura 2; `d_q`, `D₀`, `b`: altura 1; `A`, `1/ρ`, `1/σ`: potencia de `C`.

### 2.a En `L` o en `n`

† = fuera del camino a `target` (§4).

| Líneas | Lema | Condición | Depende de | Altura en `n` |
|---|---|---|---|---|
| 028:1514 | `Tiny.const` | `L^a ≥ K` | constante `K`; exponente `a` absoluto en los usos | altura(`K`)+1: **`exp₃`** con `K = Div` (029:493); `≤ exp₂` en lo demás |
| 028:1520, 1521 | `Tiny.log` | `log L ≤ L^a`, `L ≥ 1` | `a` absoluto | absoluta |
| 028:1537, 1546, 1561, 1574† | `Tiny.mul`, `add`, `rpow`, `absorb` | `L > 0` o `L ≥ 0` | — | absoluta |
| 028:1545 | `Tiny.add` | `L^{a/2} ≥ 2` | `a` | absoluta |
| 028:1584 | `original_bounds` | `L ≥ max(1, 1/A)` | `A` | absoluta (`A ≥ 1`) |
| 028:1594, 2088 | `original_le`, `log_message_tiny` | `L > 0` | — | absoluta |
| 029:552, 553 | `tail_large` | `log L ≥ max(K, 1)`, `K = 2⌈200/ρ⌉` o `(20/ρ+2)·100/ρ` | `ρ` | `exp₂(O(1/ρ²))`: `≤ exp₃` |
| 029:562, 563, 564 | `tail_rows` | `L > 0`; `log L ≥ max(log(2000(A+1)), 2)` | `A` | `n ≥ e^{2000(A+1)}`: `≤ exp₂` |
| 029:862†, 869† | `choices` | `L ≥ 1` | — | absoluta |
| 030:79†, 460 | `prepared_eventually`, `explicit_prepared` | `n > 0` | — | absoluta |
| 030:179, 536 | `polynomial_le`, `budget_logs` | `L > 0` | — | absoluta |
| 030:427, 431, 643 | `explicit_choices` (dos), `pretrial_eventually` | `L ≥ 1`; `n > 1` | — | absoluta |
| 032:1719, 1989† | `uniform_priority_cost`, `eventual_window_room` | `L ≥ 0` | — | absoluta |
| 033:1671, 1672 | `coset_scales` | `L ≥ 8`; `L ≥ 8(log 2+log m)/σ` | `m ≤ Q`, `σ` | `≤ exp₂` |
| 033:1673 | `coset_scales` | `L ≥ 4·log(2/cos(π/m))·4·4^j`, `j = ⌈100·C_m·log 8/l⌉`, `l = min(1, σ/(8D log m))`, `D = rankRate` | `m`, `σ`, `A`, `d_m` | `exp₂(pol(C))`: **`≤ exp₃`**; la más cara de las que no dependen de `Div` ni de `H` |
| 033:2023, 2058 | `eventual_nonbinary_free`, `nonbinary_test` | `n > 1` | — | absoluta |
| 033:2059, 2060 | `nonbinary_test` | `L ≥ log m`; `L ≥ 256/σ` | `m`, `σ` | `≤ exp₂` |
| 034:20, 25, 195 | `tau_extension` (dos), `cut_tiny` | `L > 1` | — | absoluta |
| 034:24, 26 | `tau_extension` | `(log L)^{b'} ≥ 1/σ`, sólo con `τ = (log log n)^{−b'}` | `σ`, `b' = 87` | `exp₂(σ^{−1/87})`: `≤ exp₃` |
| 034:74, 75 | `eventual_binary_test` | `n > 1`; `L ≥ 1` | — | absoluta |
| 034:309, 341 | `eventual_fixed_bound`, `eventual_binary_bound` | `n > 1` | — | absoluta |
| 035:240 | `selection_record` | `L ≥ 0`; en la misma línea, `Tiny` a exponente 1: `H + HJ·log(k+1) + H·Q_tag ≤ L` | `H`, `J`, `Q_tag` | **`exp₃`** |
| 035:264, 265, 266 | `selection_poly` | `L ≥ max(1, 32x)`, con `e^y/y² ≥ 2(A+11)·32²` para `y ≥ x` | `A` | `x = O(log A)`: `≤ exp₂` |
| 035:296 | `selection_window` | `L ≥ 40` | — | absoluta |

### 2.b En una escala auxiliar (`d`, `D` o `b`), no en `n`

Fijan el tamaño de parámetros, que después entran en 2.a. La altura es la del valor mínimo.

| Líneas | Lema | Condición | Depende de | Altura del valor |
|---|---|---|---|---|
| 029:434, 435, 436, 437 | `reserve_large` | `d ≥ max(1, 2·need(M,r), 2r(6M+6)/β, 100/θ)`, `r = ⌈8/β⌉` | `M = Q`, `β = ρ/10`, `θ = ρ/100` | potencia de `C` |
| 033:447–451 (cinco) | `packet_log` | `a·log(2d+1)+b < c·d^α`, armada con `d^α ≥ …`, `log d ≤ (c/2a)·d^α`, `d ≥ 1` | `a, b, c, 1/α` | con `1/α ≍ q³`: `log d = O(q³ log C)`, altura 1 |
| 033:492, 518, 582 | `packet_scale`, `residue_scale`, `prefix_packet` | `d ≥ 2`; `d ≥ 1`; `d ≥ 1` | — | absoluta |
| 033:603 | `packet_parameters` | `D ≥ max(d₀, 1)`, `d₀` de `prefix_packet` con `m = 2` | `A` | potencia de `C` |
| 034:115, 116 | `eventual_fixed_test` | `d^{−α/2} ≤ σ` | `σ`, `1/α ≍ q³` | altura 1 |
| 034:708 | `scale_ok_eventually` | `d ≥ d₀` | `d₀`, dado al teorema | la de `d₀` |
| 035:1796 | `large_binary` | `b ≥ d_i` para todo `i` | `d_q` | altura 1 |
| 035:1847 | `choose_binary` | `D ≥ max(d₀, 1)`, `d₀` de `large_binary` | las filas de 029, 034:708 y 035:1796 | altura 1 |

Recuento: 2.a tiene 48 líneas y 2.b tiene 18 (4 + 5 + 3 + 1 + 2 + 1 + 1 + 1). Total, 66.

## 3. Enunciados con el filtro dentro de una definición

`Tiny f` significa `∀ a > 0, ∀ᶠ x, 0 ≤ f x ≤ x^a` (Part028:1507–1508). Su umbral depende de `a`, y `f` puede traer
constantes de altura 2. La línea del enunciado no tiene `∀ᶠ` ni, en general, ningún patrón del encargo.

| Lemas | Dónde | Altura de los usos en el camino |
|---|---|---|
| `Tiny.const`, `log`, `mono`, `mul`, `add`, `pow`, `rpow`, `ceil` | 028:1512, 1518, 1528 (con `∀ᶠ` en la hipótesis), 1534, 1542, 1553, 1559, 1566 | la de sus entradas: hasta `exp₃` |
| `Small.const`, `mul`, `add`, `pow`, `tiny`, `scale`† | 028:1620, 1623, 1629, 1635, 1641, 1644 | ídem |
| `log_message_tiny` | 028:2080 | `≤ exp₃` (pide `H ≤ k`) |
| `loss_tiny` | 029:478 | `W` tiene altura 1: `≤ exp₂` |
| `length_tiny` | **029:487** | **`exp₃`: acá entra `Div`**, por `Tiny.const` de `a = divisor d` |
| `budget_tiny`, `rate_tiny`, `tolerance_tiny`, `tail_tiny`, `bank_tiny`, `blocks_tiny`, `tags_tiny`, `tagFactor_tiny` | 029:496, 505, 515, 575, 583, 745, 773, 792 | `exp₃`: potencias absolutas de `H` |
| `blockCount_small`, `tagNumber_small`, `densityCap_tiny` | 030:389, 395, 701 | `exp₃` |
| `budget_logs` | 030:532 | `≤ exp₂` |
| `rankRate_tiny`, `cut_tiny`, `lengthScale_tiny` | 034:174, 187, 200 | constantes de altura `≤ 1`: `≤ exp₂` |
| `untagged_test`, `choose_prime_scale`, `choose_fixed` (`FixedTest`, `FixedOK`) | 035:1723, 1729, 1750 | `≤ exp₃`, por 033:1673 |
| `trials_of_single`, `direct_trials` (`Trials`, Part017:512) | 035:2019; 036:253 | `exp₃`: el máximo de la rama |

- Son 36: 8 + 6 + 1 + 1 + 1 + 8 + 4 + 3 + 3 + 2 = 37, menos `Tiny.mono`, cuya línea sí tiene `∀ᶠ`.
  `BinaryOK` sale de `choose_binary` (035:1834), cuyo enunciado también tiene `∀ᶠ`; su `test` está contado en 035:1830.
- `Small` en Part031:735 es otra definición (redondeo) y `Trials` en Part029 es un tipo de datos: no son filtros.
- **Umbral sin ningún patrón en su línea:** Part034:41, `256·τ⁻¹ ≤ L`, sacado de `Tiny` con `… 1 one_pos`. Es la
  conclusión `8 ≤ τL/32` de `sample_growth`. Con `τ = σ/2048`, `L ≥ 2¹⁹/σ`: `≤ exp₂`. Con `τ = (log L)^{−87}`, absoluto.

**La cuenta que fija el máximo.** `control_sizes` (029:607) pide `3F ≤ k^{1/128}` con `F` potencia absoluta de `H`; da
`L ≥ H^{2048}` según el informe 33. Como `H` tiene altura 2, `n = e^L` tiene altura 3. Llegar a `exp₄` exigiría que `H`
tuviera altura 3, o que un exponente de `Tiny` dependiera de `C` como una exponencial. Los exponentes que
leí son absolutos: mitades en número fijo, `pow 2`, `pow 3`, `pow 5` y `rpow` a `2/α₂`, con
`1/α₂ = log 2/(−log(1 − 1/(10⁴(C₂+1))))` y `C₂ = 512` (Part005:603–606, Part033:250, Part034 `entropyConstant`).
Esto coincide con lo que obtuvieron por separado los informes 31 y 33.

## 4. Código sin uso

15 de las 145 líneas están en lemas que no llegan a `target`: 028:1574 (`Tiny.absorb`), 028:1649 (`Small.scale`),
029:849, 853, 858, 862, 869 (`choices`), 030:74, 75, 78, 79 (`prepared_eventually`), 030:318, 319
(`choices_eventually`), 032:1986, 1989 (`eventual_window_room`). Verificado con `grep` del nombre en todo el proyecto y
en `Flat03.lean`: sólo aparece la definición, o el uso está en otro lema sin uso.

## 5. Extracciones y elecciones: lo que queda sin decidir

| Línea | Qué hace | Consecuencia |
|---|---|---|
| 033:602; 035:264; 035:1842 | `eventually_atTop.1`: toma un `d₀` (o `x`) desde el cual vale el filtro | No es un umbral nuevo. El `d₀` obtenido no es necesariamente el mínimo |
| 035:1733–1734 | `.exists`: elige `d_q` para cada primo `q ≤ Q` | **SIN DECIDIR** en el término compilado; altura 1 con el mínimo |
| 035:1753 | `.exists`: elige `d₁`, que fija `Q` | **SIN DECIDIR**; potencia de `C` con el mínimo |
| 035:1846–1847 | `.exists`: elige `D₀`, que fija `b(L)` | **SIN DECIDIR**; altura 1 con el mínimo |

El enunciado de Lean sólo dice que existe una escala. Para que `exp₃` valga hay que reemplazar esos `.exists` por
escalas explícitas. Es la misma salvedad de los informes 16, 31 y 33; acá queda ubicada en tres líneas.

## Qué queda probado

Nada sube a PROBADO. **Leído en la fuente:** los renglones de las 206 líneas; las pruebas de los lemas de §2;
las definiciones de `length`, `fixedUnit`, `lengthScale`, `packetB`, `cut`, `rankRate`,
`tailCycles`, `bank`, `tagCount`, `densityCap` y `Update.Trials`.

## Qué no

- **PARCIAL:** todas las alturas, por el supuesto de escalas mínimas (§5).
- **Tomado de otros sin rehacer:** `Q ≍ C log C`, `log d_q ≍ q³ log C`, `1/σ`, `1/ρ`, la potencia `H^{2048}`, y que con el
  recorte 03 `τ = σ/2048` (informes 31 y 33). Sin 03 no estudié la altura de `1/τ`.
- No dice nada de Part000–017, donde están los cuellos en `exp₄` del informe 16.
- No hice cómputo ni compilé nada.

## Primer paso que falla o falta

Ninguna línea falla contra `exp₄`. Lo primero que falta es una cota explícita para las tres elecciones de §5.

## Siguiente paso concreto

1. Agregar a la tabla de umbrales las filas de §3: `Tiny`, `Small`, `FixedTest`, `FixedOK` y `Trials`. El `grep` de
   control es `\b(Tiny|Small|FixedTest|FixedOK|BinaryOK|Trials)\b`, además de `∀ᶠ`.
2. Reemplazar los `.exists` de Part035:1734, 1753 y 1847 por versiones con `d ≤ cota(A, ρ, σ, q)`, empezando por
   `packet_log` (Part033:445), que es de donde salen todas.

ESTADO: PARCIAL — 206 líneas sin `∀ᶠ` clasificadas (66 con condición propia) y 36 enunciados con el filtro dentro de una definición; ninguno supera `exp₃` con escalas mínimas, y tres `.exists` de Part035 quedan sin cota en el término compilado.
