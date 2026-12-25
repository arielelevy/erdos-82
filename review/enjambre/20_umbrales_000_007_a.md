# Encargo 20 · Tabla de umbrales: Part000 a Part007 (lector a)

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. **Sin gate.** Tanda 3, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura; nada editado ni recompilado). Todo es lectura del
código: ninguna fila es un teorema. Notación del informe 16: `X := C⁵log⁶C`, «altura `k`» = `exp_k(O(X))`,
`L = log n`. Leí del informe 16 la respuesta corta y los §1–4; no abrí ningún informe `2x_…`/`3x_…`.

**Conteo.** `grep -c "∀ᶠ"`: Part000 6, Part001 4, Part002 3, Part003 18, Part004 4, Part005 0, Part006 0, Part007 1.
Total **36**. **Coincide** con lo esperado, archivo por archivo.

## Primero lo malo

**Filas `> exp₄`: ninguna** (0 de 36).

**Filas SIN DECIDIR dentro de mi rango: 3** (todas son definiciones `Prop` o un lema paramétrico cuyo umbral vive
en su prueba o en sus llamadores, fuera de Part000–007):

1. **Part000:547 (`SplitLemma`, definición).** El `∀ᶠ n` es parte de un enunciado; el umbral lo fija quien lo
   prueba (`Update.split_of_trials`, Part017:524, y aguas arriba `direct_trials`, Part036). No leí esa prueba.
   El informe 16 da la rama `SplitLemma` en `exp₃` «dado por bueno, sin releer». SIN DECIDIR acá.
2. **Part000:557 (`PoolLemma`, definición).** Ídem: lo prueba `pool_lemma` (Part015:113) o, con el recorte 03,
   `pool_lemma_flat`. Fuera de mi rango. SIN DECIDIR acá.
3. **Part001:1371 (`SampleConstruction`, definición).** Lo prueba `construct_sample` (Part017:544–550) como
   intersección de `bank_preparation`, `eventually_matrix` y `Post.parameters`. Los dos primeros reciben de mi
   rango sólo filas `≤ exp₂` (abajo); `Post.parameters` es donde el informe 16 ubica los cuellos `exp₄`. Altura
   `exp₄` **según el informe 16, no leída por mí**. SIN DECIDIR acá.

**Fila paramétrica que transporta el cuello (no es SIN DECIDIR, pero se avisa):** Part003:995, `log_power_large p x`,
pide `log L ≥ max(x, 1)`. Su altura es la de `x` más 2. Las llamadas **de mi rango** dan `≤ exp₂`. Las de fuera
(`grep` de todo el proyecto, 10 llamadas): Part008:1037 con `x = 6A/η` (`tilt_window`; es el cuello `exp₄` del
informe 16), Part013:238 con `x = 8·2^{d+1}·a/δ` (`prior_density`; el otro cuello `exp₄`), Part008:1951 con `2C`,
Part012:199 con `A`, Part013:26 con `4`. Ninguna llamada, ni dentro ni fuera, le pasa un `x` que yo vea de altura
mayor que 2 **si** las alturas de `η`, `δ`, `2^{d+1}` son las del informe 16 (eso no lo releí: es de otro rango).

Además, **Part000:142 (`Exclusion`)** es la definición del enunciado final: su umbral es el máximo de todo el
proyecto (por `exclude`, Part001:1378–1390: `N ≥ n₀²` con `n₀` el umbral conjunto de `PoolLemma` y
`SampleConstruction` evaluados en `|R| ≥ √N`; elevar al cuadrado no cambia la altura). La cuento como «no es un
umbral propio», no como SIN DECIDIR.

## Qué queda probado

Nada sube a PROBADO: es una tabla de lectura. Como lectura (PARCIAL):

- **PARCIAL (lectura, 33 filas decididas de 36):** ningún `∀ᶠ` de Part000–007 introduce por sí mismo un umbral
  por encima de `exp₂` en `n`. Los primitivos del rango piden, a lo sumo, `log L ≥ O(A²)` con `A = 4(C+1)`
  (`budget_strict`) o `log N ≥ O(C² log C)` (`scales`); el resto son constantes absolutas.
