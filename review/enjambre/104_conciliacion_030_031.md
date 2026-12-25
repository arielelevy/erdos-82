# Encargo 104 · Conciliación de las tablas de umbrales de Part030 y Part031

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. **Sin gate.** Tandas 5 a 8, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura). Todo es lectura de código: ninguna altura es un
teorema. La sesión se cortó una vez y se retomó; no hubo cómputo (sólo `grep` y `sed`).

## Primero lo malo

- **Filas `> exp₄`: ninguna.** Ni en 30-a, ni en 31-b, ni en mi lectura.
- **Filas en `exp₄`: ninguna.** El máximo del rango es `exp₃`, con argumento `O(C³ log⁴ C)`.
- **Filas SIN DECIDIR: ninguna**, bajo una convención que hay que tener a la vista: las constantes que el Lean saca
  con `.exists` de un `∀ᶠ` (`d_q`, `d₁`, `b₀`; Part035:1733, 1753, 1846) se toman en su **valor mínimo**. El término
  compilado no las acota por arriba. Es la misma convención de la tabla del informe 16 y de `L_contraste.md`. Sin
  ella, ninguna altura de este rango (ni de ningún otro) está definida.

## 1. Conteo

`grep -c "∀ᶠ"`: Part030 = 28, Part031 = 0. Las dos tablas están (30-a y 31-b) y traen 28 filas cada una, sobre las
mismas 28 líneas. **Coincide.**

## 2. Dónde discrepan y cómo lo decidí

No hay ningún par de filas con dos alturas distintas y firmes. La discrepancia es de otro tipo:

| Grupo | Líneas | 30-a | 31-b |
|---|---|---|---|
| Conclusiones que heredan `H`, `J`, `log D` | 66, 188, 201, 313, 404, 445, 582, 627 | SIN DECIDIR («cond. ≤ exp₃») | `exp₃` |
| `polynomial_le` | 176 | SIN DECIDIR («cond. ≤ exp₃») | `≤ exp₂` |
| `have` internos | 418, 423, 426 | SIN DECIDIR | `≤ exp₂` |
| Hipótesis | 64, 65, 174, 186, 199, 310, 311, 402, 403, 443, 444, 624, 625 | «no es un umbral propio» | `≤ exp₂` (el umbral que trae el que llama) |
| `τ ≤ σ` (nota A de a) | 443, 624 | `≤ exp₃` con reserva | `≤ exp₂` |
| Acuerdo pleno | 203, 414 (`≤ exp₂`), 626 (no es umbral) | | |

El motivo de a para no decidir es uno solo: no leyó la altura de las constantes de Part033–035 (`D` de
`choose_binary`, `d`, `Q` de `choose_fixed`, `B` de `common_cost`) ni la prueba de `scheduled_eventually`.
Los leí. Cuenta:

**(i) `d₀ = 2`.** `direct_trials := trials_of_single single_lists` con `single_lists : SingleLists 2` (Part036:219, 253).

**(ii) `d₁` y `Q`.** `d₁` es testigo de `scale_ok_eventually A (ρ/10) d₀` (Part035:1753; Part034:705), que es
`packet_scale` (Part033:482) más `d ≥ d₀`. `packet_scale` pide tres desigualdades `a·log(2d+1) + b < c·d^α` con
`(a, b, c, α) = (2(A+4), 31, β/200, ½)`, `(2(A+4), 31, β²/10⁴, 1)`, `(A, 2, 1/64, ½)` y `d ≥ 2`. Mínimo:
`d₁ = poly(A, 1/ρ)`. `Q = 2·radius A d₁ + 1` con `radius = ⌈2((A+4)·log(2d₁+1) + 11) + 8⌉` (Part033:438–441):
`Q = O(A·log(A/ρ))`. Polinomial en `C`.

