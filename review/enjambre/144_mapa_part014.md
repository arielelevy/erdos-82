# 144 · Mapa de `Part014.lean`

Autor: un agente (Fable 5.2), sin gate. Mapa de lectura: nada de lo de abajo se recompiló.
Fuente: `~/howe82/Conjectures/Erdos/P82/Part014.lean`, 1982 líneas, 94 `theorem` y 28 `def`/`structure`
(contados con `grep`). `~/howe82` existe y se usó sólo para leer.

**Leído en la fuente:** líneas 1–190 y 296–1982 enteras. Las líneas 190–296 (signos y caracteres: `dotChar`, `rotate`,
`signDot`) sólo por el índice de declaraciones, sin leer las pruebas.
**Dado por bueno, sin leer:** el contenido de las definiciones importadas (`Sparse`, `Flat`, `Prepared`, `CanPrepare`,
`Four`, `Crossing`, `RefSplit`, `SplitLemma`, `Conclusion`, `AtScale`, `Envelope`, etc.). De las importadas sólo leí
`TuningA`, `TuningB`, `Room`, `cost` (Part013:1099–1136), `trialFactor`, `trials`, `expandedBound` (Part004:1469–1475) y
`raw`, `width` (Part003:616, 635).

## 1. Qué hace el archivo

Es un archivo de **plomería de parámetros**, sin análisis nuevo. Tiene tres bloques.
(a) Líneas 1–928 y 1276–1490: la etapa de «preparación» (`Trace.prepare`, `bank_preparation`): de cuatro bloques
`Pool.Four` más un banco `Bank.Design` saca la estructura `Prepared`, y fija todas las escalas en función de `n`.
(b) Líneas 929–1275 y 1663–1982: el lado «pool»: familias de bloques disjuntos (`Family`, `Block`, `Small`), la
iteración `iter_classes`, y la recursión `get_blocks`/`get_smalls` que arma los cuatro bloques con norma chica.
(c) Líneas 1491–1662: el paquete `Post.Parameters` (elige `m, g, u, N, δ, α, W, η, ρ`) y `Parameters.realize`, que
junta todo en `HasSample G (A/2·L)`; más `eventually_matrix`.
Deja como hipótesis abstractas `Extraction` (1197) y `Reassembly` (1211); se prueban en Part015.

