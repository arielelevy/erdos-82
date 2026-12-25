# Encargo 30 · Tabla de umbrales: Part030 y Part031 (lector a)

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. **Sin gate.** Tanda 3, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura; nada editado ni recompilado). Todo es lectura de
código: ninguna fila es un teorema. No abrí ningún informe `2x_…`/`3x_…`; sí el 16 (§1) y `_gate_lean/Flat03.lean`
(l. 345–375, para ver con qué `τ` se llama a `SplitLemma`).

**Conteo.** `grep -c "∀ᶠ"`: Part030 = 28, Part031 = 0. Total 28. **Coincide** con lo esperado.

## Respuesta corta

- **Ninguna fila leída supera `exp₄` con cuenta en mano.** No hay refutación de la lectura en este rango.
- **Ninguna de las 28 queda decidida en `exp₄` o menos sin condición.** Las 28 están en el módulo `DirectScale` /
  `Path82.Controller`, que es la **rama `SplitLemma`** (`Trials`), no la rama `Post.parameters` de la tabla del
  informe 16. Sus parámetros no son los de esa tabla: son funciones de `L` (`τ(L)`, `H(L)`, `W(L)`, `D(L)`) con
  hipótesis `Tiny`/`Small`, y los umbrales de esas hipótesis se fijan **fuera de mi rango** (Part028–029 y 033–035).
- De las 28 líneas: **14 son hipótesis** (no son umbrales: el umbral lo pone el que llama), **5 son `have`
  internos** de una prueba, **9 son conclusiones**. De las 9 conclusiones, 2 no las usa nadie (código muerto).
- Lectura condicional (PARCIAL): si las constantes existenciales de Part033–035 (`D` de `eventual_binary_bound`,
  `Q`, `d` de `choose_fixed`, `B` de `common_cost`) tienen altura `≤ 2`, todo este archivo queda en `≤ exp₃`.
  Si alguna tuviera altura `≥ 4`, las filas que la heredan pasarían `exp₄`. **Eso no lo decide este rango.**

## Primero lo malo

**Filas `> exp₄`:** ninguna encontrada.

**Filas SIN DECIDIR (7 conclusiones en el camino a `target` + 3 `have` que heredan):** l. 176, 188, 201, 404, 445,
582, 627 y, por herencia, 418, 423, 426. (Los `have` de l. 203 y 414 quedan en `≤ exp₂`.) Motivo común, en una frase: el umbral es de la forma
«`K₁·(log L)^{K₂} ≤ L^a`» o «`K₁·(log L)^{K₂} ≤ τ(L)·L/4096`» con `a` absoluto, y `K₁` depende de constantes
existenciales elegidas en Part033–035 que no leí (no son de mi rango); además l. 404 y 445 se derivan de
`scheduled_eventually` (Part029:648) y `control_power` (Part028:1653), el primero sin leer su prueba.
Las dos conclusiones muertas (l. 66 y 313) también dependen de `choices` (Part029:833), sin leer.

## Cadena hasta el teorema final (leída con `grep`)

`pretrial_eventually` (Part030:621) ← `direct_for_types` (Part035:1700) ← `direct_strong` (Part035:1952) ←
`trials_of_single` (Part035:2021) ← `direct_trials : Trials` (Part036:253) ← `from_direct` (Part036:262, es `target`).
`Trials` (Part017:512) ⇒ `SplitLemma` (Part017:524, `split_of_trials`). **Está en el camino.**

Con qué se instancia (leído): `local_splits` (Part014:1148) llama a `split ρ (σ/4) (4(C+1)) M τ`, o sea, en mi
archivo `ρ := ρ`, `σ := σ/4`, `A := 4(C+1)`, `M := M+2`, `C := 4` (Part035:2021) y

- `τ ≡ σ/2048` constante (`Flat03`:355–356, `const_split`), o
- `τ(n) = (log log n)^{−(B+4)}` (Part015:69–70, `get_ordinary`), que en `L` es `τ(L) = (log L)^{−b}` (Part034:18).

Todo eso es altura 0 en la notación del 16 (polinomios en `C`, `1/ρ`, `1/σ`, `M`, `B`). **OJO con `n`:** en esta rama
`n` es `W.ncard`, el tamaño de un pool `W ⊆ R` con `|W| ≥ |R|^{1−σ/16}` (Part014:1151–1160): un umbral `N` acá se
vuelve `|R| ≥ N^{1/(1−σ/16)}`, que no cambia la altura para altura `≥ 1`.

