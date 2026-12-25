# 137 · Mapa de `Part007.lean`

24/12/2026. Un agente (Opus 5.6), sin subagentes. **Sin gate.** Fuente: `~/howe82/Conjectures/Erdos/P82/Part007.lean`
(2117 líneas), leído entero, enunciados y pruebas. De los demás archivos leí sólo los tramos que cito. La sesión anterior
no había dejado archivo. Las líneas sin prefijo son de Part007.

**Lo más útil.** Hay una pérdida gratuita en la parte de entropía. `collision_info` (l. 2086) lleva a usar
`pairInfo + 2·delta ≤ 3(v−u)`, y con los mismos ingredientes sale `2(v−u)`. Eso baja el `13C` de `cap_contraction` a `9C`
y el `1/(100C)` de `cap_decay` a `1/(20C)`. **Compila**, también dentro del recorte de 40 hasta `target_flat_fast` (§7.1).
Mejora exponentes; no baja ninguna altura `exp_k`.

**Agregado del 25/12 (segunda sesión).** El otro consumidor de estas cuentas, `atom_halving` (Part033:100), tiene constantes
mucho más flojas: `2/α` baja de `≈ 7,1·10⁶` a `≈ 1,07·10⁴` sin cambiar la idea. Compila hasta `atom_power` (§7.3).

## 1. Qué hace el archivo

1. **Elección de los emisores** (l. 3–613). Un solo argumento de promedio fija palabra `w`, suma `s` y ley condicionada `μ`,
   con sesgos `≤ 1/4`, error de grado y riesgo de edición controlados (`select_data`).
2. **Serie inclinada** (l. 614–1090). Peso gaussiano discreto en los tamaños `n_i` de las celdas, cota de la masa fuera de
   la ventana y extracción de una configuración buena (`extract`). Después, la cuenta de ordinarios.
3. **Controles marcados** (l. 1091–1420). Interfaz `Checks`/`Safe`/`Trials`: fallas locales con certificado corto y fallas
   globales de masa ínfima. Define `Tilt.Selected`, la salida del muestreo.
4. **Empalme final** (l. 1421–1715). `finish_trial` convierte `Tilt.Selected` y los datos de emisores en
   `HasSample G (A/2·L)`. Lo acompaña el transporte de normas espectrales a leyes por fibra.
5. **Entropía** (l. 1716–2117). Balog–Szemerédi–Gowers entrópico para fibras de `p∗p` y la cuenta de «mitades» que
   alimenta `cap_contraction` (Part008) y `atom_halving` (Part033).

## 2. Definiciones y lemas principales (veinte)