## 2. Definiciones y lemas principales (20)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 16 | `Trace.choose_sparse` | Con `Q b`, `P` planos a nivel `δ ≤ 1/2` y `Sparse … ε`, y un conjunto `good` con al menos la mitad de las ternas de `R³`, hay una terna buena cuyas fibras son planas a `4δ` y `Sparse` a `100ε`. **No es** `Support82.choose_sparse` (Part009:1142), el del recorte 02. |
| 93 | `sparse_initial` | De cotas por columna `δ`, `ε` con `2δ ≤ ε` sale `Sparse` con error `(card I + 1)·ε` tras editar `card I` vértices. |
| 121 / 140 | `Realized` / `realize` | Bajo `TuningB` y `Frequent`, una inmersión trazada `e : Index ↪ V` da subconjuntos `Q'`, `P'` retenidos, sitios, `Sparse η`, planitud `δ` y varianza `≤ 8γ·card P'`. Usa planitud `Δ = 2^u·d` (161). |
| 342 | `Pairing.trace_capped_signs` | Rango `≤ r` sobre `F₂` da un grupo `F` de exponente 2 con `log card F ≤ 2r·log 2`, un `T ⊆ P` con `card T ≥ card P·exp(−l·2r·log 2)` y signos factorizados con `Ent.Cap … l`. |
| 375 / 399 | `Pool.Oriented` / `four_finite` | `Four` (cuatro bloques con cruces) se reescribe como `Q true`, `Q false`, `P`, `W` finitos con sus 19 campos. |
| 457 | `Oriented.trim` | Restringir `P` a `P₀` cuesta: la mitad de `W`, `δ' ≥ 2δ`, y norma `η` si `ε√(2·card P) ≤ η√(card P₀)`. |
| 503 / 560 | `Capped` / `prepare_caps` | `Oriented` + `TuningA` ⇒ `T ⊇ P₀`, `W₀` con `card T ≤ card P₀·exp(1/γ)`, varianza `≤ 2γ·card P₀`, tamaños `size₀ ≤ thin·card P₀`. |
| 680 | `Trace.prepare` | `IsRich` + `Four` + `TuningA` + `TuningB` + `Frequent` ⇒ `CanPrepare G R D size rank l K ε δ η (8γ)`. |
| 700 / 712 | `Slack` / `eventually_slack` | Paquete de nueve desigualdades entre `L`, `W`, `u`; vale para `L` grande con `W = min(σ/2048, ξ/128)·L` y todo `u ≤ cL/(log L)⁴`. |
| 874 / 912 | `Slack.tuning` / `tuningB` | Para `n` grande y todo `u ≤ c·log n/(log log n)⁴` vale `TuningB` con las escalas de §3. |
| 1008 | `Pool.iter_classes` | Si todo `W ⊆ R` grande tiene `HasSplit … a r δ`, hay una familia de `m` clases disjuntas de tamaño `a^m·card U` con rango `≤ r` y media `≤ 18δ` entre pares. |
| 1061 | `Block.extend` | Un `Block` más una familia `Small` de `m ≤ 3` clases dentro de su lado `T` da `Small` de `m+1` clases, con norma `η` si `2ε ≤ η·b`. |
| 1143 | `local_splits` | `SplitLemma` ⇒ `∃ D`, para `n` grande, todo `W ⊆ R` con `card W ≥ n^{1−σ/16}` tiene `RefSplit`, si `F(G[R]) ≤ C log n`. |
| 1197 / 1211 | `Extraction` / `Reassembly` | Hipótesis (Prop): de rango `≤ D log n` y media chica sacar un par con norma `n^{−ξ}`; y de rango `≤ D(1+log₃ n)log n` y media `err³/64` sacar norma `err/2`. |
| 1337 | `Trace.tuningA` | Para `n` grande vale `TuningA` con las escalas de §3. |
| 1461 | `bank_preparation` | `∃ C`, para `n` grande, toda `Pool.Conclusion G R σ D ξ 1100 B density` da un banco `AtScale C (log n)` y `CanPrepare` con las escalas de §3. |
| 1504 / 1524 | `Post.Parameters` / `parameters` | Para `L` grande existe el paquete `(m, g, u, N, δ, α, W, η, ρ)` con sus siete condiciones (filas, prior, `Ready`, `Budget`, `SamplingScale`). |
| 1570 | `Parameters.realize` | `Parameters` + `Prepared` + `Selected` + `OrdinaryData` ⇒ `HasSample G (A/2·L)`. |
| 1632 | `Condition.eventually_matrix` | Para `n` grande, `Conclusion … 1100 83` + `Prepared` ⇒ existen palabras, `s`, `μ` y clases con `Selected` y `OrdinaryData`. |
| 1862 / 1930 | `get_blocks` / `get_smalls` | Para cada `α > 0` hay `D, ξ` con `Block` de lados `2n^{−α}·card W`, rango `D log n`, norma `n^{−ξ}`; por recursión sobre `m ≤ 3`, familias `Small` de `m+1` clases. |

Auxiliares de costo (sección 1663–1752): `step` (1671), `tau` (1674), `allowance` (1677), `step_cost` (1681),
`tau_le_step` (1695), `total_cost` (1715), `rank_cost` (1735); y `error_window` (1797), `side_compare` (1827).

## 3. Constantes y parámetros que fija

Escalas de la preparación (`tuningA` 1338–1342, `tuningB` 916–919, `eventually_prepare` 1422–1429), con `L = log n`:

| Parámetro | Valor | Línea |
|---|---|---|
| tamaño de entrada `size₀` | `n^{1−σ/1024}` | 1338, 916 |
| tamaño de salida `size` | `n^{1−σ/64}` | 918, 1425 |
| rango | `D·log n` | 1338 |
| norma de entrada `ε₀` | `n^{−ξ}` | 1339 |
| error de edición de entrada `η₀` | `exp(−(log log n)^{1100})` | 1339 |
| tope de entropía `l` = `capRate` | `min(ξ/8, σ/4096) / (2(D+1)·log 2)` | 1340, 1501 |
| tolerancia de varianza `γ` | `(log log n)⁴ / log n`; sale `8γ` | 1340, 1429 |
| adelgazamiento `thin` | `n^{min(ξ/4, σ/2048)}` | 1341 |
| `op` | `n^{−ξ/2}` | 1341 |
| `err` | `exp(−(log log n)^{1100}/2)` | 1342 |
| planitud `d` | `n^{−ξ/4}` | 918 |
| costo de densidad `K` | `exp((c+2)·L/(log L)⁴)`, con `c = Bank.expandedBound C` | 918, 1427 |
| norma de salida `ε` | `n^{−ξ/4}` | 919 |
| planitud de palabras `δ` | `n^{−ξ/8}` | 919 |
| edición de salida `η` | `exp(−(log log n)^{1099})` | 919 |
| tamaño del banco `u` | `≤ c·log n/(log log n)⁴` | 914, 1439 |

Otras:
- `Slack` (700–709): `1000 ≤ log L`; `2048·W ≤ σL`; `128·W ≤ ξL`; `σ ≤ 1/4`; `u(1+|log ρ|) ≤ W`. De ahí `8192·W ≤ L` (747).
- `Room` (822): `ε/δ = n^{−ξ/4}`; exponente `1/8` en `2^u·n^{1/8}` (834).
- `choose_sparse` (26–27): factores `4` y `100`; mitad de las ternas (24).
- `HasSplit` (993): factor `6`; `prepare` da `18δ` (1000). `Block` (1033–1034): `2·a·card R` y `δ/16`.
- `rich_restrict` (1101): `σ → σ/4`, ventana `n^{1−σ/16}`, exponentes `1/8 → 1/5`.
- `local_splits` (1148): llama a `SplitLemma` con `σ/4` y `4(C+1)`. `LocalSplits` (1137–1140): lados `w^{1−τ/64}`,
  `w^{1−τ/16}`, rango `D(1+log(1/τ))·log w`, error `exp(−(log log w)^M)`.
- `Extraction` (1198–1208): `α < σ/8`; entra `n^{−α/2}`, sale `2n^{−α}`; media `err/64 → err/16`.
- `step = (log log n)^{−(B+2)}` (1671); `tau = (log log w)^{−(B+4)}` (1674);
  `allowance = D(B+5)(1+log₃ n)·log n` (1677); número de clases `⌈(log log n)^B⌉` (1716).
- `error_window` (1799): `2000·err_w(M+2) ≤ err_n(M)³`.
- `get_blocks` (1866–1875): `α₀ = min(α, σ/16)`, `τ = min(α₀, σ/4)`, `d = D(1+log(1/τ))`, `M → M+2`.
- `get_smalls` (1943–1950): `β = min(α/2, ξ/4)`, `ζ = min(ξ', ξ/4)`, `D = max(d, d')`; caso base `D = ξ = 1`.
- `Parameters` (1519–1521): `Ready … 7`, `spaceRate D = 2D·log 2` (1498), `Budget` con `ξ/8` y `⌊αL⌋`,
  `SamplingScale A (1/(2A)) (ξ/8)`; `ScaleCB.choose … m 7` (1541); `cutoff ≥ 3` (1515); `1/L⁷` (1597).
- `stampFintype` (1393): `Stamp ≃ (Fin 216 → Bool)`, o sea `2^{216}` sellos.
- Instancias numéricas de `M` y `B`: `1100` (1466, 1643) y `83` (1643, 1646: `N ≤ ⌈(log L)^{83}⌉`).

## 4. Cada `∀ᶠ`