Las funciones (leídas en Part035:1848–1892, fuera de mi rango, sólo la forma):
`b(L) = lengthScale D τ(L) α = ⌈D·τ(L)^{−2/α}⌉` (Part033:390), con `D` **testigo de un `∀ᶠ`** obtenido por `.exists`
(Part035:1846–1847); `H(L) = length …(b L)`; `W(L) = loss ρ (B − log u(L)) (2 b(L))`,
`u(L) = cut 2 τ(L) exp(−(log L)^M) …`. Con `τ` constante, `b` y `H` son constantes y `W` crece como potencia de
`log L` (exponente ligado a `M`); con `τ = (log L)^{−b}`, todo es `K₁(log L)^{K₂}`.

**Cuenta tipo (la única que hace falta).** `Tiny f` (Part028:1507) es `∀ a > 0, ∀ᶠ x, 0 ≤ f x ≤ x^a`. Para
`f(L) = K₁(log L)^{K₂}` y `a` absoluto, alcanza `L ≥ max(K₁^{2/a}, exp(O((K₂/a)·log(K₂/a))))`. En `n`:
`n ≥ exp(K₁^{2/a})` y `n ≥ exp₂(O(K₂ log K₂))`. Con `K₂` de altura 0 (polinomio en `X`): `exp₂(poly(X)) ≤ exp₃(O(log X))`,
o sea **`≤ exp₃`**. Con `K₁` de altura `h`: altura `h+1`. Los `a` que aparecen en mi archivo son absolutos:
`1`, `1/128`, `1/3`, `15/16 − 1/3`, `1 − 1/3`, `1 − 80/128`, divididos por 2 en cada `Tiny.mul`/`Tiny.add`
(Part028:1535–1549). **No di por probado** que `K₁`, `K₂` tengan la altura dicha: `K₂` lo leí por la forma;
`K₁` no (depende de `D`, `Q`, `d`, `B`).

## Tabla: una fila por aparición (28)

Abreviaturas: **H** = hipótesis del enunciado (no es un umbral propio); **I** = `have` interno; **C** = conclusión.
«Camino» = en la cadena a `target` de arriba. Altura «cond. ≤ exp₃» = `≤ exp₃` **si** las constantes existenciales
de Part033–035 tienen altura `≤ 2`; SIN DECIDIR como etiqueta.

