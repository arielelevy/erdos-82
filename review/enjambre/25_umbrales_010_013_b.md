# Encargo 25 · Tabla de umbrales, Part010 a Part013 (lector b)

24/12/2026, objetivo `17442acd`. Autor: un agente (`claude-opus-5-6`), sin subagentes. **Sin gate.**
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura, nada recompilado). No abrí otros informes `2x_` ni `3x_`.
Todo es lectura de Lean: ninguna altura de esta tabla es un teorema.

## Primero lo malo

- **Filas `> exp₄`: ninguna.**
- **Filas SIN DECIDIR: ninguna**, tomando como dadas las alturas de los parámetros de la tabla de `16_…`, §1.
- **Filas en `exp₄`: 7**, todas de Part013: líneas 22, 236, 249, 266, 274, 399 y 414. Vienen de sólo dos cuentas:
  `tilt_window` con `ρ` (la 22) y `prior_density` (la 236, que arrastra a las otras cinco).

| Altura en `n` | Filas | Cuáles |
|---|---|---|
| `> exp₄` | 0 | — |
| `exp₄` | 7 | Part013: 22, 236, 249, 266, 274, 399, 414 |
| `exp₃` | 15 | Part011: 2046. Part012: 10, 190, 943, 952, 961, 1070, 1124, 1157, 1647, 1666, 2082. Part013: 216, 230, 562 |
| `≤ exp₂` | 14 | Part012: 94, 117, 127, 229, 280, 1739, 1764, 1778, 1789, 1797, 1849, 1856, 1900, 2045 |
| no es un umbral en `n` | 1 | Part012: 51 (lema que nadie llama) |

**Conteo.** `grep -c "∀ᶠ"` da 0, 1, 26 y 10: 37 líneas, **coincide** con lo esperado. El total del proyecto da 249.
En el camino a `target` hay 35; quedan fuera Part012:51 y Part012:1789.

## Convenciones

- `X := C⁵log⁶C`; altura `k` = `exp_k(O(X))`. `L = log n`. `ξ' = ξ/8` es lo que `Post.parameters` pasa a casi todo.
- Alturas tomadas de `16_…`, con 02 y 03 aplicados: `1/ξ`, `1/l`, `u` altura 1; `m`, `g`, `1/δ`, `1/α`, `e^T`, `1/η`,
  `1/η₀`, `1/ρ`, `2^{d+1}` altura 2; `A`, `D`, `1/σ` polinomiales en `C`.
- `η₀` es el `σ_w` de `choose_width`: sale de `ScaleCB.choose` y entra en Part014:1544.
- **Reglas de paso** (`h` = altura de `Y`, `h ≥ 1`): `L ≥ poly(Y)` da `n ≥ exp_{h+1}`; `log L ≥ Y` da `n ≥ exp_{h+2}`.
  Si `Y` es polinomial en `C`, dan `≤ exp₂` y, con `Y = O(X)`, `exp₂`.
- `raw L p = L/(log L)^p ≥ Y` se cumple con `L ≥ max(Y², c_p)`, `c_p` absoluta: cuenta como `L ≥ poly(Y)`.
- «Absoluto»: umbral que no depende de `C`. Puede ser enorme (`log L ≥ 2^820` en la fila 127), pero sólo mueve `C₀`,
  `n₀` y la constante; no la altura.
- P = primitivo, D = derivado. «Camino» = sí si llega a `target`.

## Cadena al teorema final

`Post.parameters` (Part014:1524) y `eventually_matrix` (Part014:1632) → `construct_sample` (Part017:544–550) →
`limit_of_trials` (Part017:561) → Part027:9 → `target` (Part036:261). `target_flat` usa también `construct_sample` (`Flat03`:579).
A `Post.parameters` entran `envelope`, `eventually_row_bound` (dos veces), `eventually_prior_bound` y `eventually_sampling`.
A `eventually_matrix` entra `eventually_condition`.

## Tabla

### Part011

| Línea · lema | Filtro | Condición garantizada | Umbral y parámetros | P/D | Altura en `n` y motivo | Camino |
|---|---|---|---|---|---|---|
| 2046 `eventually_room` | `K`; se usa con `K = A·L` | para `m` entre `(log K)^{b+2}` y el triple: `Room …`, `100 ≤ cW`, `100 ≤ eW`, `W² ≤ (log K)^{4b+5}`, `100W ≤ (log K)^{10b+20}`, con `W = (log K)^{2b+2}` | `log K ≥ max(1000, 100/c, 100/e)` y `10⁴(log K)^{6b+6} ≤ K`. Con `b = 80`, `c = 1/(2A)`, `e = ξ'/(4A)`: `log(AL) ≥ 3200A/ξ`, más un umbral absoluto (exponente 486) | P | **exp₃**: `log L` ≥ altura 1 | sí, por Part012:10 |