| Línea | Nombre | Enunciado en una frase |
|---|---|---|
| 21 | `Condition.joint_choice` | Si la suma de costos medios es `< 1`, hay un par (palabra, suma) con todos los costos controlados a la vez y masa `≥ (r/card S)·masa(palabra)`. |
| 148 | `Condition.fix_data` | Lo mismo para `I` copias iid. Pide `b^{card I}·P(palabra mala) + 16b₁ + 16b₂ + r + E D/d + E E/e < 1`. |
| 335 | `Precount` | `μ` es la ley producto por celdas de palabra, condicionada a suma `s`, y esa suma tiene masa `≥ r`. |
| 383 | `Moment.initial_degree_error` | El error cuadrático de grados internos de una muestra iid es `≤ t² + t³·(varianza de grado)`, con `t = card I`. |
| 486 | `Condition.Selected` | Paquete de emisores: `Precount`, sesgos `≤ 1/4`, fallas y ediciones `≤ α`, error de grado `≤ H`. |
| 520 | `Condition.select_data` | Con el presupuesto de l. 530–534 menor que 1, existen `w, s, μ` con `Selected` y masa `r/card F`. |
| 576 | `Condition.usable_size` | Si `η + α/θ ≤ 1/8`, al menos `card (Q u)/4` vértices de `Q u` son utilizables. |
| 594 | `Condition.OrdinaryData` | Paquete de ordinarios: celdas disjuntas, de tamaño `≥ size`, con normas `E` entre sí y `B` contra cada palabra. |
| 823 | `Tilt.total_le` | Si `M ≥ 100`, `α ≥ 10` y `M·card I = K`, la suma total de `coeff` es `≤ e^K`. |
| 860 | `Tilt.tail_weight` | Con `α = 10⁶/δ²` y `α ≥ 20`, la masa fuera de `distance ≤ δK/100` es `≤ e^{−3K}`. |
| 974 | `Tilt.extract` | Si `Z ≥ 1/6`, lo malo pesa `≤ 3/8·Z` y lo global `≤ e^{−4K}`, hay `n` en la ventana con masa buena `≥ e^{−2K}`. |
| 1055 | `Tilt.ordinary_counts` | Si `distance ≤ (log AL)^{−80}·AL` y `A ≤ (log L)^{72}`, el total difiere de `AL` en `≤ tol` y los dos lados quedan balanceados. |
| 1122 | `Checks.Safe` | Masa local `≤ p`, masa global `≤ q` para toda ley dominada por `e^d`, certificado de `≤ z` coordenadas y corrección. |
| 1139, 1165 | `Safe.all`, `Safe.join` | `Safe` se conserva por familias finitas (`p`, `q` por el cardinal) y por pares (`p`, `q` se suman). |
| 1274 | `Tilt.Marked` | Un test local de masa `≤ a` pesa `≤ C·a·Z` en la suma inclinada. Se define acá y se prueba en Part011:1900. |
| 1368, 1395 | `Trials`, `Tilt.Selected` | Entrada y salida del muestreo: familia `Safe` con `d = 2/(δ/10⁴)`; muestra inyectiva, con grados `card/2 ± tol` y controles pasados. |
| 1457 | `Post.finish_trial` | Con `numeric A L`, `Prepared`, los dos paquetes y `Tilt.Selected`, sale `HasSample G (A/2·L)`. |
| 1775 | `Ent.bsg` | Para fibras reflejadas, el promedio de `H(dif) − H` es `≤ pairInfo + 2·delta`. |
| 1952 | `Ent.mean_subgroup` | Con `GGMT m C`, hay subgrupos `V_s` con entropía residual media `≤ 2C(pairInfo + 2delta)` y tamaño controlado. |
| 2086 | `Ent.collision_info` | Con `u = −log sup p` y `v = −log energy(p∗p)`: `pairInfo`, `delta` y la divergencia media son `≤ v − u`, y la entropía media es `≤ v`. |

Los otros son puentes o álgebra. Hay 121 teoremas, 42 `def`/`abbrev` y 5 `structure`: 168 declaraciones.

## 3. Constantes y parámetros

| Línea | Constante | Papel |
|---|---|---|
| 27–28, 157 | `16` | Del cuadrado: `16x² ≤ 1 ⇒ |x| ≤ 1/4`. Es el sesgo `1/4` de `Selected` (l. 491). |
| 240–241, 580–581 | `1/8` y `1/4` | Ediciones `≤ 1/8` dejan un cuarto de `Q u`. |
| 666 | `w(n) = exp(−α(n−M)²/M)` | Peso; el coeficiente multiplica por `2^n`. `M` y `α` son libres acá. |
| 752 | `δK/100` | Radio de la ventana. Los consumidores piden sólo `δK` (l. 1370): sobra un factor 100. |
| 784 | `M ≤ δK/4` | Una celda sola no pasa de `δK/2`. |
| 789, 802 | `α ≥ 10`, `9/10`, `1/10`, `M ≥ 100` | Convergencia y suma `≤ e^M` por celda. |
| 834, 860 | `α = 10⁶/δ²` | Penalidad `≥ 4KM`. Con esa penalidad alcanza `8·10⁴/δ²` (`α/2·(δK/100)² ≥ 4K²`), si además `α ≥ 20`. |
| 959–981 | `−4K`, `−3K`, `−2K`, `1/6`, `3/8`, `K ≥ 100` | Contabilidad de `extract`. |
| 1039–1055 | `80`, `72` | `tol = AL/(log AL)^{80}`; `72 = 80 − 8`, por `width ≥ L/(log L)^8`. |
| 1061, 1401 | `2·mult·width` | Desbalance admitido; en l. 1067 sobra el factor `2·mult`. |
| 1369–1371 | `d = 2/(δ/10⁴)`, `e^{−eK}`, `e^{−4K}`, `⌊K/J⌋` | Parámetros de `Trials`; `J` y `e` son libres acá. |
| 1425 | `1/L⁷` | Precisión de los estimadores. |
| 1464–1465 | `(log L)^{1098}`, `(1/5000·width)²/128` | Topes de `α`, `β`, `H` que `finish_trial` exige. |
| 1957–1959 | `2C` | Constante de `GGMT` (Part005:462). `C = 64m³` (Part026:1886), o sea `512` con `m = 2`. |