| Línea | Lema | Variable | Condiciones del `filter_upwards` |
|---|---|---|---|
| 713 | `eventually_slack` | `L` real | `L > 0`; `log L ≥ 1000`; `log L ≥ c(1+|log ρ|)/r`, `r = min(σ/2048, ξ/128)`; `L/log L ≥ 1/r`; `L/(log L)⁴ ≥ 1` (717–720). |
| 914 | `tuningB` | `n` | `n > 0` y `eventually_slack` en `L = log n` (922–923). |
| 1147 | `local_splits` | `n` | `n^{1−σ/16} ≥ N`, con `N` el umbral de `SplitLemma` (no explícito); `n > 1` (1154). |
| 1200 | `Extraction` (def.) | `n` | Hipótesis: el umbral lo pone quien la prueba (Part015:1713). |
| 1213 | `Reassembly` (def.) | `n` | Ídem (Part015:1885). |
| 1266 | `power_cost` | `n` | `log n ≥ 2·log K/α` (1267). |
| 1338 | `tuningA` | `n` | `n > 1`; `log log n ≥ 1`; `log log n ≥ 1/c`, `c = min(ξ/8, σ/4096)`; `log log n ≥ 2 log 2`; `log n ≥ 2 log 2/ξ` (1353–1357). |
| 1420 | `eventually_prepare` | `n` | `tuningA`; `tuningB` con `c = expandedBound C`; `log log n > 0` (1432–1434). |
| 1464 | `bank_preparation` | `n` | `Bank.scaled` en `log n` (umbral no leído, Part004) y `eventually_prepare` (1478). |
| 1526 | `Post.parameters` | `L` real | Ocho eventos importados: `envelope`, `CBS.cutoff_large`, dos `Ent.eventually_row_bound`, `Ent.eventually_prior_bound`, `ScaleCB.Ready`, `Budget`, `Tilt.eventually_sampling` (1546–1547). Ningún umbral explícito acá. |
| 1634 | `eventually_matrix` | `n` | `eventually_condition` (Part013) y `Matrix82.scaled_words (1/16)` en `log n` (1654–1655). |
| 1681 | `step_cost` | `n` | `log n/(log log n)^{B+2} ≥ 2 log 6`, por `tendsto_exp_div_rpow_atTop` (sin umbral explícito); `n > 1` (1683–1684). |
| 1798 | `error_window` | `n` | `n > 1`; `log log n ≥ 1 + 2 log 2 + √(2^M(3+log 2000))` (1802–1803). |
| 1865 | `get_blocks` | `n` | `local_splits`; `Extraction`; `error_window`; `power_cost (α₀/2) 3`; `n^{1−σ/16} ≥ 4`; `n > 1` (1882–1884). |
| 1931, 1933 | `get_smalls` | `n` | Base: `n > 1` (1937). Paso: `Blocks` en `α/2`; hipótesis inductiva en `β`; `power_cost ξ 2`; `n > 1` (1954–1955). |

Los `Tendsto` de 1151, 1257, 1261, 1430, 1475, 1652, 1762 son sólo los límites de `log n`, `log log n` y `n^{1−σ/16}`.

## 5. Dependencias

**Hacia atrás** (por `grep` del nombre; no leí los enunciados salvo donde se indica). Importa sólo `Part013` (línea 1).
- Part000: `SplitLemma`, `Conclusion`, `Four`, `RefSplit`, `Crossing`.
- Part003: `Scale.raw_tendsto`, `Matrix82.scaled_words`, `Scale.width`.
- Part004: `Bank.scaled`, `trials`, `expandedBound`, `trialFactor = 2^{648}` (leído, 1469).
- Part005: `Trace.affine_restriction`, `sender_subset`, `CanPrepare`, `Prepared`.
- Part007: `Spectrum.graph_inputs`, `finish_trial`, `from_tests`.
- Part008: `CBS.cutoff_large`. Part009: `ScaleCB.choose` (1900). Part011 o Part013: `envelope` (no resolví cuál).
- Part012: `Tilt.eventually_sampling`, `Tilt.select_for_moments`.
- Part013: `TuningA`, `TuningB`, `Room`, `cost` (leídos), `select_budget`, `choose` (1256), `embed_traced`,
  `conditional_error`, `eventually_condition`, `Ent.eventually_row_bound`, `Ent.eventually_prior_bound`,
  `MarkedQC.suite_estimate`, `Support82.ordinary_chars`.