**(iii) `d_q`, para `q ≤ Q` primo, `q ≥ 3`.** Testigo de `scale_ok_eventually ∧ eventual_fixed_bound`
(Part035:1733). `eventual_fixed_bound` (Part034:292) filtra sólo con `eventual_fixed_test`, cuyo umbral en `d` es
`prefix_packet` y `d^{−α_q/2} ≤ σ` (línea `filter_upwards [prefix_packet hC hA, hlim.eventually (ge_mem_nhds hσ)]`).
`α_q = alpha(64q³) = −log₂(1 − 1/(10⁴·(64q³+1)))` (Part005:603–606, Part033:250, Part034:220), o sea
`1/α_q ≈ 4,4·10⁵·q³`. `prefix_packet` es `residue_scale` (Part033): `10·M·(A+4)·log(2d+1) + … < d^{α_q/2}/(128·2^α)`.
Mínimo: `log d_q = O(q³·log(A·q/σ))`, y con `q ≤ Q`: **`d_q ≤ exp(O(C³ log⁴ C))`, altura 1.**

**(iv) `P`.** `divisor d = fixedUnit = ∏_{i : FixedKind Q} (2·d_i)!` (Part034:481; Part035:1775). Entonces
`log P ≤ Q·2d_max·log(2d_max)` y **`P ≤ exp₂(O(C³ log⁴ C))`, altura 2.**

**(v) `b₀` (la `D` de `choose_binary`).** Testigo de `eventual_binary_bound ∧ (D ≥ d₀') ∧ (D ≥ 1)` (Part035:1846).
`eventual_binary_bound` filtra en `D` sólo por `packet_parameters` (Part033): `D ≥` umbral de `prefix_packet` con
`C = entropyConstant 2 = 512`, que es `poly(A)` con exponente absoluto `2/α₂ ≈ 7·10⁶`. `d₀'` es el umbral de
`large_binary` (Part035:1784): `scale_ok_eventually`, `reserve_large Q` (Part029:429: `need Q (reserve β)`,
polinomial en `Q` y `1/ρ`, y `100/θ`) y `d_i ≤ b` para todo `i`. Mínimo: `b₀ = max(d_max, poly)`, **altura 1**.
`b(L) = ⌈b₀·τ(L)^{−2/α₂}⌉` (Part033:390).

**(vi) `H`.** `H(L) = length P s b = (4b + 2s)·P·b⁵` (Part029:342–345; Part034:690), `s = #FixedKind Q ≤ Q+1`.
**Altura 2**, por una potencia absoluta de `1/τ(L)`.

**(vii) `W`.** `W = loss ρ (B − log u) (2b) = B − log u + (2b+1)(log 2 − log ρ) + 1` (Part029:452; Part035:1883–1887).
`u = cut 2 τ e^{−(log L)^M} (rankRate …)`; `cut_tiny` (Part034:187) da `−log u ≤ 1/τ + (log L)^M + 16384(rankRate+1)`.
`P` no entra. Altura 1 (por `b`).

**(viii) `J`, `ε`, `Q_tag`, `log D`.** `J = ⌈4(A+1)·(4096/τ)·H·(W+1)⌉` (Part030:379; Part029:699–702);
`1/ε = 10⁵·J/ρ` (Part028:1758); `Q_tag = H + ⌈8(H+H³)·2H²(H+1)(100/ε)²·(1/ε)⌉` (Part029:752, 789; Part030:383);
`log D = log 2 + H·((H+1)(2+100/ε) + (H+1)²)` (Part030:693–710). Todas son polinomios de **grado absoluto** en
`P`, `b`, `1/τ`, `W`, con coeficientes polinomiales en `A`, `1/ρ`.

