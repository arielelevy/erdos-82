# Encargo 32 · Tabla de umbrales: Part034 a Part036 (lector a)

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. **Sin gate.** Tanda 3, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura, nada editado ni recompilado). Todo es lectura del
código: ninguna fila es un teorema. Sin cómputo (sólo `grep`/`sed`), así que no hay script que pegar.

**Conteo** con `grep -c "∀ᶠ"`: Part034 = 15, Part035 = 19, Part036 = 0. Total 34. **Coincide** con lo esperado.
Dos de las líneas (Part034:52 y 320) traen dos filtros cada una (`∀ᶠ D … ∀ᶠ n`); van en una fila con los dos descritos.

## 0. Primero lo malo

- **Filas `> exp₄`: ninguna.**
- **Filas SIN DECIDIR: 3** — Part035:1674 (`direct_for_types`), 1935 (`direct_strong`) y 1965 (`direct`). Las tres
  son derivadas y heredan `pretrial_eventually` (Part030:622), que está fuera de mi rango. De ese lema leí
  `mark_budget_eventually`, `probability_budget`, `control_power` y `explicit_choices` (dan `exp₃`, §3) pero **no**
  `scheduled_eventually` (Part029:648) ni lo que invoca (`ready_eventually`, `tail_large`, `control_sizes`,
  `message_bound`, y las definiciones `tailCycles`, `correction`, `bank`, `budget`, `triangles`). Todo lo demás de
  esas tres filas queda en `exp₃`. Para pasar de `exp₄` haría falta ahí una exponencial de `H` (definida abajo) que
  llegue a un umbral en `L`; no la vi, pero no leí esos cuerpos. 1935 está en el camino; 1965 no tiene usos.
- **Fila no instanciada: 1** — Part034:232 (`nonbinary_obstruction`): sin usos en el proyecto (`grep`), parámetros
  `m`, `D` libres. Fuera del camino.
- **Hallazgo que no estaba en la tabla de 16 y fija el máximo de este rango:** el factorial de
  `Packet.fixedUnit` (Part034:481), `∏_q (2·d_q)!`, entra a `s.H` (largo del paquete) y de ahí a umbrales
  **lineales o polinomiales en `H`** sobre `L` (`selection_window`, `type_priority_cost`). Da `n ≥ exp₃`, no más:
  coincide con lo que 16 tomó de 03/04 («el factorial en `exp₃`») y ahora está leído línea por línea (§2).

## 1. Qué es este rango y con qué parámetros se llama

Part034–036 son la rama `Update.Trials` ⇒ `Pool.SplitLemma` (Part017:512–533), no `Post.parameters`. Los parámetros
de la tabla de 16 (`ξ`, `m`, `δ`, `g`, `T`, `η`, `u`, `b`, `d`) **no aparecen acá**. Los de acá son otros:

| Parámetro | Quién lo elige (línea leída) | Tamaño |
|---|---|---|
| `c` | la constante `C` del grafo malo (`exclude`, Part001:1378) | base |
| `ρ`, `σ` | `Rich.reservoir c` → `scales` (Part001:1288; `σ = 1/(8K)`, `K` de `weights`) | **no leído**: tomo de 16 que `1/σ` es potencia de `c`; `ρ` no está en la tabla de 16 y no lo seguí más allá de `scales` |
| `σ_s`, `A`, `M` de `Trials` | `local_splits`: `split ρ (σ/4) (4(C+1)) M` (Part014:1148) con `C = 2c` (Part001:1380), `M = 1100+2` (Part015:69–70; `Flat03`:355–356) | `A = 4(2c+1)`, `M = 1102` |
| `τ` | constante `σ/2048` (`Flat03`:355) o `(log log n)^{−87}` (`get_ordinary`, Part015:69–70, `B = 83`) | — |
| `d₀` | `single_lists : SingleLists 2` (Part036) | 2 |
| `d₁` | mínimo de `scale_ok_eventually A (ρ/10) 2` (Part035:1753) | `(A/ρ)^{O(1)}` |
| `Q` | `2·radius A d₁ + 1` (Part035:1754), `radius = ⌈2((A+4)log(2d+1)+11)+8⌉` | `O(A·log(A/ρ))` |
| `d_q`, primo `3 ≤ q ≤ Q` | mínimo de `scale_ok ∧ eventual_fixed_bound` (Part035:1733) | **altura 1**: `exp(O(q³·log(qA/σ)))`, §2 |
| `D` (escala binaria) | mínimo de Part035:1846–1847: `≥` umbral de `prefix_packet(512, A)`, `≥ d₀'` de `large_binary`, `≥ 1` | altura 1 (por `≥ max_q d_q`, Part035:1795) |
| `b(L)` | `lengthScale D (f L) α₂ = ⌈D·f(L)^{−2/α₂}⌉` (Part035:1849), `α₂ = alpha(512)` absoluto, `2/α₂ ≈ 7·10⁶` | `τ` cte: altura 1. `τ` variable: `D·(log L)^{174/α₂}` |
| `divisor d` | `fixedUnit = ∏_q (2 d_q)!` (Part034:481, Part035:1775) | **altura 2**: `exp(exp(O(Q³ log(QA/σ))))` |
| `H = s.H L` | `length(divisor, s, b) = (4b+2s)·divisor·b⁵` (Part029:345, Part034:691) | **altura 2** |
| `W = s.W L` | `loss ρ (B − log u) (2b)` (Part029:452) | altura 1 |
| `J` | `blockCount = ⌈4(A+1)·4096·τ⁻¹·H·(W+1)⌉` (Part030:379, Part029:699–702) | polinomio en `H`: altura 2 |
| `ε` | `tolerance (ρ/100) J = ρ/(10⁵ J)` (Part028:1758) | `1/ε` altura 2 |
| `Q_tag` | `tagNumber = H + ⌈8(H+H³)·2H²(H+1)(100/ε)²·ε⁻¹⌉` (Part030:383, Part029:752, 789) | polinomio en `H`: altura 2 |

«Mínimo de» es la lectura con escalas mínimas (los `.exists` de 1733, 1753 y 1846 son elecciones clásicas; la
altura es la del menor testigo). Es la misma convención que 16 dio por buena para esas tres líneas.

Sobre «altura»: acá los argumentos son polinomios en `c` (por ejemplo `Q³ log(QA/σ) = O(c³ log⁴ c)` si `1/ρ`, `1/σ`
son potencias de `c`), no siempre `O(X)`. `exp_k` de un polinomio en `X` queda por debajo de `exp_{k+1}(O(X))`,
así que en el peor caso una fila que rotulo `exp₃` es `< exp₄(O(X))`. Ninguna conclusión de abajo depende de más.

## 2. Las dos cuentas que fijan el máximo

**(a) `d_q` es altura 1** (Part034:102–124 y Part033:482–594). `eventual_fixed_test` filtra `d` por
`prefix_packet (64q³) A` y por `d^{−α/2} ≤ σ`, con `α = alpha(64q³) = −log(1−eps)/log 2`, `eps = 1/(100·M)`,
`M = 100(64q³+1)` (Part005:603–606), o sea `α ≍ 1/(4,4·10⁵ q³)`.
`prefix_packet` → `residue_scale` → `packet_log(a = 10M(A+4), c = 1/(128·2^α), α/2)`, que pide
`d^{α/2} > 2(a log 3 + b)/c` y `log d ≤ (c/2a)·d^{α/2}`. Las tres piden `d ≥ (pol(q, A, 1/σ))^{2/α}`:
`d_q = exp(O(q³·log(qA/σ)))`.