**Hacia adelante** (`grep -w` en Part015–036):
- `get_blocks`, `get_smalls`: sólo Part015:116–117, dentro de `pool_lemma` (con `m = 3`, `α = σ/1024`).
- `local_splits`, `iter_classes`, `rank_cost`, `total_cost`, `step_cost`, `error_window`, `allowance`, `LocalSplits`:
  sólo Part015:13–90 (`get_ordinary` y sus auxiliares).
- `Extraction`, `Reassembly`: Part015:113, 1713 (`extraction_of_ggmt`), 1885.
- `bank_preparation`: Part017:546. `eventually_matrix`: Part017:549. `Post.parameters`: Part017:550.
  `Parameters.realize`: Part017:558 (como `z.realize`).
- `choose_sparse`, `prepare`, `prepare_caps`, `trace_capped_signs`, `tuningA`, `tuningB`: sin usos fuera de Part014.

O sea: Part014 alimenta a Part015 (lema del pool) y a Part017:546–558 (el ensamblaje), y a nadie más.

## 6. Dónde se pierde cuantitativamente

Lo que sigue es lectura mía de las líneas citadas; las alturas `exp_k` son cuentas a mano, sin gate.

1. **Umbrales de altura `exp₂` en los parámetros** (el argumento de la doble exponencial es polinomial en ellos):
   - `eventually_slack` 717–718: `log log n ≥ 1000` y `log log n ≥ c(1+|log ρ|)/r`. Con `c = expandedBound C =
     4 + 216·C·(2^{648}+1)` (1433; Part004:1475) queda `n ≥ exp₂(≈ 216·2^{648}·C·(1+|log ρ|)·max(2048/σ, 128/ξ))`.
   - `tuningA` 1355: `log log n ≥ max(8/ξ, 4096/σ)`.
   - `error_window` 1803: `log log n ≥ √(2^M·(3+log 2000))`. Con `M = 1100` es `≈ 2^{551,7}`, o sea
     `n ≥ exp₂(2^{551,7})`, que queda por debajo de `exp₄(6)` (porque `e^{e^6} ≈ 2^{582}`).
   - `tau_le_step` 1697 (hipótesis, la descarga Part015): `2^{B+4} ≤ (log log n)²`; con `B = 83`, `log log n ≥ 2^{43,5}`.
   Si `1/ξ` ya es grande aguas arriba, estos umbrales suben dos alturas sobre `1/ξ`.
2. **Composición de `ξ` en `get_smalls`** (1943–1950): `β = min(α/2, ξ/4)` y la llamada inductiva en `β` hace que el
   `ξ` final sea la función `α ↦ ξ(α)` de `Extraction` compuesta consigo misma hasta tres veces. Es la pérdida que el
   frente 03 ya recortó (`review/enjambre/03_tasa_get_smalls.md`, gate 14): no la repito.
3. **Factor `2^u` con `u ≍ log n/(log log n)⁴`** (161: `Δ = 2^u·d`; 761: `2^u ≤ e^W`; `cost u = 2·2^u`, Part013:1105).
   Se paga contra `n^{−ξ/4}` vía `128·W ≤ ξL` (868). No cuesta altura, pero obliga a `u(1+|log ρ|) ≤ W` (709).
4. **Costo de densidad `K = exp((c+2)·log n/(log log n)⁴)`** (783, 1427), con `c ≈ 216·C·2^{648}`. Es subpolinomial en
   `n` pero con constante astronómica; es el `a` que entra en `Parameters` (1550: `expandedBound C + 2`) y de ahí en
   `Ent.eventually_prior_bound` (1547), que el informe 16 marca como cuello (`prior_density`).
5. **Potencias altas de `log log n`:** `1100` y `1099` (796, 1339, 1342), `83` (1646), `(log L)⁴` (704, 1340),
   `Ready … 7` (1519). Fijan la forma de los errores `exp(−(log log n)^{1100})`.
