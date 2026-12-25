# Encargo 24 · Tabla de umbrales: Part010 a Part013 (lector a)

24/12/2026. Autor: frente 24-a del enjambre (`claude-fable-5-2`), un agente, sin subagentes. **Sin gate.**
Fuente: `~/howe82` (existe; sólo lectura; nada editado ni recompilado). Rutas relativas a `Conjectures/Erdos/P82/`.
Todo es lectura de código: nada de esto es un teorema. No abrí ningún informe `2x_…` ni `3x_…`.

**Conteo** (`grep -c "∀ᶠ"`): Part010 0, Part011 1, Part012 26, Part013 10. Total 37. **Coincide** con lo esperado.

## Primero lo malo

- **Filas `> exp₄`: ninguna.**
- **Filas SIN DECIDIR: ninguna**, con tres salvedades que no son mías de decidir en este rango:
  1. Las alturas de los parámetros (`1/ξ`, `m`, `1/δ`, `g`, `1/η₀`, `1/ρ`, `a`) las tomo de la tabla del informe 16
     con 02 + 03 aplicados. No las rederivé. Si alguna sube, suben las filas que la usan.
  2. `envelope` (Part013:22) incluye `eventually_numeric hA` = `Scale.finish_budget A (1/5000)` (Part003:1248,
     1341), que está **fuera de mi rango**. Leí sólo su firma y su `filter_upwards`: depende de `A` y de una
     constante absoluta; sus ingredientes `edit_scales` y `test_bound` piden `L ≥ 8`, `log L ≥ 4`, `raw L 24 ≥ 2`.
     **No leí `budget_strict` (Part003:1093).** Para superar `exp₄` tendría que pedir `log L ≥ exp₂(X)` a partir
     sólo de `A ≍ C`; en Part003 no aparece ningún `log (log …)` (búsqueda de texto: 0). Queda para quien lea Part003.
  3. `eventually_room` (Part011:2046) usa un primitivo **sin umbral explícito**:
     `isLittleO_log_rpow_rpow_atTop`, que da `(log K)^{(2b+2)·3} ≤ K/10000` «para `K` grande». En el único uso
     que llega al teorema final `b = 80` está fijo, así que es una constante absoluta sin calcular (afecta a `c`,
     no a la altura).
- **Hallazgo que no está en la tabla del informe 16** (no cambia la altura máxima): `eventually_select`
  (Part012:190) pide `log(A·L) ≥ 100/e` con `e = ξ'/(4A) = ξ/(32A)`, o sea `log(AL) ≥ 3200A/ξ`. Con `1/ξ` de
  altura 1 eso es `n ≥ exp₃`. Es un cuello de `exp₃` más, del mismo tipo que `ratio_lean`.

## Cómo se instancian los parámetros (leído)

- `Post.parameters` (Part014:1524–1553), con `ξ' := ξ/8`, `l := capRate ξ σ D`, `B := spaceRate D`:
  - `Ent.eventually_row_bound … hξ'` → `m` (l. 1540) y `… hδ` → `g` (l. 1542). Internamente `prior_depth` con
    `ξ'/25` y `δ/25` (Part013:401).
  - `Ent.eventually_prior_bound … hδ a` (l. 1547) → `prior_cost` con `δ` (Part013:415).
  - `Tilt.eventually_sampling hA (c := 1/(2A)) hξ' hη hB` (l. 1544–1545): `η` es el `η₀` de `ScaleCB.choose`
    (Part009:1900–1907, vía `uniform` y `Arc.parameter_window`). De ahí sale `ρ`.
  - `envelope hA hρ ξ` (l. 1546) con ese `ρ`.
- `Condition.eventually_condition hA hs hs' hξ` (Part014:1654, dentro de `eventually_matrix`), con `σ`, `ξ` del pool.
- Las dos llegan a `construct_sample` (Part017:549–550), con `a = Bank.expandedBound C + 2` y filtro sobre
  `n : ℕ` compuesto con `L = log n`. `construct_sample` entra al teorema por Part017:563.
- **Variable del filtro:** salvo la última fila (`n : ℕ`), todos corren sobre un real `L` (o `K = A·L`), que en el
  uso final es `L = log n`. Entonces «`L ≥` altura `k`» es `n ≥ exp_{k+1}` y «`log L ≥` altura `k`» es `n ≥ exp_{k+2}`.