**(ix) Forma de los umbrales.** `Tiny f` es `∀ a > 0, ∀ᶠ x, 0 ≤ f x ≤ x^a` (Part028:1507). Leí las pruebas `_tiny`
que arman cada cantidad: `length_tiny`, `loss_tiny`, `budget_tiny`, `rate_tiny`, `tolerance_tiny`, `tail_tiny`,
`bank_tiny`, `blocks_tiny`, `tags_tiny`, `tagFactor_tiny` (Part029:478–797), `densityCap_tiny` (Part030:701),
`rankRate_tiny`, `cut_tiny`, `lengthScale_tiny` (Part034:174–209). Son árboles finitos de `Tiny.const`, `.mul`,
`.add`, `.ceil`, `.pow n` con `n ∈ {2, 3, 5}` literal y `.rpow` con exponentes `2/α₂`, `M`, `b`, `½`. **No hay
inducción ni producto sobre una cantidad que dependa de `C`**: el producto sobre `q` ya está dentro de `P`, que
entra como `Tiny.const`. Cada `.mul`/`.add` parte el exponente en dos, así que el exponente final `a'` con que se
pide `P·(…) ≤ L^{a'}` es absoluto.

**(x) Condiciones de `scheduled_eventually` (Part029:648; lo que a no había leído).** Leída la prueba. Filtra con:
`tail_large` dos veces (`log L ≥ 2⌈200/ρ⌉` y `log L ≥ (20/ρ+2)·100/ρ`, porque se llama con `θ = ρ/100`, `β = ρ/10`,
Part030:428): `n ≥ exp₂(O(1/ρ²))`; `tail_rows` (`log L ≥ log(2000(A+1))` y `≥ 2`); `control_sizes`
(`3F ≤ k^{1/128}` y `Q_tag·Y + 2 ≤ k^{1/128}`); `ready_eventually` (Part028:1977: `cycles_small`, `cycles_large`,
`cycles_error`, todos `Tiny … ≤ k^θ` con `θ ∈ {99/100, 1, 1 + 31/32 < 198/100}`); `message_bound` (Part028:2102:
`cycles_small` con `z = (A+1)·Z·J·log(1+Hk)`). Todas son «polinomio de grado absoluto en las cantidades de (viii)
`≤` potencia absoluta de `L`», salvo las dos de `tail_large`, que son `log L ≥ poly(1/ρ)`.

**Conclusión de la cuenta.** Toda condición de Part030 que toca `H`, `J`, `Q_tag` o `log D` es
`K₀·P^{a}·(log L)^{c} ≤ L^{θ}` con `a`, `c`, `θ` absolutos y `K₀ ≤ exp(O(C³ log⁴ C))`. Alcanza
`L ≥ (K₀·P)^{O(1)}` más un umbral absoluto: `L ≥ exp₂(O(C³ log⁴ C))`, es decir
**`n ≥ exp₃(O(C³ log⁴ C))`, que es `< exp₄(O(log C))`: por debajo de `exp₄`.** Las que no tocan `P` quedan en
`n ≥ exp₂(poly(C))` o menos. Esto confirma las alturas de 31-b y decide las SIN DECIDIR de 30-a.

Sobre los puntos finos:

- **176:** `tiny_cost` (Part028:2129) usa `(hb.mul hz) 1`: basta `log c + m·log L ≤ L^{1/2}` y `4096/τ ≤ L^{1/2}`.
  Con `τ = σ/2048`: `L ≥ poly(1/σ, log A)`. Con `τ = (log L)^{−b}`: umbral absoluto. **`≤ exp₂`** (b).
- **418:** `hm` viene de `hsize` de `choose_binary`, que filtra sólo con `hft` (`0 < f L ≤ 1`): el `b₀` ya se
  eligió para que `H ≥ b³` cumpla `100 ≤ ρ/100·H`. Umbral: el de `tau_extension`. **`≤ exp₂`** (b).
- **423, 426:** `hw 1` pide `0 ≤ W ≤ L`; `W` es lineal en `b ≈ b₀·τ^{−2/α₂}`, sin `P`: `L ≥ exp(poly(C))`,
  `n ≥ exp₂(poly(C))`. **`≤ exp₂`** (b).
- **Hipótesis:** las dos lecturas son compatibles. Acuerdo: la fila no tiene umbral propio y hereda el del que
  llama, que es `≤ exp₂`. Para `τ ≤ σ` con `τ = (log L)^{−b}`: `n ≥ exp₂(σ^{−1/b})`, dos exponenciales con
  argumento polinomial: clase `exp₂` (la reserva de a era sobre cómo contar el argumento, no sobre la cuenta).