### Part012

| Línea · lema | Filtro | Condición garantizada | Umbral y parámetros | P/D | Altura en `n` y motivo | Camino |
|---|---|---|---|---|---|---|
| 10 `eventually_scales` | `K = A·L` | `Bounds K M α δ W m R J c e` para todo `m` de la ventana | el de Part011:2046 | D: 2046 | **exp₃** | sí, por 190 |
| 51 `eventually_qe` | `K` | `Sampled …` bajo las hipótesis del lema | el de la fila 10, con `B`, `c`, `e` libres | D: 10 | **no es un umbral en `n`**: nadie lo llama ni fija `c`, `e`. Con los de la 190 daría `exp₃` | no |
| 94 `eventually_power` | `L` | `1 ≤ (log AL)^a ≤ (log L)^b`, `a < b` | `log L ≥ max(log A, 2^a)`; se usa con `a = 82` y `820` | P | **≤ exp₂**: `L ≥ A` y absoluto | sí |
| 117 `eventually_class_count` | `L` | existe `N ≤ ⌈(log L)^83⌉` con `2N` entre `(log AL)^82` y el triple | el de 94 con `(82, 83)` | D: 94 | **≤ exp₂** | sí, por 190 |
| 127 `eventually_op` | `L` | `exp(−(log L)^840) ≤ exp(−(log AL)^820)` | el de 94 con `(820, 840)` | D: 94 | **≤ exp₂** | sí, por 1797 |
| 190 `eventually_select` | `L` | existe `N` como en 117 y `MaySelect A L c e N` | fila 10 en `K = AL` con `e = ξ'/(4A)`; 117; `log L ≥ max(A, 1)` (`log_power_large 72`) | D: 10, 117, `log_power_large` | **exp₃**: manda `log(AL) ≥ 3200A/ξ`; `log L ≥ A` da sólo `exp₂` | sí, por 1157 |
| 229 `eventually_window` | `L` | `Window A ξ' L`: `AL ≥ 1`, `cutoff ≥ 3`, `cutoff+1 ≤ ⌊AL/(log AL)^325⌋`, `20000(log AL)^80 ≤ ξ'L` | `AL/(log AL)^80 ≥ 20000A/ξ'`; `cutoff_large` con `p = 0`, `X = 3`: absoluto en `AL` | D: `cutoff_large`, `log_power` | **≤ exp₂**: `L ≥ poly(A/ξ)` | sí, por 1124 |
| 280 `eventually_tests` | `L` | si `t ≤ L`, `k ≤ 2AL`: polinomio de tests `+1 ≤ exp(ξ'L/4)` | `L ≥ 2A`, `L/log L ≥ 24/ξ'`, `L ≥ 9` | D: `log_count`, `log_power` | **≤ exp₂**: `L ≥ poly(1/ξ)` | sí, por 1157 |
| 943 `rounds` | `L` | existe `r` con `αL ≤ r ≤ 2αL` | `L ≥ 1/α`; se usa con `α_f/2` (`α_f = ξ'/16`) y con `β = α_f η₀²/(1024M)²`, `M = 2A+2D log 2+ξ'` | P | **exp₃**: `1/β` es de altura 2 (con `α_f` sola, `exp₂`) | sí |
| 952 `even_rounds` | `L` | existe `r` con `αL ≤ 2r ≤ 2αL` | `L ≥ 2/α`; una sola llamada (1084), con `α_f = ξ'/16`: `L ≥ 256/ξ` | D: 943 | cota **exp₃** por el lema 943; con su único argumento baja a `exp₂` (ver nota 1) | sí, por 1070 |
| 961 `budget` | `L` | `4 ≤ σ_f L`, `ML ≤ exp(σ_f L)`, `(log L)^27+1 ≤ σ_f L` | `σ_f L ≥ max(2 log M, 4)`; `raw L 1` y `raw L 27 ≥ 2/σ_f`; `1/σ_f` polinomial en `M`, `1/ξ`, `1/η₀` | P (con `log_power`) | **exp₃**: `L ≥ poly(1/σ_f)`, altura 2 | sí, por 1070 |
| 1070 `far_global_cost` | `L` | para `k ≤ 2AL`, `z ≤ e^{DL}`, `p ≤ (senders+1)^k` hay `r,u,m,d,τ,δ` con costo `≤ exp(−5AL)` | filas 952, 943 (`β`), 961 (`σ_f`, `M`), `senders_upper` (absoluto), `L ≥ 1` | D: 952, 943, 961, `senders_upper` | **exp₃**: el `d = 1024M/η₀` sólo entra como `e^{−d} ≤ 1/d` (ver nota 2) | sí, por 1124 |
| 1124 `eventual_suite` | `L` | `SuiteScale A ξ' η₀ ρ D L` | filas 229 y 1070; `log(AL) ≥ 1` | D: 229, 1070 | **exp₃** | sí, por 1157 |
| 1157 `eventually_sampling` | `L` | existe `N` con `SamplingScale A c ξ' η₀ ρ D L N` | filas 1124, 190, 280 y `senders_upper` | D: 1124, 190, 280, `senders_upper` | **exp₃** | sí, Part014:1544 |
| 1647 `countWords_le` | `L` | `card Word(width L) ≤ exp(ξL/16)` | `log L ≥ max(1, 64/ξ)`; `raw L 8 ≥ 1` | P | **exp₃**: `log L` ≥ altura 1 | sí, por 2082 |
| 1666 `ratio_lean` | `L` | `L/log L ≤ ξL/32`, `16 ≤ ξL/32` | `log L ≥ 32/ξ`, `L ≥ 512/ξ` | P | **exp₃**; acá `log L ≥ 32/ξ` es también necesario para el enunciado | sí, por 2082 |
| 1739 `sides_size` | `L` | `gpSize ≤ sideSize/8`, `classSize ≤ gpFraction·sideSize/8`, `e^{L/2} ≤ sideSize` | `L ≥ 64`, `L ≥ 512/σ`, `log L ≥ 8` | P | **≤ exp₂**: `L` polinomial en `C` | sí, por 2082 |
| 1764 `nClass_bound` | `L` | `N ≤ ⌈(log L)^83⌉ ⇒ N ≤ L` | `raw L 83 ≥ 2`, `log L ≥ 1` | P | **≤ exp₂**, absoluto | sí, por 2082 |
| 1778 `sender_bound` | `L` | `0 < senders L ≤ L` | `senders > 0`, `log L ≥ 2`, `raw L 24 ≥ 2` | P | **≤ exp₂**, absoluto | sí, por 2082 |
| 1789 `sum_penalty` | `L` | `exp(−√L) ≤ 1/16` | `L ≥ 256` | P | **≤ exp₂**, absoluto | no: `grep` no da ningún uso |
| 1797 `gp_comparison` | `L` | `exp(−(log L)^1100) ≤ qeBound A L` y `3exp(−(log L)^1098/8) ≤ qeBound A L` | fila 127 y `log L ≥ 64` | D: 127 | **≤ exp₂** | sí, por 2082 |
| 1849 `log_power_le` | `L` | `(log L)^k ≤ cL` | `raw L k ≥ 1/c`; se usa con `k = 1099` y `c = 1/2`, `ξ/8` | P | **≤ exp₂**: `L ≥ max((8/ξ)², c_p)` | sí, por 2045 |
| 1856 `small_tiny` | `L` | `exp(−(log L)^1098/8) ≤ 1/(64L²)` | `L ≥ 8`, `log L ≥ 32` | P | **≤ exp₂**, absoluto | sí, por 2045 |
| 1900 `variance_fits` | `L` | `momentLimit > 0` y `senders² + 8·senders³(log L)⁴/L ≤ momentLimit/8` | `variance_small` con `M = 8`, `d = 1/(5000²·1024)`: `log L ≥ 36/d`; `width > 0` | D: `variance_small` (Part003:1214) | **≤ exp₂**, absoluto | sí, por 2082 |
| 2045 `eventually_caps` | `L` | `Caps ξ L` (diez cotas de `tiny`, `prior`, `alpha`, `theta`, `column`, `wordCost`, `opCost`) | `L ≥ 1`, `log L ≥ 4`, fila 1849 con `1/2` y `ξ/8`, fila 1856 | D: 1849, 1856 | **≤ exp₂** | sí, por 2082 |
| 2082 `eventually_allowed` | `L` | `Allowed A σ ξ L` | filas 2045, 1739, 1778, 1900, 1647, 1666, 1764, 1797; `log L > 0` | D: esas ocho | **exp₃**: mandan 1647 y 1666 | sí, por Part013:562 |