- **Constantes absolutas grandes, que no dependen de `C`** (altura 0 en la convención del 16, pero numéricamente
  enormes; las anoto porque «`≤ exp₂`» ahí quiere decir `exp₂(cte)` y no `exp₂(O(X))` con constante chica):
  - `eventually_scale` (Part001:1612): `log q ≥ 10⁶`, `log q ≥ 20000/r²`, `log q ≥ N₀` con `q = width L ≈
    L/(log L)⁸`; `r = min(½, √(ρ₀/(2D₀)))`, `ρ₀ = 1/(256e²·17500)` (Part003:92), `D₀ = (32b+2)·2048·opConstant`,
    `b = max(0, −log(ρ₀/(64(momentConstant+1))))` (Part002:385–399), `N₀` de `central_threshold` (Part001:1547,
    existencial por límite, sin valor). O sea `n ≥ exp₂(e^{cte})` con `cte ≥ 10⁶`: un número fijo.
  - `variance_small 8 ((1/5000)²/1024)` (Part012:1902): `log L ≥ 36·1024·25·10⁶ ≈ 9,2·10¹¹`.
  - `trial_estimates` (Part004:1535): `log L ≥ 2C_b`, `C_b = 3068 + 4320K`, `K` de `Shift.transfers`
    (existencial, sin valor leído). `expandedBound C_b = 4 + 216·C_b·(2^{648}+1)` (Part004:1469–1475) es el `a − 2`
    de `prior_density`: absoluto.
  - `budget_strict` con `c = 1/5000`: `log L ≥ 512·A·25·10⁶ = 1,28·10¹⁰·A`.

## Tabla (36 filas)

Columnas: línea · lema · variable del filtro · condición garantizada · parámetros del umbral y altura · P/D ·
altura en `n` · ¿en el camino a `target`?

«Camino» se decidió con `grep -w` del nombre en los 37 archivos. Cadena leída: `target` (Part036:261) →
`from_direct` (Part027:7) → Part017:563 `conditional_limit (pool_of_ggmt …) (construct_sample …)` → (no leí
`conditional_limit`; doy por bueno que usa `exclude` y `from_exclusion`, Part001:1378 y Part000:162).

### Part000 (6)

| Línea | Lema | Variable | Condición | Parámetros / altura | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 142 | `Exclusion` (def) | `n` | no hay `G` con `Bad C G` en `n` vértices | todo el proyecto | def | no es umbral propio (es el enunciado final) | sí (`exact_limit`, 146; `from_exclusion`, 162) |
| 547 | `SplitLemma` (def) | `n = \|W\|` | regular de tamaño `⌈A log n⌉` o `RefSplit` | `ρ, σ, A, M, τ`; `C` existencial | def | **SIN DECIDIR** (prueba fuera del rango; 16 dice `exp₃` sin releer) | sí (Part014:1143, 1862; Part015:62, 113; Part017:524) |
| 557 | `PoolLemma` (def) | `n = \|R\|` | `Conclusion G R σ D ξ M B (exp(−log n/log log n))` | `C, ρ, σ, M, B`; `D, ξ` existenciales | def | **SIN DECIDIR** (prueba en Part015 / `Flat03`) | sí (`exclude`, Part001:1378) |
| 2136 | `strengthen`, hipótesis `hgeom` | filtro `l` genérico sobre `α` | `u n k ≤ (d²)^k` para `0<k≤t n` | es hipótesis, no umbral | — | no es un umbral en `n` | no: `grep -w strengthen` da 0 usos |
| 2138 | `strengthen`, conclusión | ídem | `u n k ≤ d^k·b` | `hgeom` ∩ (2141) | D | no es un umbral en `n` (filtro genérico; lema sin usar) | no |
| 2141 | `strengthen`, `have h` | ídem | `u n k ≤ d^k·b` para `k < N`, con `d^N < b` | `N = N(d, b)`; `hsmall` (límites puntuales, sin tasa) | D | no es un umbral en `n`; además no es cuantitativo (viene de `Tendsto`) | no |

### Part001 (4)