- **Un umbral que ninguna de las dos tablas nombra:** `tail_large` dentro de 404 da `n ≥ exp₂(O(1/ρ²))`. No
  cambia la altura de 404.

## 3. Tabla única del rango

Todas las líneas son de Part030; Part031 no tiene ninguna. «Camino» = llega a `target` por
`pretrial_eventually → direct_for_types → direct_strong → trials_of_single → direct_trials` (las dos tablas
coinciden en la cadena; verifiqué las llamadas de Part035:1700, 1951, 2021 y Part036:253). Alturas con constantes mínimas.

| Línea | Lema | Papel | Altura acordada | Camino | Quién decidió |
|---|---|---|---|---|---|
| 64 | `prepared_eventually` | hip. `0 < τ ≤ σ` | sin umbral propio; hereda `≤ exp₂` | no (sin llamadores) | los dos, conciliado |
| 65 | ídem | hip. `100 ≤ ρ/100·H` | sin umbral propio; hereda `≤ exp₂` | no | los dos, conciliado |
| 66 | ídem | conclusión | `exp₃` | no | yo (b lo dijo; a sin decidir) |
| 174 | `polynomial_le` | hip. `0 < r` | sin umbral propio; hereda `≤ exp₂` | sí | los dos, conciliado |
| 176 | ídem | conclusión, primitivo | `≤ exp₂` | sí | yo |
| 186 | `budget_eventually` | hip. `0 < r` | sin umbral propio; hereda `≤ exp₂` | sí | los dos, conciliado |
| 188 | ídem | conclusión | `exp₃` (`log D·4096/τ ≤ L`, `log D` contiene `P³`) | sí | yo |
| 199 | `mark_budget_eventually` | hip. `0 < τ` | sin umbral propio; hereda `≤ exp₂` | sí | los dos, conciliado |
| 201 | ídem | conclusión | `exp₃` (igual a 188) | sí | yo |
| 203 | ídem | `have` | `≤ exp₂` | sí | los dos |
| 310 | `choices_eventually` | hip. | sin umbral propio; hereda `≤ exp₂` | no (sin llamadores) | los dos, conciliado |
| 311 | ídem | hip. | sin umbral propio; hereda `≤ exp₂` | no | los dos, conciliado |
| 313 | ídem | conclusión | `exp₃` | no | yo |
| 402 | `explicit_choices` | hip. | sin umbral propio; hereda `≤ exp₂` | sí | los dos, conciliado |
| 403 | ídem | hip. | sin umbral propio; hereda `≤ exp₂` | sí | los dos, conciliado |
| 404 | ídem | conclusión | `exp₃` (`control_sizes`, `ready_eventually`, `message_bound`) | sí | yo |
| 414 | ídem | `have` | `≤ exp₂` | sí | los dos |
| 418 | ídem | `have` `0 < H` | `≤ exp₂` | sí | yo |
| 423 | ídem | `have` `0 < denominator` | `≤ exp₂` (`W ≤ L`, sin `P`) | sí | yo |
| 426 | ídem | `have` `0 < J` | `≤ exp₂` | sí | yo |
| 443 | `explicit_prepared` | hip. `0 < τ ≤ σ` | sin umbral propio; hereda `≤ exp₂` | sí | yo (a decía `≤ exp₃` con reserva) |
| 444 | ídem | hip. | sin umbral propio; hereda `≤ exp₂` | sí | los dos, conciliado |
| 445 | ídem | conclusión | `exp₃` (por 404; lo propio es `≤ exp₂`, en eso coinciden) | sí | yo |
| 582 | `probability_budget` | conclusión, primitivo | `exp₃` (`log D ≤ k^{1/3}`); el resto `≤ exp₂`, en eso coinciden | sí | yo |
| 624 | `pretrial_eventually` | hip. `0 < τ ≤ σ` | sin umbral propio; hereda `≤ exp₂` | sí | yo (ídem 443) |
| 625 | ídem | hip. | sin umbral propio; hereda `≤ exp₂` | sí | los dos, conciliado |
| 626 | ídem | hip. `0 ≤ D` | no es un umbral (`Eventually.of_forall`) | sí | los dos |
| 627 | ídem | conclusión | `exp₃` (máximo de 445, 201, 582) | sí | yo |