### Part013

| Línea · lema | Filtro | Condición garantizada | Umbral y parámetros | P/D | Altura en `n` y motivo | Camino |
|---|---|---|---|---|---|---|
| 22 `envelope` | `L` | `Envelope A L ξ ρ`; el campo `tilt`: `\|h−senders/2\| ≤ 3tol ⇒ \|2h/senders−1\| ≤ ρ` | `tilt_window` con `ρ`: `log L ≥ max(6A/ρ, 1)`. El resto es menor: `eventually_numeric` pide `L ≥ 32A` y `log L ≥ max(4A², 512·5000²·A)`; `raw L 2198 ≥ 1` y `raw(AL) 80 ≥ 1`, absolutos | D: `tilt_window`, `eventually_numeric`, `log_power_large` | **exp₄**: `log L` ≥ altura 2 (`1/ρ`) | sí, Part014:1546 |
| 216 `prior_scalar_pow` | `L` | `0 ≤ M ≤ e^{δL/2}`, `P ≥ e^{−(log L)^1099}` ⇒ `e^{−δL}M/P ≤ L^{−N}` | `raw L 1099 ≥ 4/δ`; `raw L 1 ≥ 4N/δ` (`exp_linear`), `N = 7` | P (con `log_power`, `exp_linear`) | **exp₃**: `L ≥ poly(1/δ)`, altura 2 | sí, por 230 |
| 230 `prior_scalar` | `L` | la 216 con `N = 7` | el mismo | D: 216 | **exp₃** | sí, por 274 |
| 236 `prior_density` | `L` | `0 < K ≤ exp(aL/(log L)⁴)` ⇒ `2^{d+1} log K ≤ δ*L/8` | `log L ≥ max(8·2^{d+1}a/δ*, 1)`; `a = expandedBound C_b + 2`, absoluta | P | **exp₄** en las tres llamadas (cuenta abajo) | sí, por 249 |
| 249 `prior_depth` | `L`, dentro de `∃ d, ∀ a` | `2^{d+1}+2 ≤ senders L` y `momentCost ≤ exp(δ*L/4)` | `senders L ≥ 2^{d+1}+2` (`exp₃`) y fila 236 | D: 236, `senders_tendsto` | **exp₄** | sí, por 266 y 399 |
| 266 `prior_moment` | `L`, dentro de `∃ d` | la 249 con `a` fijo | el mismo | D: 249 | **exp₄** | sí, por 274 |
| 274 `prior_cost` | `L`, dentro de `∃ d` | `2^{d+1}+2 ≤ senders L` y `e^{−δL}·momentCost/P ≤ 1/L⁷` | filas 266 y 230 | D: 266, 230 | **exp₄**, por la 266 | sí, por 414 |
| 399 `eventually_row_bound` | `L`, dentro de `∃ g, ∀ a` | `g+2 ≤ senders L` y `RowBound l D ξ a L g` | fila 249 con `δ* = ξ_arg/25`. Dos llamadas: `ξ_arg = ξ'` (da `m`) y `ξ_arg = δ` (da `g`) | D: 249 | **exp₄** en las dos | sí, Part014:1540 y 1542 |
| 414 `eventually_prior_bound` | `L` | `PriorBound l D δ a L` | fila 274 con `δ` | D: 274 | **exp₄** | sí, Part014:1547 |
| 562 `eventually_condition` | **`n`**, con `L = log n` | para `R.ncard = n`, con `Pool.Conclusion` y `Prepared`: existen `w, s, μ, C` con `Selected` y `OrdinaryData` | fila 2082 en `L = log n`; `n > 0` | D: 2082 | **exp₃** | sí, Part014:1654 |