| Línea | Lema | Variable | Condición | Parámetros / altura | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 1290 | `Rich.scales` | `N` (= el `n` original) | `Nonempty (Scale C ρ σ N)` | prueba 1311–1315: `N > 0`, `log N ≥ 256`, `log N ≥ 64/ρ`; `ρ = (1−e^{−β})/4`, `β = σ/(64(C+2))`, `σ = 1/(8K)`, `K > max(1, 128aC)`, `a = −log(1−e^{−1/(128C)})` (`weights`, 1216–1226). `64/ρ = O(C² log C)`: altura 0 (polinomio en `C`) | P | **≤ exp₂** (de hecho `n ≥ exp(O(C² log C))`) | sí (`reservoir`, 1328) |
| 1325 | `Rich.reservoir` | `N` | existe `R`, `√N ≤ \|R\|`, rico, con `F ≤ 2C log\|R\|` adentro | `scales` ∩ `N > 0` | D | **≤ exp₂** | sí (`exclude`, 1380) |
| 1371 | `SampleConstruction` (def) | `n = \|R\|` | `Conclusion … 1100 83 …` ⟹ `HasSample G (A/2·log n)` | `A, ρ, σ, D, ξ` | def | **SIN DECIDIR** acá (`construct_sample`, Part017:544; `exp₄` según 16) | sí |
| 1612 | `Matrix82.eventually_scale B r` | `q` (se instancia `q = width L`, `L/(log L)⁸ ≤ q ≤ 2L/(log L)⁸`) | `Round82.Scale t q m (m/8) B r` para `t ≤ q/log³q`, `m ≥ 20 log q` | prueba 1617–1622: `q ≥ 16`, `q ≥ 49π²B`, `q > 1/r²`, `log q ≥ 10⁶`, `log q ≥ 20000/r²`, `log q ≥ N₀`. Único uso: `B = opConstant`, `r` de `choose_radius rho_pos`: **absolutos** | P | **≤ exp₂** (constante absoluta: `L ≳ e^{cte}`) | sí (`eventual_lift`, Part003:827) |

### Part002 (3)

| Línea | Lema | Variable | Condición | Parámetros / altura | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 404 | `grid_asymptotic c` | `q` | `(2(10⁵t+2))^t ≤ exp(cq/2)` | prueba 406–407: `log q ≥ 200004`, `log q ≥ 4/c`, `q > 0`. Único uso: `c = min(10⁻⁴, e^{−b})`, `b` absoluto | P | **≤ exp₂** (absoluta) | sí (435) |
| 428 | `eventually_error b δ` | `q` | `errorRate t q b < δ` | `grid_asymptotic c` ∩ `q > 2 log(3/δ)/c` (435–436). Usos: `δ = 1/32` (Part003:878, vía 1/16) y `δ` de `eventually_good` | D + P | **≤ exp₂** (absoluta) | sí (Part003:878) |
| 461 | `eventually_good b δ` | `q` | fracción de matrices no `Good` `< δ` | `eventually_error b δ` | D | **≤ exp₂** (absoluta) | no: sólo lo usa `eventually_rounded` (Part003:837), que no tiene usos |

### Part003 (18)