**(b) Umbral en `n` de la prueba no binaria** (Part033:2012–2068, 1651–1681). `nonbinary_test` pide
`log n ≥ max(log q, 256/σ)` y `coset_scales`: `L ≥ 8`, `L ≥ 8 log(2q)/σ`, `L ≥ 4·log(2/cos(π/q))·K`, con
`K = 4·2^{2j}`, `j = ⌈100·64q³·log 8/l⌉`, `l = min(1, σ/(8·D_r·log q))`,
`D_r = rankRate(64q³, packetB A d_q) = O(q³·A·log d_q)`. Entonces `j = O(q⁹·A·log(qA/σ)·log q/σ)` es polinomio en
`c` y `L ≥ exp(pol(c))`: **`n ≥ exp₂(pol(c))`**, por debajo de `exp₃`.

**(c) El factorial.** `H ≥ divisor = ∏_q (2d_q)!`, `log H ≍ Σ_q d_q log d_q = exp(O(Q³ log(QA/σ)))`.
`selection_window` (Part035:291–312) pide, con exponente `1` de `Tiny`:
`H + H·J·log(⌈AL⌉+1) + H·Q_tag ≤ L`, `400·H·ε⁻¹ ≤ L`, `8H² ≤ L`, `L ≥ 40`.
`J`, `1/ε`, `Q_tag` son polinomios en `H` (grado total ≲ 15). Entonces `L ≥ pol(H)`, o sea
`log n ≥ exp₂(O(Q³ log(QA/σ)))` y **`n ≥ exp₃`**. No hay exponencial de `H` en estas líneas: `2^N ≤ e^L` con
`N ≤ H` es `H ≤ L`. `densityCap H ε ^ H` entra sólo por su logaritmo (`densityCap_tiny`, Part030:701), polinomio en `H`.
Con `τ` variable, `b(L)` y `1/τ` son potencias fijas de `log L` y se absorben: misma altura.

## 3. Tabla (34 filas)

«Camino» = si llega a `target` (Part036: `from_direct direct_trials`, por `trials_of_single` → `direct_strong`).
Alturas en `n`. P = primitivo, D = derivado, H = hipótesis de un lema (no tiene umbral propio).

### Part034