Alturas usadas (informe 16, 02 + 03): `A`, `1/σ`, `D`: 0; `1/ξ`, `1/l`, `u`: 1; `m`, `1/δ`, `g`, `1/α`, `1/η₀`,
`1/ρ`, `2^{d+1}`: 2; `a`: absoluta.

Nota sobre `raw_tendsto p`, `senders_tendsto`, `width_tendsto`: se prueban por `Tendsto`, pero la condición que
se extrae es explícita (`L/(log L)^p ≥ X`, etc.). El umbral real es el máximo entre la solución y el punto desde
donde `raw` es creciente (`L ≥ e^p`, absoluto; el mayor `p` del rango es 2198).

## Tabla (37 filas)

P = primitivo, D = derivado. «Camino» = llega a `construct_sample`.

### Part011 (1)

| # | Línea · lema | Variable | Condición garantizada | Umbral leído en la prueba | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 1 | 2046 · `Series.eventually_room {b c e}` | `K` (= `A·L`) | `Room K (K/m) … W m`, `100 ≤ cW`, `100 ≤ eW`, `W² ≤ L^{4b+5}`, `100W ≤ L^{10b+20}` | `K > 0`; `log K ≥ 1000`; `log K ≥ 100/c`; `log K ≥ 100/e`; `10000(log K)^{3(2b+2)} ≤ K` (little-o, sin umbral explícito; `b = 80`) | P | **exp₃**: `c = 1/(2A)`, `e = ξ/(32A)` ⇒ `log(AL) ≥ 3200A/ξ`, altura 1 en `log L` | sí (→ fila 2 → 7) |

### Part012 (26)