**Los parámetros que importan se eligen en Part012, no acá.** Part012:9–17 y 172–178 toman `δ = (log K)^{−80}`,
`J = (log K)^{325}`, `R = (log K)^{820}` y `card (Bool × Fin N)` entre `(log K)^{82}` y `3(log K)^{82}`.

## 4. Cada `∀ᶠ`

Hay **uno**, en la l. 1075, `eventually_ordinary_counts`: `∀ᶠ L` real, para todo `N`, `n`, `M`, vale la conclusión de
`ordinary_counts`. Lo filtran (l. 1081–1083) `L > 0`, `log L > 0` y `Scale.log_power_large 72 _ A`, es decir
`A ≤ (log L)^{72}`. El testigo que da la prueba es `log L ≥ max(A,1)`; alcanza `log L ≥ max(1, A^{1/72})` con `L > 1`.
**No lo usa nadie**: Part012:161 llama a `ordinary_counts` y repite el filtro (l. 197). Coincide con 21.

Las otras apariciones de `eventually` (l. 625, 635, 711, 712) son convergencia de series. No dejan umbral en un enunciado.

## 5. Dependencias

**De dónde toma.** Importa sólo Part006, que arrastra las anteriores. Usa directamente:
- Part000: `Selection.Law`, `NormLE`, `MeanLE`, `Trace.Sparse`, `Trace.Signs`, `mean_sq_sum_le`, `Moment.Signs`, `Parity.ok`, `Z`.
- Part001: `priorLaw`, `demand_window`, `risk_iid_le`, `req`, `HasSample`.
- Part003: `tol`, `width`, `mult`, `senders`, `log_power_large`, `numeric`, `at_scale`, `Accurate`.
- Part004: `Flat`, `Trace.uniform_prob`, `Bank.AtScale`.
- Part005: `H`, `cross`, `KL`, `mix`, `conv`, `energy`, `diffLaw`, `gibbs`, `H_joint`, `GGMT`, `Prepared`, `mass_union`.
- Part006: `Tilt.Law`, `Feasible`, `em`, `coeff`, `op`, `op_uniform`, `eligible_large`, `below_one`, `mean_inverse_le`,
  `given_pair`, `words_event`, `tests_to_inversion`.

**Quién lo usa** (`grep` por nombre en Part008 a Part036).

| Lema | Consumidor |
|---|---|
| `Tilt.extract` | Part010:1962 (`Tilt.sample`), con `total_le` y `tail_weight` en 1945–1946. Los `extract` de Part014:1880 y Part015:116 son otra cosa. |
| `Post.finish_trial` | Part014:1592 (`Parameters.realize`), único. |
| `Ent.collision_info` + `halves_mean_subgroup` | Part008:25 y 31 (`cap_contraction`). `halves_mean_subgroup` también en Part033:118 (`atom_halving`). |
| `select_data`, `usable_size` | Part013:543 y 469. |
| `ordinary_counts`, `good_of_pass` | Part012:161 y 155 (`selected_of_sample`). |
| `Safe.all`, `Safe.join`, `Safe.globalOnly` | Part012:1540, 1542 y 806. |
| `fiber_prior`, `graph_inputs` | Part013:61, 193 y Part014:1611; Part014:1584. |

Sin apariciones fuera de su definición, según `grep`: `eventually_ordinary_counts` (1074), `op.reweight_both` (1614),
`graph_extension` (1680) y `Trials.mk` (1373).

## 6. Dónde se pierde cuantitativamente

1. **Entropía, l. 2086–2117 (la que más pesa).** Las cotas separadas `pairInfo ≤ v−u` y `delta ≤ v−u` dan
   `pairInfo + 2delta ≤ 3(v−u)`. Eso queda como `13C` en Part008:19, como `e^{−lj/(100C)}` en `cap_decay` y como
   `2^{j+1}` en `cb_moment` (Part008:429), con `j ≥ (100C/l)·log(4D/ε)`. Es una pérdida de constante que termina en el
   **exponente**.