| Línea | Lema | Variable | Condición | Parámetros / altura | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 752 | `Scale.matrix` | `L` | `senders L > 0`, `senders ≤ width/log³width`, `20 log width ≤ mult` | prueba 755–761: `L>0`, `log L ≥ 2`, `log width > 0`, `raw L 8 ≥ 1`, `raw L 24 ≥ 2`, `width, senders > 0`. Sin parámetros | P | **≤ exp₂** (absoluta) | sí (`bank`, 801; `scaled_words`, 919) |
| 795 | `Scale.bank h₀` | `L` | `b = width·mult = 2^h`, `h ≥ max(2,h₀)`, `t` par, `32(⌊10 t log q⌋+1) ≤ b` | `matrix` ∩ `log width ≥ 32` ∩ `senders ≥ 2^{max(2,h₀)}`. Único uso: `h₀ = 0` (Part004:1702) | D + P | **≤ exp₂** (absoluta) | sí (`Bank.scaled`) |
| 822 | `eventual_lift` | `q` | `Good b` ⟹ `Rounded w m (4q/20000)` | `eventually_scale opConstant r` | D | **≤ exp₂** (absoluta) | sí (876) |
| 833 | `eventually_rounded δ` | `q` | fracción no `Rounded` `< δ` | `eventual_lift` ∩ `eventually_good b δ` | D | **≤ exp₂** si `δ` es absoluto; sin llamadores | no (0 usos) |
| 859 | `bit_error δ` | `q` | `4/q^{19} < δ` | prueba 862: `q > 4/δ`, `q ≥ 1` (pide más de lo necesario). Único uso: `δ = 1/32` | P | **≤ exp₂** (absoluta) | sí (878) |
| 872 | `eventually_rounded_balanced δ` | `q` | fracción no (`Rounded` ∧ `Balanced`) `< δ` | `eventual_lift` ∩ `eventually_error b (δ/2)` ∩ `bit_error (δ/2)` ∩ `q ≥ 2` | D | **≤ exp₂** (absoluta con `δ = 1/16`) | sí (908) |
| 904 | `eventually_uniform_words δ` | `q` | lo mismo como probabilidad uniforme | `eventually_rounded_balanced δ` | D | **≤ exp₂** | sí (919) |
| 915 | `scaled_words δ` | `L` | lo mismo con `t = senders L`, `q = width L`, `m = mult L` | `Scale.matrix` ∩ (`eventually_uniform_words δ` compuesto con `width_tendsto`). Usos: `δ = 1/16` (1323 y Part014:1655) | D | **≤ exp₂** (absoluta; el paso `q → L` cuesta `L ≳ q·(log q)⁸`) | sí (`eventually_matrix`, Part014:1655 → `construct_sample`) |
| 995 | `Scale.log_power_large p x` | `L` | `x ≤ (log L)^p` | prueba 996: `log L ≥ max(x, 1)` (no la raíz `p`-ésima). Altura = altura de `x` + 2 | P | **paramétrica**: `≤ exp₂` en las llamadas del rango (`4`, `8`, `4A²`, `512A/c²`, `MA`, `A`); **`exp₄` en Part008:1037 y Part013:238 según 16** (fuera de mi rango) | sí |
| 1094 | `Scale.budget_strict A c` | `L` | cotas de `senders`, `width`, `tol`, y `Moment.cost < 1` | prueba 1103–1110: `L ≥ 16`, `L ≥ 32A`, `log L > 0`, `log_power_large` con `4`, `8`, `4A²`, `512A/c²`, `raw 24 ≥ 2`, `raw 80 ≥ 1`, `width > 0`. Único uso efectivo: `c = 1/5000`, `A = 4(C+1)` (el `A` de `exclude`, Part001:1383): `log L ≥ max(4A², 1,28·10¹⁰A)`, altura 0 | P | **≤ exp₂** (`n ≥ exp₂(O(C²))`) | sí (`finish_budget`, 1260) |
| 1134 | `Scale.budget A c` | `L` | lo mismo con `≤` | `budget_strict` | D | **≤ exp₂** | no (`grep -w budget`: ningún uso de `Scale.budget`) |
| 1168 | `edit_scales` | `L` | `exp(−log^{1098}L) ≤ 1/8` y `exp(−log^{1098}L/2) ≤ 1/L²` | `L ≥ 8`, `log L ≥ 4` | P | **≤ exp₂** (absoluta) | sí (1260) |
| 1184 | `test_bound` | `L` | `senders² + senders ≤ L³` | `L ≥ 2`, `log L ≥ 2`, `raw 24 ≥ 2` | P | **≤ exp₂** (absoluta) | sí (1260) |
| 1215 | `variance_small M d` | `L` | `senders² + senders³·M·log⁴L/L ≤ d·width²` | prueba 1218–1221: `L>0`, `log L ≥ 2`, `log L ≥ 4(1+M)/d`, `raw 24 ≥ 2`. Único uso: `M = 8`, `d = (1/5000)²/1024` (Part012:1902): absolutos | P | **≤ exp₂** (absoluta, `log L ≳ 9,2·10¹¹`) | sí por `grep`: `variance_fits` (Part012:1899); no seguí quién usa `variance_fits` |
| 1249 | `finish_budget A c` | `L` | `budget_strict` con `α, β ≤ exp(−log^{1098}L…)`, `η, ε, σ ≤ L^{−7}` | `budget_strict` ∩ `edit_scales` ∩ `test_bound` ∩ `L ≥ 5` | D | **≤ exp₂** | sí (1342) |
| 1280 | `ordinary_balance A M` | `L` | `\|2p − k\| ≤ 2·mult·width` | `L>0`, `log L>0`, `log_power_large 72 (MA)`: `log L ≥ max(MA,1)`, `mult ≥ 1` | P | **≤ exp₂** si `M` es de altura 0; sin llamadores | no (0 usos) |
| 1321 | `Post.fair` | `L` | `P(¬wordOK) ≤ 1/16` | `scaled_words (1/16)` | D | **≤ exp₂** (absoluta) | no (0 usos; Part014:1655 llama a `scaled_words` directo) |
| 1341 | `Post.eventually_numeric A` | `L` | `numeric A L` | `finish_budget A (1/5000)` | D | **≤ exp₂** (`n ≥ exp₂(O(C²))`) | sí (`envelope`, Part013:24) |