| # | Línea · lema | Variable | Condición garantizada | Umbral leído en la prueba | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 2 | 10 · `Series.eventually_scales {B c e}` | `K` | `Bounds K M α δ W m R J c e` | el de la fila 1 | D (1) | **exp₃** | sí (l. 196) |
| 3 | 51 · `Tilt.eventually_qe {B}` | `K` | `Sampled base G p K M δ J T F` bajo hipótesis | el de la fila 2 | D (2) | no llega al teorema: **0 usos** en el proyecto (si se instanciara como la fila 7, exp₃) | **no** |
| 4 | 94 · `eventually_power hA a b` | `L` | `1 ≤ (log AL)^a ≤ (log L)^b` | `L > 0`; `log L ≥ max(log A, 2^a)`; `a ∈ {82, 820}` | P | ≤ exp₂ (constante absoluta `exp₂(2^820·log 2)` y `L ≥ A`) | sí (5, 6) |
| 5 | 117 · `eventually_class_count hA` | `L` | existe `N ≤ ⌈(log L)^83⌉` con `(log AL)^82 ≤ 2N ≤ 3(log AL)^82` | fila 4 con `a = 82` | D (4) | ≤ exp₂ | sí (l. 197) |
| 6 | 127 · `eventually_op hA` | `L` | `exp(−(log L)^840) ≤ exp(−(log AL)^820)` | fila 4 con `a = 820` | D (4) | ≤ exp₂ | sí (l. 1800) |
| 7 | 190 · `eventually_select {A c e}` | `L` | existe `N` y `MaySelect A L c e N` | fila 2 en `K = A·L` con `B = 80`; fila 5; `L > 0`; `log L > 0`; `log_power_large 72 A`: `log L ≥ max(A, 1)` | D (2, 5, Part003:994) | **exp₃** (`log(AL) ≥ 3200A/ξ`) | sí (l. 1161) |
| 8 | 229 · `Support82.eventually_window hA hξ` | `L` | `Window A ξ L` | `A·L > 1`; `cutoff_large hA 0 3`: `60·(log AL)^325 ≤ AL`, `log L ≥ 1`; `log_power 80 (20000A/ξ)` en `AL`: `(20000A/ξ)(log AL)^80 ≤ AL` | P (con Part008:884, 891) | ≤ exp₂ (`L ≥ (1/ξ')·polilog`, altura 1 en `L`) | sí (l. 1128) |
| 9 | 280 · `eventually_tests hA hξ` | `L` | polinomio de grado 6 en `t ≤ L`, `k ≤ 2AL` es `≤ exp(ξL/4)` | `L ≥ 2A`; `(24/ξ)·log L ≤ L`; `L ≥ 9` | P | ≤ exp₂ (altura 1 en `L`) | sí (l. 1162) |
| 10 | 943 · `CBS.rounds {α}` | `L` | existe `r` con `αL ≤ r ≤ 2αL` | `αL ≥ 1` | P | **exp₃** en su peor uso: con `β = ξ'η₀²/(16·1024²M²)` (l. 1084), `L ≥ 1/β`, altura 2 en `L`. Con `α/2 = ξ'/32` (fila 11): exp₂ | sí |
| 11 | 952 · `even_rounds {α}` | `L` | existe `r` con `αL ≤ 2r ≤ 2αL` | fila 10 con `α/2`; `α = ξ'/16` | D (10) | ≤ exp₂ (`L ≥ 32/ξ'`) | sí (l. 1084) |
| 12 | 961 · `budget {σ M}` | `L` | `4 ≤ σL`, `ML ≤ e^{σL}`, `(log L)^27 + 1 ≤ σL` | `σL ≥ max(2 log M, 4)`; `(2/σ) log L ≤ L`; `(2/σ)(log L)^27 ≤ L`; `L > 0` | P | **exp₃**: `σ = σ_f` de `far_constants` (l. 912–925), `1/σ_f ≍ M³/(ξ'²η₀²)`, altura 2 en `L` | sí (l. 1084) |
| 13 | 1070 · `far_global_cost` | `L` | para `k ≤ 2AL`, `z ≤ e^{DL}`, `p ≤ (senders L+1)^k`: existen `r,u,m,d,τ,δ` con costo `≤ exp(−5AL)` | filas 11 (`α`), 10 (`β`), 12 (`σ_f`, `M`); `senders_upper` (Part008:927: `raw L 24 ≥ 2`, `log L ≥ 2`); `L ≥ 1` | D (10, 11, 12) | **exp₃** | sí (l. 1125) |
| 14 | 1124 · `Tilt.eventual_suite` | `L` | `SuiteScale A ξ η ρ D L` | filas 8 y 13; `log(AL) ≥ 1` | D (8, 13) | **exp₃** | sí (l. 1159) |
| 15 | 1157 · `eventually_sampling` | `L` | existe `N` con `SamplingScale A c ξ η ρ D L N` | filas 14, 7 (con `e = ξ/(4A)`), 9; `senders_upper` | D (7, 9, 14) | **exp₃** | sí (Part014:1544) |
| 16 | 1647 · `Condition.countWords_le hξ` | `L` | `#Word(width L) ≤ exp(ξL/16)` | `L > 0`; `raw L 8 ≥ 1`; `log L ≥ max(1, 64/ξ)` | P | **exp₃** (`log L ≥ 64/ξ`, altura 1 en `log L`) | sí (l. 2084) |
| 17 | 1666 · `ratio_lean hξ` | `L` | `L/log L ≤ ξL/32` y `16 ≤ ξL/32` | `L > 0`; `L ≥ 512/ξ`; `log L ≥ 32/ξ` | P | **exp₃** | sí (l. 2084) |
| 18 | 1739 · `sides_size {A σ}` | `L` | `gpSize ≤ sideSize/8`, `classSize ≤ gpFraction/8·sideSize`, `e^{L/2} ≤ sideSize` | `L ≥ 64`; `L ≥ 512/σ`; `log L ≥ 8` | P | ≤ exp₂ (`1/σ` de altura 0) | sí (l. 2083) |
| 19 | 1764 · `nClass_bound` | `L` | `N ≤ ⌈(log L)^83⌉ ⇒ N ≤ L` | `raw L 83 ≥ 2`; `log L ≥ 1` | P | ≤ exp₂ (absoluto) | sí (l. 2084) |
| 20 | 1778 · `sender_bound` | `L` | `0 < senders L ≤ L` | `senders L > 0`; `log L ≥ 2`; `raw L 24 ≥ 2`; `L > 0` | P | ≤ exp₂ (absoluto) | sí (l. 2083; también Part028:1968) |
| 21 | 1789 · `sum_penalty` | `L` | `exp(−√L) ≤ 1/16` | `L ≥ 256` | P | ≤ exp₂ (absoluto) | **no**: 0 usos |
| 22 | 1797 · `gp_comparison hA` | `L` | `exp(−(log L)^1100) ≤ qeBound A L` y `3·exp(−(log L)^1098/8) ≤ qeBound A L` | fila 6; `log L ≥ 64` | D (6) | ≤ exp₂ | sí (l. 2084) |
| 23 | 1849 · `log_power_le c k` | `L` | `(log L)^k ≤ cL` | `raw L k ≥ 1/c`; `log L > 0`. Usos: `(1/2, 1099)` y `(ξ/8, 1099)` | P | ≤ exp₂ (`L ≥ (8/ξ)·polilog`, altura 1 en `L`) | sí (l. 2047) |
| 24 | 1856 · `small_tiny` | `L` | `tiny L ≤ 1/(64L²)` | `L ≥ 8`; `log L ≥ 32` | P | ≤ exp₂ (absoluto) | sí (l. 2048) |
| 25 | 1900 · `variance_fits` | `L` | `0 < momentLimit L` y `senders² + senders³·8(log L)^4/L ≤ momentLimit/8` | `variance_small 8 d` (Part003:1214) con `d = (1/5000)²/1024`: `L > 0`, `log L ≥ 2`, `log L ≥ 36/d ≈ 9,2·10¹¹`, `raw L 24 ≥ 2`; `width L > 0` | P | ≤ exp₂ (absoluto: `n ≥ exp₂(9,2·10¹¹)`) | sí (l. 2083) |
| 26 | 2045 · `eventually_caps hξ` | `L` | `Caps ξ L` | `L ≥ 1`; `log L ≥ 4`; fila 23 dos veces; fila 24 | D (23, 24) | ≤ exp₂ | sí (l. 2083) |
| 27 | 2082 · `eventually_allowed {A σ ξ}` | `L` | `Allowed A σ ξ L` | filas 26, 18, 20, 25, 16, 17, 19, 22; `log L > 0` | D | **exp₃** (por 16 y 17) | sí (Part013:587) |