| # | Línea | Lema | Tipo | Variable | Condición «para todo grande» | Depende de | Prim./deriv. | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 64 | `prepared_eventually` | H | `L` | `0 < τ L ∧ τ L ≤ σ` | la da el que llama | — | no es un umbral propio | no (sin llamadores) |
| 2 | 65 | `prepared_eventually` | H | `L` | `100 ≤ ρ/100·H L` | ídem | — | no es un umbral propio | no |
| 3 | 66 | `prepared_eventually` | C | `n` (ℕ), `L = log n` | existen `J Q R T E f` con `Choices` y `Prepared` para todo `G`, `S` rico de tamaño `n` | `A, ρ, σ, C` + umbrales de `τ, H, W` | derivado: `choices` (Part029:833), `ht`, `Tiny.original_le` (a = 1/128) sobre `τ⁻¹`, `control_power` (Part028:1653), `n > 0` | SIN DECIDIR (depende de `choices`, sin leer); **código muerto** | **no**: `grep` no encuentra quién lo use |
| 4 | 174 | `polynomial_le` | H | `L` | `0 < r L` | el que llama | — | no es un umbral propio | sí |
| 5 | 176 | `polynomial_le` | C | `L` | `c·L^n ≤ exp(L/r(L))` (`n` exponente natural, `c ≥ 1`) | `c`, `n`, umbral `Tiny r` | **primitivo** (leída la prueba, l. 177–183): `tiny_cost` con `B = log c + n·log L`, es decir `(log c + n log L)·r(L) ≤ L` (Part028:2129, `Tiny.mul` a exponente 1) y `L > 0` | usos: `(c,n) = (16,0)` y `(A+1,1)`, `r = 4096/τ`. `τ` const.: `L ≥ O((1/σ)·log(A/σ))`, `n ≥ exp(poly X)`: **≤ exp₂**. `τ = (log L)^{−b}`: `L ≥ (log L)^{b+1}·O(log A)`, `n ≥ exp₂(O(b log b))`: **≤ exp₃**. Pero el filtro real es el de `Tiny.mul` (dos mitades, `a = 1/2`) sobre el umbral `Tiny (τ⁻¹)` que pone Part034:18–23: SIN DECIDIR en rigor; cond. ≤ exp₃ | sí (por 188 → 201 → 627) |
| 6 | 186 | `budget_eventually` | H | `L` | `0 < r L` | el que llama | — | no es un umbral propio | sí |
| 7 | 188 | `budget_eventually` | C | `L` | `ReplayBudget (original A L) (exp(L/r L)) (D L)`: `16 ≤ Z`, `k ≤ Z`, `D L ≤ Z`, `Z = exp(L/r L)` | `A`, `Tiny r`, `Tiny (log D)` | derivado: fila 5 dos veces, `original_bounds` (Part028:1582: `L ≥ max(1, 1/A)`), `tiny_cost hd` (`log D(L)·r(L) ≤ L`) | manda `log D(L) ≤ τ(L)·L/4096` con `log D = log 2 + H·((H+1)(2+100/ε)+(H+1)²)` (l. 696–697; `ε = tolerance(ρ/100) J`): polinomio en `H(L)`, `J(L)`. SIN DECIDIR; cond. ≤ exp₃ | sí |
| 8 | 199 | `mark_budget_eventually` | H | `L` | `0 < τ L` | el que llama | — | no es un umbral propio | sí |
| 9 | 201 | `mark_budget_eventually` | C | `L` | `ReplayBudget (original A L) (exp(τ L/4096·L)) (D L)` | ídem fila 7 con `r = 4096/τ` | derivado: fila 7 | igual que fila 7: SIN DECIDIR; cond. ≤ exp₃ | sí (l. 640, y 320 muerta) |
| 10 | 203 | `mark_budget_eventually` | I | `L` | `0 < 4096·(τ L)⁻¹` | `ht'` (fila 8) | derivado: fila 8 | la de la hipótesis `0 < τ L`: con `τ` const. trivial; con `(log L)^{−b}`, `L > 1`: **≤ exp₂** | sí |
| 11 | 310 | `choices_eventually` | H | `L` | `0 < τ L` | — | — | no es un umbral propio | no |
| 12 | 311 | `choices_eventually` | H | `L` | `100 ≤ ρ/100·H L` | — | — | no es un umbral propio | no |
| 13 | 313 | `choices_eventually` | C | `n`, `L = log n` | `ReplayBudget …` y existen `J Q R T E f` con `Choices` | `A, ρ, c`, umbrales de `τ, H, W, D` | derivado: fila 9 y `choices` (Part029:833) | SIN DECIDIR; **código muerto** | **no**: sin llamadores |
| 14 | 402 | `explicit_choices` | H | `L` | `0 < τ L` | — | — | no es un umbral propio | sí |
| 15 | 403 | `explicit_choices` | H | `L` | `100 ≤ ρ/100·H L` | — | — | no es un umbral propio | sí |
| 16 | 404 | `explicit_choices` | C | `L` | con `J = blockCount A τ H W`, `Q = tagNumber ρ H J`: existen `R T E f` con `Choices L ρ τ C W (original A L) H J Q R T E f` | `A, ρ, C` y umbrales de `τ, H, W` | derivado: `scheduled_eventually` (Part029:648, **sin leer la prueba**), filas 18–20, `L ≥ 1` | SIN DECIDIR: hereda de Part029:648 (cuenta `(1+H·k)^{T·J²} ≤ exp(τL/4096)` y `Scheduled`) | sí (l. 458) |
| 17 | 414 | `explicit_choices` | I | `L` | `0 < Z L`, `Z = 4096/τ` | fila 14 | derivado: `ht` | la de `0 < τ L`: **≤ exp₂** | sí |
| 18 | 418 | `explicit_choices` | I | `L` | `0 < H L` | fila 15 | derivado: `hm` | la de `hm` (`H L ≥ 10⁴/ρ`), que pone `choose_types` (Part035:1878, `hsize` de `choose_binary`/`large_binary`): SIN DECIDIR (fuera de rango) | sí |
| 19 | 423 | `explicit_choices` | I | `L` | `0 < denominator (Z L) (H L) (W L)` | filas 17, 18 y `hw 1` (`0 ≤ W L ≤ L`) | derivado | máx. de 17, 18 y el umbral `Tiny W` a exponente 1: SIN DECIDIR; cond. ≤ exp₃ | sí |
| 20 | 426 | `explicit_choices` | I | `L` | `0 < J L` (`blocks_charge`) | fila 19, `L ≥ 1` | derivado | la de fila 19 | sí |
| 21 | 443 | `explicit_prepared` | H | `L` | `0 < τ L ∧ τ L ≤ σ` | — | — | no es un umbral propio (ver nota A) | sí |
| 22 | 444 | `explicit_prepared` | H | `L` | `100 ≤ ρ/100·H L` | — | — | no es un umbral propio | sí |
| 23 | 445 | `explicit_prepared` | C | `n`, `L = log n` | existen `R T E f` con `Choices` y `Prepared G S n k H J Q R T E f ρ τ` para todo `S` rico de tamaño `n` | `A, ρ, σ, C` + umbrales de `τ, H, W` | derivado: fila 16, `ht`, `Tiny.original_le` (a = 1/128) sobre `τ⁻¹`, `control_power`, `n > 0` | `control_power` leído (Part028:1653–1667): `max(128, 2/ρ, 1/σ) ≤ ⌈AL⌉^{1/128}` y `(A+1)·k^{80/128} ≤ k`, o sea `L ≥ poly(1/ρ, 1/σ, A)` de grado 128: `n ≥ exp(poly X)`, **≤ exp₂**. `τ⁻¹ ≤ k^{1/128}`: const. `L ≥ (2048/σ)^{128}/A`, **≤ exp₂**; `(log L)^b ≤ (AL)^{1/128}`: `n ≥ exp₂(O(b log b))`, **≤ exp₃**. Total: SIN DECIDIR por la fila 16 | sí (l. 638) |
| 24 | 582 | `probability_budget` | C | `L` | para todo `n, τ ≤ 1, C ≥ 3, H, J, N` con `log n = L`, `J, N, N·H ≤ k`: existe `t ∈ [0,1]` con `1/2 ≤ 1 − TagBound.cost …` y `1/2 ≤ 1 − N·D·H·η − 13/1000`, `η = exp(−k^{1/3})` | `A`, umbral `Tiny (log D)` | **primitivo** (leída la prueba, l. 590–610): `original_bounds`; `0 ≤ log D(L) ≤ L`; `log 32 + 2·log k + log D(L) ≤ k^{1/3}`; `2k^{1/3} ≤ k^{15/16}`; `2(A+1)k^{1/3} ≤ k` | las dos últimas: `L ≥ poly(A)`, **≤ exp₂**. La tercera: `log D(L) = poly(H(L), J(L)) ≤ (AL)^{1/3}`, del tipo `K₁(log L)^{K₂} ≤ L^{1/3}` (vía `Tiny.add`: exponentes `1/6`, `1/12`): SIN DECIDIR; cond. ≤ exp₃. No leí `budget_small`/`budget_tail` (l. ~470–560) más allá de sus hipótesis: son lemas puntuales, sin `∀ᶠ` | sí (l. 642) |
| 25 | 624 | `pretrial_eventually` | H | `L` | `0 < τ L ∧ τ L ≤ σ` | — | — | no es un umbral propio (nota A) | sí |
| 26 | 625 | `pretrial_eventually` | H | `L` | `100 ≤ ρ/100·H L` | — | — | no es un umbral propio | sí |
| 27 | 626 | `pretrial_eventually` | H | `L` | `0 ≤ D L` | — | — | no es un umbral propio; el que llama la da con `Eventually.of_forall` (Part035:1692–1694): sin umbral | sí |
| 28 | 627 | `pretrial_eventually` | C | `n`, `L = log n` | existen `R T E f` con `Choices` y `Pretrial G W n k H J Q R T E f ρ τ C w D` para todo `W` rico de tamaño `n` | `A, ρ, σ, C` + umbrales de `τ, H, w, D` | derivado: filas 23, 9, 21 (`ht`), 24, 27 y `n > 1` | máx. de 23, 9 y 24: SIN DECIDIR; cond. ≤ exp₃ | **sí**: único punto de salida del archivo (Part035:1700) |