2. **`GGMT`, l. 1952.** El factor `2C` con `C = 512` viene de Part026. `bsg` (l. 1775) no agrega constante.
3. **Inclinación, l. 666 y 834.** `α = 10⁶/δ²` entra después como `exp(2αh)` en `markCost` (Part010:1667), y con
   `δ = (log K)^{−80}` es `exp(2·10⁶·h·(log K)^{160})`. Lo absorbe `h ≤ K/J`. En `Trials` (l. 1370), `e^d` es
   `exp(2·10⁴·(log K)^{80})`.
4. **Tolerancia, l. 1039–1070.** `(log AL)^{−80}` es la escala que sube hasta `tilt_window`. **Acá nada la obliga a ser
   polilogarítmica.** Lo que este archivo pide a `δ` es `0 < δ ≤ 1` y `M ≤ δK/4`, y a `tol`, que sea `≤ width`.
5. **`extract`, l. 974.** `e^K` contra `e^{−4K}`: es una constante en el exponente lineal de `K`.
6. **Condicionar a la suma, l. 520.** Se paga `1/card F`, que puede ser `e^{−Θ(L)}`. No es pérdida neta: `fiber_signs`
   (Part013:176) lo cancela con el cardinal del dual.
7. **`select_data`, l. 531.** `(1+δ)^{card I}` con `δ = exp(−ξL/8)` y `card I ≈ L/(log L)^{24}`: despreciable.
8. No hay factoriales. Los binomiales de `Series.B` (l. 669) se acotan por `2^{s+u}` sólo para la convergencia.

## 7. Hasta tres cambios baratos

### 7.1 `2(v−u)` en lugar de `3(v−u)` (l. 2086). PROBADO en Lean, sin gate

**Enunciado.** Para todo grupo abeliano finito `F`, toda probabilidad `p` y todo `t` con `p ≤ t` puntualmente, con `q` la ley
de colisión de `p∗p`, `k` las mitades, `v = −log energy(p∗p)` y `u = −log t`: `pairInfo q k + 2·delta q k ≤ 2(v−u)`.

**Cuenta.** Sean `c = cross q (p∗p)`, `c' = cross (mix q k) p` y `κ = c' − H(mix q k) ≥ 0`. Entonces
`pairInfo = (v−c) − 2κ` y `delta = c − c' − κ`. La suma es `v + c − 2c' − 4κ ≤ 2(v−u)`, porque `c ≤ v` y `c' ≥ u`. El
original acota cada término por separado, y los dos máximos no se alcanzan a la vez.

**Consecuencias compiladas**, para `C ≥ 1`, `GGMT m C` y `0 < l ≤ 1`:
- `cap_contraction_nine`: `l(log card F − v) ≤ 9C(v−u)`, antes `13C`.
- `cap_decay_twenty`: decaimiento `e^{−lj/(20C)}`, antes `e^{−lj/(100C)}`. De ese factor 5, la mayor parte es holgura del
  paso numérico de Part008:54–70, que no estaba ajustado al `13`.

**Efecto** (aritmética a partir de esas cotas).

| Dónde | Antes | Ahora |
|---|---|---|
| Original: `2^{j*} ≈ (4D/ε)^{E}`, `j*` el menor testigo de `choose_depth` | `E ≈ 69,3·C/l` | `E ≈ 13,9·C/l` |
| Con 40: exponente de `fastDepth_pow` | `(13H+1)·log 4` (≈ 9229 con `H = 512`) | `(9H+1)·log 4` (≈ 6389) |
| Con 40: exponente de `xi_inv_le` | `(13H+1)·log 16` | `(9H+1)·log 16` |

La segunda y la tercera fila **compilan**: tomé `_gate40/Prior40.lean` y `_gate40/Todo40.lean`, cambié `13` por `9` y
`cap_contraction` por la versión nueva. Los dos dan rc 0, sin errores, y `target_fast` y `target_flat_fast` usan sólo
`propext`, `Classical.choice` y `Quot.sound`. La primera fila es cuenta: no rehice `choose_depth` ni `cb_moment` con `20C`.

Esto responde en parte la pregunta que 62 dejó abierta: la constante `1/(100C)` no es esencial. **La altura en `n` no
cambia**, ni en el original ni con 40.