### Part013 (10)

| # | Línea · lema | Variable | Condición garantizada | Umbral leído en la prueba | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 28 | 22 · `Post.envelope hA hρ ξ` | `L` | `Envelope A L ξ ρ` | `L > 0`; `eventually_numeric hA` (Part003, ver salvedad 2); `log L > 0`; `log_power_large 80 4`: `log L ≥ 4`; `raw (AL) 80 ≥ 1`; **`CBS.tilt_window hA hρ`** (Part008:1032): `log L ≥ max(6A/ρ, 1)`; `raw L 2198 ≥ 1` | D (Part008:1032 y Part003) | **exp₄**: `1/ρ` de altura 2 en `log L` | sí (Part014:1546) |
| 29 | 216 · `CBS.prior_scalar_pow hδ N` | `L` | `M ≤ e^{δL/2}`, `P ≥ e^{−(log L)^1099}` ⇒ `e^{−δL}M/P ≤ 1/L^N` | `(4/δ)(log L)^1099 ≤ L`; `exp_linear (δ/4) N` (Part008:1325, 1318): `(4N/δ) log L ≤ L`, `L > 0` | P | **exp₃** (`1/δ` de altura 2 en `L`) | sí (30) |
| 30 | 230 · `prior_scalar hδ` | `L` | lo mismo con `N = 7` | fila 29 | D (29) | **exp₃** | sí (l. 280) |
| 31 | 236 · **`prior_density hδ d a`** | `L` | `K ≤ exp(aL/(log L)^4)` ⇒ `2^{d+1} log K ≤ δL/8` | `log_power_large 4 (8·2^{d+1}·a/δ)`: `log L ≥ max(8·2^{d+1}a/δ, 1)`; `L > 0`; `log L > 0` | P | **exp₄**: tres instancias `(2^{d+1}, δ*)` = `(m, ξ'/25)`, `(g, δ/25)`, `(2^{d+1}, δ)`; `2^{d+1}/δ*` de altura 2 en `log L` | sí (l. 256) |
| 32 | 249 · `prior_depth` | `L` (tras `∃ d, ∀ a`) | `2^{d+1}+2 ≤ senders L` y `momentCost C l R K d ≤ e^{δL/4}` | `senders L ≥ 2^{d+1}+2` (`L/(log L)^24 ≳ 2^{d+1}`: altura 2 en `L`); fila 31; `L > 0`. `d` de `Ent.choose_depth` con `δ/4` | D (31) | **exp₄** | sí (l. 269, 401) |
| 33 | 266 · `prior_moment` | `L` | lo mismo, con `a` fijo | fila 32 | D (32) | **exp₄** | sí (l. 278) |
| 34 | 274 · `prior_cost` | `L` | además `e^{−δL}·momentCost/P ≤ 1/L^7` | filas 33 y 30; `L > 0` | D (30, 33) | **exp₄** | sí (l. 415) |
| 35 | 399 · `Ent.eventually_row_bound` | `L` (tras `∃ g, ∀ a`) | `g+2 ≤ senders L` y `RowBound l D ξ a L g` | fila 32 con `ξ/25` | D (32) | **exp₄** (dos llamadas: `ξ'` y `δ`) | sí (Part014:1540, 1542) |
| 36 | 414 · `Ent.eventually_prior_bound` | `L` | `PriorBound l D δ a L` | fila 34; `L > 0` | D (34) | **exp₄** | sí (Part014:1547) |
| 37 | 562 · `Condition.eventually_condition` | **`n : ℕ`**, `L = log n` | para toda configuración preparada con `R.ncard = n`: existen `w, s, μ, C` con `Selected` y `OrdinaryData` | fila 27 en `L = log n`; `n > 0` | D (27) | **exp₃** | sí (Part014:1654 → Part017:549) |