| # | Línea · lema | Variable | Condición | Depende de | Tipo | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 1 | 15 · `tau_extension` | `L = log n` | `0 < f L ≤ σ` | `τ` cte: ninguno (`of_forall`). Variable: `L > 1`, `(log L)^b ≥ 1/σ` | P | `≤ exp₂`: `n ≥ exp₂((4/σ)^{1/87})` | sí (1841, 1685, 1954) |
| 2 | 36 · `sample_growth`, hip. `ht` | `L` | `0 < f L ≤ σ` | la da la fila 1 | H | no es umbral propio | sí |
| 3 | 37 · `sample_growth` | `n` | `0 < f(log n) ≤ σ ∧ 256/f(log n) ≤ log n` | fila 1 y `Tiny(256·f⁻¹)` a exponente 1 | D | `≤ exp₂`: `L ≥ 256·2048/σ`, o `256(log L)^{87} ≤ L` | sí (67, 341, 1854, 1956) |
| 4 | 52 · `eventual_binary_test` | fuera: `D ∈ ℝ` (escala); dentro: `n` | fuera: `∃K`, `packet_parameters`; dentro: `0<θ` y la prueba binaria | fuera: `D ≥` umbral de `prefix_packet(512,A)`, `D ≥ 1` (Part033:596–603). Dentro: fila 3, `n > 1`, `log n ≥ 1` | D | fuera: **no es umbral en `n`** (`A^{O(1/α₂)}`, potencia fija de `c`). Dentro: `≤ exp₂`, no depende de `D` | sí (335) |
| 5 | 102 · `eventual_fixed_test` | `d ∈ ℕ` (escala) | `0<θ ∧ ∀ᶠ n …` | `prefix_packet(C,A)` y `d^{−α/2} ≤ σ` | D | **no es umbral en `n`**; `d_q` altura 1, §2(a) | sí (314) |
| 6 | 105 · ídem, filtro interno | `n` | prueba no binaria con `B = packetB A d` | `nonbinary_test` (Part033:2044): `q`, `σ`, `rankRate`, `d` | D | **`≤ exp₃`**: `exp₂(pol(c))`, §2(b) | sí |
| 7 | 175 · `rankRate_tiny`, hip. | `L` | `0 < τ L ≤ 1` | fila 30 | H | no es umbral propio | sí (191) |
| 8 | 188 · `cut_tiny`, hip. | `L` | ídem | fila 30 | H | no es umbral propio | sí (1853) |
| 9 | 201 · `lengthScale_tiny`, hip. | `L` | ídem | fila 30 | H | no es umbral propio | sí (1853) |
| 10 | 232 · `nonbinary_obstruction` | `n` | `RectangleFree … d ≤ D log n` | `eventual_nonbinary_free` con `C = 64m³`; `m`, `D` libres | D | **no instanciado** (misma forma que §2(b)) | **no** (sin usos) |
| 11 | 294 · `eventual_fixed_bound` | `d` | como fila 5, con `C = 64m³` | fila 5 | D | **no es umbral en `n`**; altura 1 | sí (1733) |
| 12 | 297 · ídem, interno | `n` | `ResidueBound` para todo `τ ≤ σ` | fila 6, `n > 1` | D | **`≤ exp₃`**: `exp₂(pol(c))` | sí |
| 13 | 320 · `eventual_binary_bound` | fuera `D`; dentro `n` | como fila 4, con `C = 512` | fila 4; dentro además fila 3 y `n > 1` | D | fuera: no es umbral en `n`. Dentro: `≤ exp₂` | sí (1846) |
| 14 | 706 · `scale_ok_eventually` | `d` | `ScaleOK A β d₀ d` | `packet_scale` (tres `packet_log` con `α = ½, 1, ½`), `d ≥ d₀` | D | **no es umbral en `n`**; `d ≥ (A/β)^{O(1)}` | sí (1733, 1753, 1797) |
| 15 | 774 · `type_priority_cost` | `n` | `∀ a ≤ H(L)`: `(a+2)log 2 ≤ 3L/8`, `2a log 2 ≤ σL/24`, `a·log(1/ρ) ≤ 5σL/6` | `uniform_priority_cost` (Part032:1705): `L ≥ O(H·log(1/ρ)/σ)` | D | **`exp₃`**: lineal en `H` (altura 2), §2(c) | sí (1953) |

### Part035