**Nota A (umbral de `τ ≤ σ`, que entra por las filas 21 y 25).** Lo fija `tau_extension` (Part034:24–32), fuera de mi
rango: con `τ = (log L)^{−b}` pide `(log L)^b ≥ 1/σ`, o sea `n ≥ exp₂(σ^{−1/b})`. En `get_ordinary`, `b = B+4 ≥ 4` y
la `σ` de acá es `σ/4` del pool: `n ≥ exp₂((4/σ)^{1/(B+4)})`, altura 2 con argumento `≤ O(X)`: **≤ exp₃** (y `≤ exp₂`
si se cuenta `poly(X)` adentro de una sola exponencial, que no es el caso: son dos). Es lectura mía de tres líneas.

## Qué queda probado

- PROBADO (conteo): 28 apariciones en Part030, 0 en Part031.
- PROBADO (lectura de enunciados y `grep`): 14 de las 28 son hipótesis, 5 son `have` internos, 9 son conclusiones;
  `prepared_eventually` (l. 66) y `choices_eventually` (l. 313) no tienen llamadores en Part000–036.
- PROBADO (`grep`): las otras 7 conclusiones llegan a `target` por la cadena única
  `pretrial_eventually → direct_for_types → direct_strong → trials_of_single → direct_trials → from_direct`.