## Qué queda probado

Nada sube a PROBADO: es una tabla de lectura.

- **PARCIAL (lectura, 37 de 37 filas con la prueba leída dentro del rango):** en Part010–013 ningún `∀ᶠ` pide
  `n` por encima de `exp₄`, tomando las alturas de parámetros del informe 16.
- Reparto: **7 filas en `exp₄`** (28, 31–36), **14 en `exp₃`** (1, 2, 7, 10, 12–17, 27, 29, 30, 37),
  **14 en `≤ exp₂`** (4–6, 8, 9, 11, 18–20, 22–26) y **2 que no llegan al teorema** (3 y 21, sin usos).
- Las 7 filas de `exp₄` son **dos primitivos** y sus derivados: `tilt_window` con `ρ` (entra por la fila 28;
  el primitivo está en Part008:1032) y `prior_density` (fila 31, primitivo de este rango; 32–36 lo heredan).
  Coincide con los cuellos del informe 16 que caen en este rango. `pattern_uniform` (Part008) no pasa por acá.
- Cuenta de las dos, para que se pueda cotejar: fila 28, `log L ≥ 6A/ρ` con `1/ρ = M/σ_f` y `1/σ_f` polinomial en
  `M`, `1/ξ'`, `1/η₀` ⇒ `log L ≥ exp₂(O(X))` ⇒ `n ≥ exp₄(O(X))`. Fila 31, `log L ≥ 8·2^{d+1}a/δ*` con `2^{d+1}`
  y `1/δ*` de altura 2 y `a` absoluta ⇒ lo mismo. Ninguna tiene un logaritmo más.

## Qué no

- No rederivé las alturas de `m`, `δ`, `g`, `η₀`, `ρ`, `2^{d+1}` ni que `a` sea absoluta: son del informe 16.
- No leí `budget_strict` (Part003:1093), ingrediente de la fila 28 (salvedad 2).
- El umbral del little-o de la fila 1 es una constante absoluta que no calculé (salvedad 3).
- No verifiqué la cadena `construct_sample → target` más allá de Part017:563.

## Primer paso que falla o falta

No falla ninguno dentro del rango. Falta: leer `budget_strict` (Part003:1093) para cerrar la fila 28, y que el
lector de Part008–009 y Part014 confirme las alturas de `η₀` y `ρ` que heredan las filas 10, 12–15 y 28.

## Siguiente paso concreto

Cotejar fila por fila con el lector b. Puntos donde espero diferencias: (i) la fila 7 en `exp₃` por
`log(AL) ≥ 3200A/ξ`, que el informe 16 no lista; (ii) la fila 10, que vale `exp₃` o `exp₂` según la llamada;
(iii) las filas 3 y 21, que no tienen usos.

ESTADO: PARCIAL — 37 filas (coincide el conteo), 0 por encima de `exp₄`, 7 en `exp₄` (`tilt_window` con `ρ` y `prior_density` con sus derivados), 0 SIN DECIDIR; queda sin leer `budget_strict` de Part003, ingrediente de la fila 28.