### 7.2 Bajar el exponente de `J`, de `4B+5` a `2B+3`. PROBADO en papel el paso local; el resto, PARCIAL

`J` es libre en Part007 (l. 1368). La condición que lo fija es `W² ≤ J`, en `Room.tests` (Part011:2151), con
`W = (log K)^{2B+2}`. La prueba la usa sólo para obtener `100hW ≤ eK`, y para eso alcanza `J ≥ max(1, 100W/e)`:
- el costo de cada `h` es `≤ exp(10W + 7hW − eK)`, y `eK ≥ 100W` por `large_decay`;
- entonces `12W + 7hW ≤ 0,19·eK`, que da la misma cota `e^{−2W}`.

Con `J = (log K)^{2B+3}` y `log K ≥ 100/e`, el `325` de `cutoff` (Part008:881) podría pasar a `163`. **Ganancia modesta:**
`cutoff_large` pediría una potencia menor de `log`, o sea un umbral menor de la misma altura. No compilé esto ni revisé los
demás usos de `cutoff`.

### 7.3 `eps C` y `M C` en `atom_halving` (Part033:100, consumidor de l. 1976). PROBADO en Lean hasta `atom_power`, sin gate

`atom_halving` no usa `collision_info`, así que 7.1 no lo mejora: ahí `pairInfo` y `delta` entran por la identidad
`halves_chain` (l. 1918). La holgura está en las constantes de Part005:603–606, `M C = 100(C+1)` y `eps C = 1/(100·M C)`.
Las dos cuentas que las usan (`contract_big`, `contract_small`, Part033:29–60) valen con cualquier `M ≥ max(2, 4,4C + 0,2)` y
con `eps = 1/(3M)`. Alcanza `M = 5(C+1)`, o sea `eps = 1/(15(C+1))` en lugar de `1/(10⁴(C+1))`.

**Efecto**, con `C = 512`, `m = 2` y `α = −log(1−eps)/log 2`:

| Cantidad | Antes | Ahora |
|---|---|---|
| `eps C` | `1/(5,13·10⁶)` | `1/7695` |
| `2/α`, exponente de `lengthScale = ⌈D·τ^{−2/α}⌉` (Part033:390) | `≈ 7,11·10⁶` | `≈ 1,07·10⁴` |
| `10·M C`, factor de `rankRate` (Part033:284) | `1000(C+1)` | `50(C+1)` |

Con `τ = (log L)^{−87}`, la escala `b(L)` que registra 32, `D·(log L)^{174/α}`, pasa de exponente `≈ 6,2·10⁸` a `≈ 9,3·10⁵`.
Es la «constante enorme pero absoluta» de 01. **No cambia ninguna altura.** Recompilé Part033:1–275 con las constantes nuevas
(`atom_halving`, `atom_iter`, `atom`, `atom_power`). No propagué el cambio a Part033:284 en adelante ni a Part034–035, que usan
`M C`, `eps C`, `M_ge`, `eps_small` y `alpha_pos`; por `grep`, no vi ahí otro uso del valor `100`.

## 8. Consulta de 39, 60 y 63: `δ` más chico que polilogarítmico (l. 1039–1090). ABIERTO, y no es barato

39, 60 y 63 preguntan si `tol` puede achicarse. Desde Part007 no hay traba: `total_distance`, `signed_distance`,
`tail_weight` y `extract` valen con `δ` libre, y sólo `tol_exact`, `tolerance_width` y `ordinary_counts` fijan el 80. La
traba está afuera:
- `M ≤ δK/4` obliga a `card (Bool × Fin N) ≥ 4/δ` celdas (Part010:1671; ya lo dice 01);
- el pool entrega `N ≤ ⌈(log L)^{83}⌉` (Part012:191, Part013:584).

Con eso, `δ = exp(−(log K)^c)`, la propuesta de 60, necesita `exp((log K)^c)` celdas, más de las que da el pool. A la
pregunta de 60 por el tamaño de `N`: es polilogarítmico, así que el redondeo no molesta; lo que falta son celdas.

## Qué queda probado
- En Lean, sin gate: `collision_info_two`, `cap_contraction_nine`, `cap_decay_twenty`, y `Prior40`/`Todo40` con `9` en lugar
  de `13`, hasta `target_flat_fast`. Control negativo: con `1(v−u)` en lugar de `2(v−u)`, la misma prueba no compila.