6. **`2^{216}` sellos** (1393) y de ahí `trialFactor = 2^{648}`: constante pura, entra en `c`.
7. **`total_cost`** (1716): `⌈(log log n)^B⌉` pasos de `n^{−step}` cuestan `exp(−log n/log log n)` en tamaño.
8. **`allowance`** (1677): el rango sube de `D log n` a `D(B+5)(1+log₃ n)·log n`.
9. **`log card F ≤ 2·rank·log 2`** (346) y retención `exp(−l·2·rank·log 2)` (347): con `rank = D log n` es `n^{−2lD log 2}`,
   que `capRate` (1501) deja en `≤ n^{−min(ξ/8, σ/4096)}`. Polinomial, sin altura.

No encontré factoriales en el archivo.

## 7. Hasta tres cambios baratos (candidatos, ABIERTO: ninguno está escrito ni compilado)

1. **`eventually_slack`, línea 724.** El umbral `log L ≥ c(1+|log ρ|)/r` se usa sólo para `c(1+|log ρ|) ≤ (log L)⁴·r`,
   y la prueba tira `(log L)⁴ ≥ log L`. Pidiendo `(log L)⁴ ≥ c(1+|log ρ|)/r` el umbral baja de
   `exp₂(x)` a `exp₂(x^{1/4})`, con `x ≈ 2^{656}·C·(…)/min(σ, ξ)`. No cambia la altura; baja el argumento de `2^{656}`
   a `2^{164}`. Lo mismo en `tuning_fraction` 1304 (`1/c ≤ x` cuando basta `1/c ≤ x⁴`).
2. **`Slack.large`, línea 701: `1000 ≤ log L`.** Los usos que leí (`five` 755, `edits` 797–806, `room` 845, `gamma`
   776) piden a lo sumo `e^W ≥ 8`, `L ≥ 200` y `log L ≥ 4`. Con `W ≥ log L` y `8192·W ≤ L`, un `log L ≥ 6` parece
   alcanzar. Baja un umbral fijo de `exp₂(1000)` a `≈ exp₂(6)`. PARCIAL: no verifiqué cada `linarith` con la constante nueva.
3. **`error_window`, línea 1803.** El `√(2^M·…)` viene de `cost_exponent` (1782), que compara `(log log n)^M` con
   `(log log w)^{M+2}` usando sólo `log log n ≤ 2·log log w` (1810). Pero `loglog_window` (1773) da la cota aditiva
   `log log n ≤ log log w + log 2`, así que `x^M ≤ y^M·(1 + log 2/y)^M ≤ e·y^M` en cuanto `y ≥ M·log 2`. El umbral
   bajaría de `log log n ≳ 2^{M/2}` a `log log n ≳ M`: con `M = 1100`, de `exp₂(2^{552})` a `exp₂(≈ 800)`.
   Es el cambio con más efecto numérico de los tres. El mismo defecto está en `tau_le_step` (1697, `2^{B+4}`).

Ninguno de los tres toca los cuellos del informe 16 (`tilt_window`, `prior_density`, `pattern_uniform`): Part014 no
contiene ninguno, sólo les pasa el parámetro `a = expandedBound C + 2` (1550) y `capRate` (1501).

## Qué queda probado
Nada nuevo: es un mapa. Las líneas y fórmulas de §2–§4 están copiadas de la fuente leída.

## Qué no
- Las alturas `exp_k` de §6 y los tres cambios de §7 son lectura de un agente, sin compilar.
- No leí las pruebas de 190–296 ni las definiciones importadas listadas arriba.
- No sé el umbral de `SplitLemma`, `Bank.scaled`, `Extraction`, `Reassembly` ni de los ocho eventos de `Post.parameters`.

## Primer paso que falta
Para §7.3: escribir `cost_exponent'` con hipótesis `x ≤ y + log 2` y comprobar que `error_window` sigue dando las
cuatro conclusiones que usa Part015:72 (entre ellas `log log n ≤ 2·log log w`, que se conserva).

## Siguiente paso concreto
Elaborar §7.3 en Lean contra el proyecto compilado, como lema local, y pasar el umbral nuevo a la tabla del informe 16.

ESTADO: PARCIAL — mapa de lectura: 20 lemas y definiciones principales descritos (más 9 auxiliares nombrados) de 94 teoremas y 28 definiciones; 190–296 sólo por índice.