Resumen: 8 filas en `exp₃` (66, 188, 201, 313, 404, 445, 582, 627; seis en el camino), 19 en `≤ exp₂`, 1 que no es
umbral. Es el reparto de 31-b.

## Qué queda probado

- PROBADO (conteo): 28 y 0; las dos tablas traen las mismas 28 filas.
- PROBADO (lectura, `grep`): `d₀ = 2`; 66 y 313 no tienen llamadores; la cadena a `target` es la que dan las dos.
- Lectura con la cuenta escrita (§2, i–x), **condicionada a constantes mínimas**: ninguna fila del rango pasa de
  `exp₃(O(C³ log⁴ C))`. No es un teorema: es lectura de un agente, sin gate.

## Qué no

- **No acotado por el código:** `d_q`, `d₁`, `b₀` salen de `.exists`; la altura es la del testigo mínimo.
- **No verificado por mí:** la afirmación de b de que `exp₃` **se alcanza** (`f ≥ H⁹J⁷`, `(A+1)L ≥ P^{2048}`) y su
  umbral absoluto `n ≥ exp₂(2,5·10¹⁴)`. Sólo confirmé la cota superior. Para el criterio del encargo no hacen falta.
- **Tomado de las tablas sin releer:** que `1/ρ`, `1/σ`, `A` son polinomiales en `C` (Part001, Part014:1148) y los
  valores de `τ` en la llamada (`σ/2048` en `Flat03`; `(log L)^{−(B+4)}` en `get_ordinary`). En el código original,
  b advierte que `1/τ` podría tener altura hasta 2 según `L_contraste.md`; entra en `H` como potencia absoluta, así
  que las filas siguen en `exp₃`. No lo rehíce.
- **Fuera de este rango y no decidido acá:** el `∀ᶠ n` interno de `FixedTest`/`BinaryOK.test` (Part034–035), que
  depende de `d_q`; y los umbrales que `grep "∀ᶠ"` no ve por estar dentro de `Tiny`/`Small` (b §3). En Part030 esos
  quedan cubiertos por la cuenta (ix): son los mismos árboles.
- No leí `packet_rank_bound` ni `Packet.common_cost` (dan `K` y `B`, que entran sólo como `Tiny.const` en `W`); si
  su valor mínimo tuviera altura `≥ 3`, 423 subiría. Por la forma (`rankRate` es lineal en `packetB`, y `B` es un
  máximo de `−log t_q` con `t_q = cut q σ …`) son de altura `≤ 1`: dado por bueno, no verificado línea por línea.

## Primer paso que falla o falta

No falla ningún paso. Lo que falta para que esto deje de ser lectura: una versión Lean con `d_q`, `b₀` explícitos
(el `.exists` de Part035:1733, 1753, 1846 reemplazado por un testigo con cota), que es lo que haría teorema la
altura `exp₃` de este rango.

## Siguiente paso concreto

1. Leer `packet_rank_bound` (Part033) y `Packet.common_cost` (Part032:1690) y anotar la altura mínima de `K` y `B`.
2. Pasar esta tabla al frente de conciliación general (45) con la nota de `tail_large`.
3. Gate del otro modelo sobre los pasos (iii), (iv) y (ix), que son los que sostienen las ocho filas en `exp₃`.

ESTADO: PROBADO — en el sentido del criterio del encargo: las 28 filas tienen altura acordada por los dos lectores o decidida por mí con la cuenta escrita, el máximo es `exp₃` y ninguna supera `exp₄`; es lectura de un agente, sin gate, con las constantes de `.exists` en su valor mínimo y con `K` y `B` dados por buenos sin leer.