- En Lean, sin gate: §7.3, hasta `atom_power`.
- En papel: el paso local de 7.2 y que `α = 8·10⁴/δ²` alcanza para `penalty`.
- El resto es lectura de enunciados y pruebas, de un agente.

## Qué no
- No probé que `9C` ni `2(v−u)` sean óptimos. El control negativo muestra que falla esa prueba, no que el enunciado sea falso.
- No propagué `20C` a los consumidores originales (Part013:248, Part015:1716, Part033:1653).
- No propagué las constantes de 7.3 más allá de Part033:275, ni probé que `5(C+1)` y `1/(3M)` sean óptimas.
- No recorrí Part028 a Part030, donde también aparece el número 80; no sé si es el mismo.

## Primer paso que falla o falta
Para la tasa, el primer obstáculo de este tramo está afuera: el pool no da más de `(log L)^{83}` celdas, y eso fija
`tol ≥ AL/(log L)^{O(1)}`. En 7.1 no falta ningún paso; falta el gate.

## Siguiente paso concreto
1. Gate de 7.1 y 7.3 por otro agente, con los scripts de abajo.
2. Si pasa, usar `9H` en la versión de 40 que se adopte: es un reemplazo textual y ya compila.
3. Probar 7.3 de punta a punta: cambiar las dos definiciones de Part005 en una copia y recompilar Part005 y Part033–036.
4. Para bajar de altura, mirar la cantidad de celdas de `Pool.Conclusion.ordinary` (Part000:499), no este archivo.

## Scripts

**1. Para 7.1.**

Se corre con `LEAN_PATH` apuntando a los `.olean` de `~/howe82`, sin escribir ahí, y con
`lean +leanprover/lean4:v4.36.0 T.lean`. Tarda unos segundos. Para repetir la variante de 40: insertar
`collision_info_two` y `cap_contraction_nine` después del `import` de `Prior40.lean` y de `Todo40.lean`, cambiar
`cap_contraction ` por `cap_contraction_nine ` y `13*C`, `13*H` por `9*C`, `9*H`. Borré mis archivos temporales.