### Part004 (4)

| Línea | Lema | Variable | Condición | Parámetros / altura | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 1535 | `Bank.trial_estimates C` | `L` | `trialFactor·log(2s) ≤ trials L` y `(2·width + 216·s·trials)·log⁴L ≤ expandedBound C·L` si `s·log⁵L ≤ CL` | prueba 1538–1540: `L>0`, `log L ≥ max(1, 2C)`, `raw 8 ≥ 1`. Único uso: `C = C_b = 3068+4320K` (absoluta, `K` existencial) | P | **≤ exp₂** (absoluta, valor de `K` sin leer) | sí (`scaled`, 1702) |
| 1605 | `Scale.slots K` | `L` | `N·log⁵L ≤ C·L` para `N ≤` la cota de ranuras | prueba 1611–1616: `L>0`, `log L ≥ 80`, `raw 8 ≥ 1`, `raw 24 ≥ 2`, `log width ≥ 1`, `senders ≥ 1`; `C = 3068+4320K` | P | **≤ exp₂** (absoluta; el umbral no depende de `K`) | sí (`scaled`, 1700) |
| 1697 | `Bank.scaled` | `L` | existe un diseño `AtScale C L S D` | `Scale.bank 0` ∩ `slots K` ∩ `trial_estimates C_b` | D | **≤ exp₂** (absoluta) | sí (`bank_preparation`, Part014:1474 → `construct_sample`, Part017:546) |
| 1718 | `Bank.enlarged_sublinear C ε` | `L` | `\|Enlarged L S\| ≤ εL` | prueba 1721–1722: `log L ≥ max(1, expandedBound C/ε)` (pide eso y no la raíz cuarta). Altura = altura de `1/ε` + 2 | P | **paramétrica, sin llamadores**: `≤ exp₂` sólo si `ε` es de altura 0; con `ε` de altura 2 sería `exp₄` | **no** (`grep -w`: 0 usos) |

### Part005, Part006: 0 apariciones.

### Part007 (1)

| Línea | Lema | Variable | Condición | Parámetros / altura | P/D | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 1075 | `Tilt.eventually_ordinary_counts A` | `L` | `\|\|Pos n\| − AL\| ≤ tol A L` y balance `≤ 2·mult·width` | `L>0`, `log L>0`, `log_power_large 72 A`: `log L ≥ max(A,1)` | P | **≤ exp₂** (`n ≥ exp₂(O(C))`) | no (0 usos; Part012:161 usa `ordinary_counts` directo, con su propio `log_power_large 72 A` en Part012:199) |

## Resumen de la cuenta

- 36 filas. **0 por encima de `exp₄`.**
- **0 filas del rango quedan en `exp₄` por cuenta propia.** Una (Part003:995, `log_power_large`) es el primitivo
  por el que pasan dos de los cuellos `exp₄` del informe 16, con el argumento puesto en Part008 y Part013.