- PARCIAL (lectura de prueba): los dos primitivos del rango, `polynomial_le` (l. 176) y `probability_budget`
  (l. 582), piden sólo desigualdades «polilogaritmo ≤ potencia fija de `L`» y `L ≥ poly(A)`; ninguna pide
  `log L ≥` una cantidad de altura 2 (que es lo que hace los cuellos `exp₄` del informe 16).
- PARCIAL: `control_power` (Part028:1653) en `≤ exp₂`.

## Qué no

- ABIERTO: la altura de las constantes existenciales que alimentan `H(L)`, `W(L)`, `D(L)`: `D` de
  `eventual_binary_bound` (Part035:1846), `Q`, `d`, `t` de `choose_fixed` (Part035:~1810), `B` de
  `Packet.common_cost` (Part035:1883), y el umbral de `hsize`/`large_binary` (fila 18). No son de mi rango.
- ABIERTO: el umbral de `scheduled_eventually` (Part029:648) y de `choices` (Part029:833). No leí sus pruebas.
- No comprobé con cuentas que `H(L)`, `J(L)`, `Q(L)`, `1/ε(L)` sean `K₁(log L)^{K₂}` con `K₂` de altura 0: lo leí
  por la forma de `lengthScale`, `blockCount`, `tagNumber` y de los lemas `*_tiny`, sin abrir `blocks`, `tagCount`,
  `tagFactor`, `length` ni `loss`.
- La tabla del informe 16 **no trae ninguno** de los parámetros de este archivo; su único dato sobre esta rama es
  «la rama `SplitLemma` … en `exp₃`», que el 16 dio por bueno sin releer. Mi lectura es compatible con eso y no
  lo confirma.

## Primer paso que falla o falta

Para pasar las filas 5, 7, 9, 16, 18–20, 23, 24 y 28 de SIN DECIDIR a `≤ exp₃` falta **una** cosa: la altura de `D`
en `choose_binary` (Part035:1846–1849). `D` se toma como testigo de `(eventual_binary_bound …).and (… ≥ d₀ …).exists`,
o sea «cualquier `D` por encima del umbral de un `∀ᶠ` sobre el parámetro de escala», y entra como factor en
`b(L) = ⌈D·τ^{−2/α}⌉`. Si ese umbral (en `D`, no en `n`) tiene altura `h`, entonces `H(L) ≥ D` y la fila 24 pide
`poly(D) ≤ (AL)^{1/3}`: `n ≥ exp(poly(D))`, altura `h+1`. **La lectura `exp₄` del 16 aguanta sii `h ≤ 3`.**
Lo mismo con `d₁` y `Q = 2·radius A d₁ + 1` de `choose_fixed` (Part035, `scale_ok_eventually`).

## Siguiente paso concreto

1. Quien tenga Part033–035: dar la altura del umbral de `eventual_binary_bound` (en su variable de escala `d`),
   de `scale_ok_eventually` y de `eventual_fixed_bound`, y de `Packet.common_cost`. Con eso se cierran esas filas, salvo lo que dependa de Part029.
2. Quien tenga Part029: umbral de `scheduled_eventually` (l. 648) en función de los umbrales `Tiny` de `J, H, Q, Z`.
3. Cotejo fila por fila con el lector b: los puntos donde espero diferencia son la clasificación de las líneas de
   hipótesis (yo las doy como «no es un umbral propio») y las dos conclusiones sin llamadores.

Sin cómputo: no corrí ningún script (sólo `grep`, `sed` y `wc` de lectura).

ESTADO: PARCIAL — 28 filas (28 + 0, coincide): 14 hipótesis y 2 conclusiones sin llamadores, que no son umbrales en el camino; 0 filas en `> exp₄`, 0 fijadas en `exp₄`, 2 `have` en `≤ exp₂`, y 10 SIN DECIDIR (7 conclusiones del camino a `target` y 3 `have`), todas condicionales a la altura de constantes existenciales de Part029 y Part033–035 que este rango no fija.