```lean
import Conjectures.Erdos.P82.Part008
namespace Bounty.Regular82.Ent
noncomputable section
open Finset Real
open scoped Classical
variable {F : Type} [AddCommGroup F] [Fintype F]
variable {m : ℕ} {C l : ℝ} {p : F → ℝ}

theorem collision_info_two (hp : Prob p) {t : ℝ} (ht : ∀ x, p x ≤ t) :
    pairInfo (collision (conv p p)) (halves p) + 2*delta (collision (conv p p)) (halves p) ≤
      2*(-log (energy (conv p p)) - -log t) := by
  have hpp := prob_conv hp hp
  have hq := prob_collision hpp
  have hd := dom_collision hpp
  have h1 := cross_collision_le hpp
  have h3 := H_collision hpp
  have hm := halves_mix_prob hp hq hd
  have hmd : Dom (mix (collision (conv p p)) (halves p)) p := mix_halves_dom hp
  have h4 := cross_lower hm hmd ht
  have h5 := gibbs hm hp hmd
  have h6 := avg_halves_cross hp hq hd
  unfold pairInfo delta
  linarith

theorem cap_contraction_nine (hg : GGMT m C) (hC : 1 ≤ C) (hm : ∀ x : F, m • x = 0)
    (hp : Prob p) (hc : Cap p l) (hl : 0 < l) (hl' : l ≤ 1)
    {t : ℝ} (ht : ∀ x, p x ≤ t) :
    let v := -log (energy (conv p p))
    let u := -log t
    u ≤ v ∧ l*(log (Nat.card F)-v) ≤ 9*C*(v-u) := by
  let v := -log (energy (conv p p))
  let u := -log t
  let q := collision (conv p p)
  let k := halves p
  have hq : Prob q := prob_collision (prob_conv hp hp)
  have hd : Dom q (conv p p) := dom_collision (prob_conv hp hp)
  obtain ⟨huv,_,_,hh,hkl⟩ := collision_info hp ht
  have hsum : pairInfo q k + 2*delta q k ≤ 2*(v-u) := collision_info_two hp ht
  change u ≤ v at huv
  change av q (fun s => H (k s)) ≤ v at hh
  change av q (fun s => KL (k s) p) ≤ v-u at hkl
  obtain ⟨V,hV,hW⟩ := halves_mean_subgroup hg hC hm hp hq hd
  have hc' : l*log (Nat.card F) - l*av q (fun s => log (Nat.card (V s))) ≤
      av q (fun s => residual (k s) (V s)) + av q (fun s => KL (k s) p) := by
    have h := av_mono hq fun s hs => cap_entropy hp (halves_prob hp (hd s hs))
      (halves_dom hp s) hc (V s)
    rw [av_mul, av_sub, av_const hq, av_add, mul_sub] at h
    exact h
  have he : 2*C*(pairInfo q k + 2*delta q k) ≤ 4*C*(v-u) := by
    have h := mul_le_mul_of_nonneg_left hsum (show 0 ≤ 2*C by linarith)
    linarith
  have h1 : av q (fun s => residual (k s) (V s)) ≤ 4*C*(v-u) := hV.trans he
  have h2 : av q (fun s => log (Nat.card (V s))) ≤ v+4*C*(v-u) :=
    hW.trans (add_le_add hh he)
  have h3 := mul_le_mul_of_nonneg_left h2 hl.le
  have h4 := mul_le_mul_of_nonneg_right hl' (mul_nonneg
    (show 0 ≤ 4*C by linarith) (sub_nonneg.mpr huv))
  have h5 := mul_le_mul_of_nonneg_right hC (sub_nonneg.mpr huv)
  refine ⟨huv,?_⟩
  change l*(log (Nat.card F)-v) ≤ 9*C*(v-u)
  linarith only [hc',h1,h3,h4,h5,hkl]

theorem cap_step_twenty (hC : 1 ≤ C) (_hl : 0 < l) (hl' : l ≤ 1)
    {R u v A : ℝ} (huv : u ≤ v) (hs : l*(R-v) ≤ 9*C*(v-u))
    (hA : 0 ≤ A) (hu : R-u ≤ A) :
    R-v ≤ A*exp (-(1/(20*C))*l*2) := by
  have hc : 0 < C := by linarith
  have h : 0 ≤ 1 + (-(1/(20*C))*l*2) := by
    field_simp
    linarith
  have h1 := mul_le_mul_of_nonneg_right hu h
  have h2 := mul_le_mul_of_nonneg_left (add_one_le_exp (-(1/(20*C))*l*2)) hA
  have h3 : R-v ≤ (R-u)*(1 + (-(1/(20*C))*l*2)) := by
    have h4 := mul_le_mul_of_nonneg_right hl' (sub_nonneg.mpr huv)
    have h5 := mul_le_mul_of_nonneg_right hC (sub_nonneg.mpr huv)
    field_simp
    linarith only [h4,h5,hs,huv]
  linarith only [h1,h2,h3]

theorem cap_decay_twenty (hg : GGMT m C) (hC : 1 ≤ C) (hm : ∀ x : F, m • x = 0)
    (hp : Prob p) (hc : Cap p l) (hl : 0 < l) (hl' : l ≤ 1) (j : ℕ) :
    log (Nat.card F) - (-log (energy (dyad p j))) ≤
      2*log (Nat.card F)*exp (-(1/(20*C))*l*j) := by
  have hr := log_nat_card_nn F
  have he (n : ℕ) : log (energy (dyad p n)) ≤ 0 :=
    log_nonpos (energy_pos (prob_dyad hp n)).le (energy_le (prob_dyad hp n))
  induction j using Nat.twoStepInduction with
  | zero =>
    rw [Nat.cast_zero,mul_zero,exp_zero,mul_one]
    linarith [he 0]
  | one =>
    have hc' : 0 < C := by linarith
    have h : 1/2 ≤ exp (-(1/(20*C))*l*1) := by
      apply le_trans _ (add_one_le_exp _)
      field_simp
      linarith
    rw [Nat.cast_one]
    linarith [he 1,mul_le_mul_of_nonneg_left h hr]
  | more n ih _ =>
    obtain ⟨h1,h2⟩ := cap_contraction_nine hg hC hm (prob_dyad hp (n+1)) (cap_dyad hp hc _)
      hl hl' (t := energy (dyad p n)) (conv_le_energy (dyad p n))
    have h := cap_step_twenty hC hl hl' h1 h2
      (show 0 ≤ 2*log (Nat.card F)*exp (-(1/(20*C))*l*n) by positivity) ih
    rw [mul_assoc,← exp_add,← mul_add,← Nat.cast_ofNat (n := 2),← Nat.cast_add] at h
    exact h
#print axioms collision_info_two
#print axioms cap_decay_twenty
end
end Bounty.Regular82.Ent
```