- **3 SIN DECIDIR** (Part000:547, Part000:557, Part001:1371): definiciones cuyo umbral se fija fuera del rango.
- 1 «no es umbral propio» (`Exclusion`), 3 «no es un umbral en `n`» (`strengthen`, sin usar).
- **27 filas `≤ exp₂`** (24 con todos sus parámetros leídos; `budget`, `eventually_rounded` y `ordinary_balance`
  dependen de un parámetro sin instanciar porque no tienen llamadores).
- **2 paramétricas:** Part003:995 (`log_power_large`, arriba) y Part004:1718 (`enlarged_sublinear`, sin llamadores).
- Suma: 27 + 2 + 3 + 1 + 3 = 36.
- Sin usar por `grep -w` (10 filas): `strengthen` ×3, `eventually_good`→`eventually_rounded` ×2, `budget`,
  `ordinary_balance`, `fair`, `enlarged_sublinear`, `eventually_ordinary_counts`.

## Qué no

- No leí las pruebas de `SplitLemma`, `PoolLemma` ni `SampleConstruction` (fuera del rango).
- No releí que `1/η`, `1/δ`, `2^{d+1}` sean de altura 2: es del informe 16.
- No leí `conditional_limit` (Part017) ni quién usa `variance_fits`; «en el camino» es por `grep`, no por
  `#print axioms` ni por grafo de dependencias de Lean.
- `K` (`Shift.transfers`) y `N₀` (`central_threshold`) son existenciales sin valor: son constantes absolutas,
  pero **no** se pueden evaluar. `central_threshold` sale de un `Tendsto` de Mathlib; afecta a `c` explícita, no a la altura.
- No verifiqué con cómputo nada: no hizo falta ningún script.

## Primer paso que falla o falta

Para este rango no falla nada. Falta lo mismo que deja abierto el informe 16: que los argumentos que Part008:1037 y
Part013:238 le pasan a `log_power_large` sean de altura 2 (y no más), y los umbrales de las pruebas de
`SplitLemma`/`PoolLemma`.

## Siguiente paso concreto

1. Cotejar esta tabla fila por fila con la del lector b; mirar primero Part001:1290 (`64/ρ = O(C² log C)`),
   Part003:1094 (`4A²` y `512A/c²`) y la clasificación «absoluta» de Part001:1612.
2. En los rangos que tocan Part008 y Part013, tratar `log_power_large` como punto de control: toda llamada con un
   `x` de altura 3 refuta la lectura.
3. Vigilar `enlarged_sublinear` (Part004:1718): hoy no tiene llamadores, pero es un `log L ≥ cte/ε` listo para
   subir a `exp₄` o más si alguien lo usa con un `ε` de `Post.parameters`.

## Separación de fuentes

- **Leído por mí en el código, esta sesión:** las 36 líneas, sus pruebas cuando son primitivas (Part001:1300–1315,
  1612–1650; Part002:385–445; Part003:752–775, 795–810, 859–930, 994–998, 1094–1130, 1168–1240, 1249–1300;
  Part004:1535–1545, 1605–1616, 1697–1730; Part007:1075–1084), `weights` (Part001:1216–1226), `rho` (Part003:92),
  `opConstant`, `momentConstant` (Part002:50, 233), `trialFactor`, `expandedBound` (Part004:1469–1475), y los
  llamadores Part012:1902, Part013:21–28, Part014:1461–1480 y 1632–1660, Part017:544–550 y 563, Part036:261.
- **Dado por bueno:** las alturas del informe 16 para todo lo que está fuera de Part000–007.

ESTADO: PARCIAL — 36 filas (coincide con lo esperado); 0 superan `exp₄`, 0 quedan en `exp₄` por cuenta propia (una, `log_power_large`, es el primitivo que transporta dos cuellos `exp₄` puestos en Part008 y Part013), 27 son `≤ exp₂`, 2 son paramétricas (una de ellas sin llamadores), 4 no son umbrales propios en `n` y 3 quedan SIN DECIDIR por ser definiciones cuya prueba está fuera del rango.