| # | Línea · lema | Variable | Condición | Depende de | Tipo | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|
| 16 | 233 · `selection_record` | `L` | `(N+1)^k (k+1)^{Nj} q^N ≤ exp((A log(N+1)+1)L)` para `N ≤ H`, `k ≤ ⌈AL⌉`, `j ≤ J`, `q ≤ Q_tag` | `H + H·J·log(⌈AL⌉+1) + H·Q_tag ≤ L`, `L ≥ 0` | P | **`exp₃`** | sí (por 18) |
| 17 | 262 · `selection_poly` | `L` | `∀ N ≤ L`: `2(log 2 + (A log(N+1)+10)L) ≤ e^{L/32}` | `L ≥ 32x`, `e^y/y² ≥ 2048(A+11)` para `y ≥ x`; `L ≥ 1` | P | `≤ exp₂`: `L = O(log A)` | sí (por 18) |
| 18 | 293 · `selection_window` | `L` | `SelectionWindow A L ε H J Q_tag` | filas 16, 17; `L ≥ 40`; `H ≤ L`; `400·H·ε⁻¹ ≤ L`; `8H² ≤ L` | D | **`exp₃`**, §2(c) | sí (1699) |
| 19 | 1672 · `direct_for_types`, hip. `hm` | `L` | `100 ≤ (ρ/100)·H L` | fila 31 | H | no es umbral propio | sí |
| 20 | 1673 · ídem, hip. `hel` | `n` | `s.Eligible …` | fila 32 | H | no es umbral propio | sí |
| 21 | 1674 · `direct_for_types` | `n` | `Eligible ∧ ∃ J Q R T E f, SelectionWindow ∧ Pretrial` | fila 32, fila 18, y `pretrial_eventually` (Part030:622, fuera de rango) | D | **SIN DECIDIR** (piso `exp₃`): falta `scheduled_eventually`, §0 | sí (1952) |
| 22 | 1694 · `hD` local | `L` | `0 ≤ D L` | `Eventually.of_forall` | P | sin umbral (vale siempre) | sí |
| 23 | 1720 · `FixedTest` (definición) | `n` | `∀ τ K, 0<τ≤σ → TestAt … d q Q t` | se instancia en 1733 con la fila 12, y en `untagged_test` (trivial) | D | **`≤ exp₃`**: `exp₂(pol(c))` | sí |
| 24 | 1746 · `FixedOK.test` (campo) | `n` | lo mismo para todo `i : FixedKind Q` | `eventually_all` sobre los primos `≤ Q`: máximo de las filas 23 | D | **`≤ exp₃`**: `exp₂(pol(c))` | sí (1898) |
| 25 | 1788 · `large_binary` | `b ∈ ℕ` (largo binario) | `Parameters ∧ ScaleOK ∧ 100 ≤ (ρ/100)·length` | fila 14, `reserve_large Q β θ` (Part029:429: polinomial en `Q`, `1/ρ`), fila 26 | D | **no es umbral en `n`**; altura 1 | sí (1882) |
| 26 | 1795 · `hdom` local | `b` | `∀ i, d i ≤ b` | `b ≥ max_q d_q` | P | **no es umbral en `n`**; altura 1 | sí |
| 27 | 1830 · `BinaryOK.test` (campo) | `n` | `0<t(L) ∧ 0<τ n≤σ ∧ TestAt … (b L) 2 Q (t L)` | fila 13 (interno) y fila 3 | D | `≤ exp₂` | sí (1898) |
| 28 | 1838 · `choose_binary`, hip. `hp` | `b` | `P b` | fila 25 | H | no es umbral propio | sí |
| 29 | 1840 · `choose_binary` | `L` | `P (b L)` | fila 30 (el `D` elegido ya supera el umbral de `P`) | D | `≤ exp₂` | sí |
| 30 | 1844 · `hft` local | `L` | `0 < f L ≤ 1` | fila 1 | D | `≤ exp₂` | sí |
| 31 | 1878 · `choose_types` | `L` | `100 ≤ (ρ/100)·s.H L` | fila 29 | D | `≤ exp₂` | sí |
| 32 | 1879 · `choose_types` | `n` | `s.Eligible A ρ σ M τ d₀ n` | fila 29; `uniform_priority_cost` con `2b(L)`: `L ≥ O(b·log(1/ρ)/σ)`; `−log u(L) ≤ L` (`cut_tiny` a exponente 1); filas 24 y 27 | D | **`≤ exp₃`**: `exp₂(pol(c))` (por `b` de altura 1 y por la fila 24) | sí (1951) |
| 33 | 1935 · `direct_strong` | `n` | `τ n ≤ σ ∧` costos `∧ Eligible ∧ …Pretrial` | filas 21, 15 y 3 | D | **SIN DECIDIR** (piso `exp₃`, por la fila 21) | sí (2021, `trials_of_single`) |
| 34 | 1965 · `direct` | `n` | fila 33 sin los dos primeros conjuntos | fila 33 (`mono`) | D | **SIN DECIDIR** (igual que 33) | **no** (sin usos) |

Part036: 0 filas. `single_lists`, `direct_trials` y `target` no abren filtros; `target` usa el de la fila 33.