**2. Para 7.3.** Las dos cuentas, sólo con Mathlib; `big3` y `small3` reemplazan a `contract_big` y `contract_small`. Para
repetir `atom_power`: tomar Part033:1–275, insertar esto después del `import`, definir `M5 C = 5*(C+1)` y
`e15 C = 1/(3*M5 C)`, cambiar `M C` por `M5 C` y `eps C` por `e15 C`, y probar las dos `contract_*` con `big3` y `small3`.
Dio rc 0, sin errores, con los tres axiomas habituales.

```lean
import Mathlib.Tactic
theorem big3 {M B H₀ D d I Δ : ℝ} (hm : 2 ≤ M) (hD : 0 ≤ D)
    (hI : 0 ≤ I) (he : 2*d+I=D) (hi : Δ=B-H₀+I) (hb : 1/(3*M)*B ≤ Δ) :
    H₀+M*d ≤ (1-1/(3*M))*(B+M*D) := by
  have hM : 0 < M := by linarith
  have e : 1/(3*M)*(M*D) = D/3 := by field_simp
  have h2 := mul_le_mul_of_nonneg_right hm hI
  have h2' := mul_le_mul_of_nonneg_right hm hD
  have h3 := congrArg (fun x => M*x) he
  nlinarith only [e,h2,h2',h3,hi,hb,hD,hI]
theorem small3 {C M B D d I Δ b' w' A : ℝ} (hC : 1 ≤ C) (hm : 2 ≤ M) (hM' : 4.4*C+0.2 ≤ M)
    (hB : 0 ≤ B) (hD : 0 ≤ D) (hI : 0 ≤ I) (hΔ : 0 ≤ Δ) (he : 2*d+I=D)
    (hi : A ≤ B+I) (hb : Δ ≤ 1/(3*M)*B)
    (hq : b' ≤ 2*C*(I+2*Δ)) (hw : w' ≤ A + 2*C*(I+2*Δ)) :
    b'+M*(d+Δ)+(1/10)*w' ≤ (1-1/(3*M))*(B+M*D) := by
  have hM : 0 < M := by linarith
  have e : 1/(3*M)*(M*D) = D/3 := by field_simp
  have e2 : 1/(3*M)*B ≤ B/6 := by
    rw [div_mul_eq_mul_div, div_le_div_iff₀ (by positivity) (by norm_num)]
    nlinarith
  have h4 : M*Δ ≤ B/3 := by
    have h := mul_le_mul_of_nonneg_left hb hM.le
    have : M*(1/(3*M)*B) = B/3 := by field_simp
    linarith
  have h2' := mul_le_mul_of_nonneg_right hm hD
  have h3 := congrArg (fun x => M*x) he
  have h5 := mul_le_mul_of_nonneg_right (show 2.2*C+0.1 ≤ M/2 by linarith) hI
  have h6 := mul_le_mul_of_nonneg_right (show 4.4*C ≤ M by linarith) hΔ
  have h7 : (1-1/(3*M))*(B+M*D) = B + M*D - 1/(3*M)*B - D/3 := by rw [← e]; ring
  rw [h7]
  linarith only [e2,h4,h2',h3,h5,h6,hi,hq,hw,hB,hD]
#print axioms big3
#print axioms small3
example {C : ℝ} (hC : 1 ≤ C) : 2 ≤ 5*(C+1) ∧ 4.4*C+0.2 ≤ 5*(C+1) := by constructor <;> linarith
```

ESTADO: PARCIAL. Mapa de lectura: cubrí las 168 declaraciones del archivo (los 121 teoremas, 42 definiciones y 5 estructuras), 20 filas en la tabla principal; además compilan, sin gate, dos mejoras de constantes (`13C` a `9C` en `cap_contraction`; `2/α` de `7,1·10⁶` a `1,07·10⁴` en `atom_power`), que bajan exponentes y no alturas.