**Nota 1 (filas 943 y 952).** `rounds` tiene dos usos con alturas distintas. Puse la del peor, `β`. Quien clasifique la 952
por su único argumento, `α_f`, va a escribir `≤ exp₂`: no es una discrepancia de lectura. En el conteo quedó en `exp₃`.

**Nota 2 (fila 1070).** Era el candidato natural a subir un nivel, porque `d = 1024M/η₀` es de altura 2 y `e^{d}` sería de
altura 3. No pasa: `far_constants` elige `β = α_f η₀/(1024Md)`, polinomial en `d`, y usa `e^{−d} ≤ 1/d`. El otro
exponencial, `m = ⌈e^{4σ_f L}⌉` de `far_grid`, depende de `L` y es un testigo, no un umbral.

## Las dos cuentas que llegan a `exp₄`

**`prior_density` (Part013:236).** Hace falta `2^{d+1}·aL/(log L)⁴ ≤ δ*L/8`, o sea `(log L)⁴ ≥ 8·2^{d+1}a/δ*`; el código
pide `log L ≥ max(8·2^{d+1}a/δ*, 1)`. `d` sale de `choose_depth` con `D' = 2D log 2` y `ε = δ*/4`:
`d` es el primer entero mayor que `(100H/l)·log(16D'/δ*)` si se toma el testigo mínimo. Las tres llamadas:

| Llamada | `δ*` | `2^{d+1}` | `log₂` de `2^{d+1}` | `8·2^{d+1}a/δ*` |
|---|---|---|---|---|
| Part014:1540 (`m`) | `ξ'/25`, inversa de altura 1 | `m` | `(1/l)·log(D/ξ)`: altura 1 | altura 2 |
| Part014:1542 (`g`) | `δ/25`, inversa de altura 2 | `g` | `(1/l)·log(D/δ)`: altura 1 · altura 1 | altura 2 |
| Part014:1547 (`prior_cost`) | `δ`, inversa de altura 2 | el de `δ` | igual que `g` | altura 2 |

Entonces `log L ≥ exp₂(O(X))`, `L ≥ exp₃(O(X))`, `n ≥ exp₄(O(X))`. Sacar la raíz cuarta sólo cambia la constante.
`a` no depende de `C`: `C_b` es el testigo de `Bank.scaled` (Part004:1697), que no recibe parámetros.

**`envelope` (Part013:22).** `tilt_window` pide `log L ≥ 6A/ρ`, con `ρ = σ_f/M` y
`σ_f = min(ξ'/8, M/2, α_f η₀/(2048M), ξ'β/(48M))`. Por lo tanto `1/ρ` es polinomial en `M`, `1/ξ` y `1/η₀`. Con 02,
`1/η₀ = 8A·(200(e^T+g)/δ)²` y `e^T = (1+4000A/δ)^{40000}`, de altura 2. Queda `n ≥ exp₄(O(X))`.
**Sin 02** esta fila sube a `exp₅`, como dice `16_…`; las de `prior_density` no cambian.

## Qué queda probado

Nada en el sentido de teorema. Como lectura (PARCIAL):
- las 37 filas de arriba, con la prueba de cada primitivo leída, y sus derivados seguidos hasta el primitivo;
- que en Part010 a Part013 ninguna fila supera `exp₄`, dadas las alturas de `16_…`;
- que se cierran dos «no decididos» de `16_…`, §4: `eventually_select`/`eventually_room` y `eventually_condition` dan `exp₃`.

## Qué no

- **Tomado de `16_…` sin rehacer:** `D/σ ≍ X`, `1/ξ` de altura 1 (`Flat03`; leí `capL`, `depth`, `xi` y el enunciado de
  `xi_inv_le`) y el recorte de 02. Si alguna de esas alturas sube, suben las filas que dependen de ella.
- **Escalas mínimas:** `choose_depth` y otros dan existencia. La altura vale eligiendo el testigo mínimo o explícito.
- **Fuera de rango:** leí sólo lo necesario de Part003, 004, 008, 009, 014, 017 y 036. No reviso acá sus `∀ᶠ`. En particular no
  decido `eventually_prepare` (Part014), el otro pendiente de `16_…`.
- No calculé constantes ni hice cómputo: no hay script, sólo `grep` y lectura.

## Primer paso que falla o falta

No falla ninguno en este rango. Falta el cotejo fila por fila con el otro lector. Donde es más fácil diferir es en 943, 952
y 51, por lo dicho en la nota 1 y en la fila 51.

## Siguiente paso concreto

Comparar las dos tablas y releer primero Part013:236 y Part013:22, que son las únicas dos cuentas que fijan `exp₄` acá.

ESTADO: PARCIAL — 37 filas leídas (35 en el camino a `target`): 0 superan `exp₄`, 7 quedan en `exp₄` (Part013: 22, 236, 249, 266, 274, 399, 414) y 0 SIN DECIDIR, dadas las alturas del informe 16.