De `pretrial_eventually` lo que sí leí, para acotar las filas 21 y 33: `ReplayBudget` (Part030:167–170) pide
`k ≤ exp(τL/4096)` y `log(2·densityCap^H) ≤ τL/4096`, polinomial en `H` → `exp₃`; `probability_budget`
(Part030:581–617) absorbe `log D` contra `k^{1/3}` → `L ≥ pol(H)`, `exp₃`; `control_power` (Part028:1653) pide
`max(128, 2/ρ, 1/σ) ≤ ⌈AL⌉^{1/128}` → `≤ exp₂`; el `message_bound` del enunciado de `scheduled_eventually`,
`(1+H·k)^{T·J²} ≤ exp(τL/4096)` con `T = ⌈k^{0,99}/(JH)⌉` (Part028:1670), pediría `L^{0,01} ≳ pol(J)/τ`, también
polinomial en `H`. El resto de `scheduled_eventually` no lo leí.

## 4. Informe

**Qué queda probado.** Nada sube a PROBADO: es una tabla de lectura. Como lectura (PARCIAL):
- 34 filas, conteo coincidente. Ninguna supera `exp₄`.
- En `exp₄`: **0**. En `exp₃` exacto: 3 (15, 16, 18), por el factorial de `fixedUnit`.
  `≤ exp₃` como `exp₂(pol(c))`: 5 (6, 12, 23, 24, 32). `≤ exp₂`: 9 (1, 3, 4, 13, 17, 27, 29, 30, 31).
  No son umbrales en `n` (escalas `d`, `D`, `b`): 5 (5, 11, 14, 25, 26), más los filtros externos de 4 y 13.
  Hipótesis sin umbral propio: 7 (2, 7, 8, 9, 19, 20, 28). Sin umbral: 1 (22). No instanciada: 1 (10).
  SIN DECIDIR: 3 (21, 33, 34).
- Este rango no usa ninguno de los parámetros de `Post.parameters`: los recortes 02 y 03 no lo tocan, y su
  altura no depende de `ξ`.

**Qué no.**
- No decidí `scheduled_eventually` (Part029:648) ni sus definiciones: es lo único que separa a las filas 21 y 33
  de `exp₃`.
- No leí `scales`/`weights` (Part001): tomo que `1/σ` es potencia de `c` (de 16) y **supongo** lo mismo de `1/ρ`.
  Si `1/ρ` fuera de altura 1, `Q` pasaría a `O(A·X)`, los argumentos serían polinomios en `X` y las filas `exp₃`
  seguirían por debajo de `exp₄(O(X))`; no cambia el veredicto, sí el rótulo fino.
- No leí los cuerpos de `Tiny.mul`, `Tiny.add`, `Tiny.pow`, `Tiny.rpow` (Part028:1507 y ss.): doy por bueno que
  reparten el exponente en fracciones fijas, de modo que `f ≤ L^a` con `f` constante pide `L ≥ f^{O(1)}`.
- No leí `scaled_test`, `nonbinary_free` ni `coset_sizes`: reciben las condiciones ya filtradas y no abren filtros.

**Primer paso que falta.** Leer `scheduled_eventually` y decidir si `tailCycles`, `correction`, `bank`, `budget` o
`triangles` meten una exponencial de `H` (o de `J`, `Q_tag`) en un umbral sobre `L`. Si alguna lo hace, las filas 21
y 33 suben a `exp₄`; harían falta dos exponenciales anidadas para superarlo.

**Siguiente paso concreto.** Cotejar con el lector de Part028–030 la fila de `scheduled_eventually` y la de
`pretrial_eventually`; con eso las filas 21, 33 y 34 se cierran sin releer nada de este rango. Y agregar a la tabla
de 16 la fila «`fixedUnit`: `∏_q (2d_q)!`, altura 2 → `selection_window` y `type_priority_cost` en `exp₃`».

ESTADO: PARCIAL — 34 filas (conteo coincide): ninguna supera `exp₄`, 0 quedan en `exp₄`, el máximo leído es `exp₃` (factorial de `fixedUnit`), y 3 quedan SIN DECIDIR (Part035:1674, 1935, 1965) por depender de `scheduled_eventually` (Part029:648), fuera del rango y sin leer.
