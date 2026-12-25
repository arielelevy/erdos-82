# Encargo 28 · Tabla de umbrales: Part028 y Part029 (lector a)

24/12/2026. Un agente (`claude-fable-5-2`), sin subagentes. **Sin gate.** Tanda 3, objetivo `17442acd`.
Fuente: `~/howe82/Conjectures/Erdos/P82/` (existe; sólo lectura; nada editado ni recompilado). Sin cómputo: sólo
`grep`/`sed`. Leí `16_umbral_con_los_dos_recortes.md` §1 y ningún otro informe `2x`/`3x`.

**Conteo.** `grep -c "∀ᶠ"`: Part028 = 22, Part029 = 17, total 39. **Coincide** con lo esperado.

## Qué es este rango (leído en la fuente)

Las 39 apariciones están en los espacios `DirectScale` (Part028:1503–2137, Part029:≤880): la aritmética de escalas de
la **rama `SplitLemma`** (`target` ← `from_direct` ← `direct_trials` ← `trials_of_single` ← `direct_strong`
(Part035:1930) ← `direct_for_types` ← `pretrial_eventually` (Part030:622) ← `explicit_prepared` (Part030:441) ←
`explicit_choices` (Part030:401) ← `scheduled_eventually` (Part029:654) ← `ready_eventually`, `tail_large`,
`tail_rows`, `control_sizes`, `message_bound`). **No es la rama de `Post.parameters`** que tabula el informe 16:
ninguno de los parámetros de su tabla (`ξ, m, δ, g, T, η, ρ_16, u, b, d`) aparece acá. Los parámetros de este rango son
otros, y los sigo abajo.

- **Variable del filtro:** en 38 de 39 es `L : ℝ` en `atTop`, y `L = log n`: la composición con `n` se hace en
  Part030:455–461 (`htend.eventually`, `htend : log n → ∞`). La restante (Part029:430) corre sobre `d : ℕ`, una escala.
- **Forma de casi todos los umbrales.** `Tiny f` (Part028:1507) dice `∀ a > 0, ∀ᶠ x, 0 ≤ f x ≤ x^a`. Los lemas del
  rango reciben funciones `J, H, F, R, Q : ℝ → ℕ`, `Z, τ, W : ℝ → ℝ` con hipótesis `Tiny`/`Small` y concluyen
  `g(L) ≤ (⌈A·L⌉)^a` con **exponentes `a` absolutos** (`1/128`, `99/100`, `1/100`, `2·99/100 − (1+31/32) = 0,01125`,
  `1 − 80/128`, `1`). Son **derivados paramétricos**: su umbral es el del `Tiny` de la función con que se instancian.
- **Instancias en el camino a `target`** (leídas, fuera de mi rango):
  - `A_s = 4(C+1)`, `ρ` sin cambio, `σ/4`, `M` (Part014:1148, `local_splits` llama a `split ρ (σ/4) (4*(C+1)) M`);
    `τ` es constante (`get_blocks`, Part014:1873) o `(log log n)^{-b}` (`get_ordinary`, Part015:69, `tau B`).
  - `τ(L) = t` ó `(log L)^{-b}` (`tau_extension`, Part034:11–33).
  - `b(L) = lengthScale D (τ L) α = ⌈D·τ(L)^{-2/α}⌉` (Part033:390; Part035:1846), `α = Ent.alpha(entropyConstant 2)`,
    `entropyConstant 2 = 512` (Part034:220): `α` es absoluta. `D` sale de un `.exists` (Part035:1843–1844) y además
    `D ≥ d₀'`, el umbral de `large_binary` (Part035:1797; ahí entra `reserve_large`, mi fila 23).
  - `H(L) = length (divisor d) s (b L) = (4b+2s)·(divisor d)·b⁵` (Part029:342–345; Part035:1886), con
    `divisor d = ∏ (2 d_i)!` (Part034:481) y `s = |FixedKind Q_fix|`.
  - `W(L) = loss ρ (B − log u(L)) (2b(L))` (Part029:452; Part035:1883–1885), con
    `−log u ≤ τ⁻¹ + (log L)^M + 16384(rankRate+1)` (`cut_tiny`, Part034:187–197).
  - `J(L) = ⌈4(A+1)·4096·τ⁻¹·H·(W+1)⌉` (Part029:699–702, Part030:379); `Q(L) = H + ⌈8(H+H³)·tagFactor·ε⁻¹⌉`,
    `ε = ρ/(10⁵ J)`, `tagFactor = 2H²(H+1)(100/ε)²` (Part029:752, 789; Part030:383); `Z = 4096/τ`.
  - `R(L) = tailCycles L (rate) = 2(⌈(log L)²·1000·J·H/θ⌉+1)`, `θ = ρ/100`, `β = ρ/10` (Part029:530, 656–661;
    Part028:1755; Part030:429–430); `F = bank(…)`, polinomio en `E, Q, R·J, H` (Part029:536).
- **Regla de altura que uso (cuenta mía, no leída):** si `g(L) ≤ K·(log L)^c` con `K, c` constantes, entonces
  `g(L) ≤ (A L)^a` vale desde `L ≥ max((K/A^a)^{2/a}, exp(O((c/a)·log(c/a))))`. Con `a` absoluto: el umbral en `L` es
  polinomial en `K` y exponencial en `c log c`; en `n = e^L` es
  `exp(poly(K))` y `exp₂(O(c log c))`. O sea: **altura en `n` = máx(altura(K) + 1, altura(c) + 2)**, donde `K` es
  polinomio en `A, 1/ρ, 1/t, D, divisor d, s, B, C` y `c = O(b/α + M)`.

## Primero lo malo

**Filas `> exp₄`: ninguna leída.** No encontré en el rango ningún umbral que, con parámetros de altura ≤ 2, supere `exp₄`.

**Filas SIN DECIDIR: 10** (todas derivadas paramétricas, en el camino): 5, 6, 10, 12, 14, 17, 20, 22 de Part028 y
27, 31 de Part029 (numeración de la tabla). Motivo común: su umbral en `n` es `máx(altura(K)+1, altura(c)+2)` y no
decidí, porque se eligen **fuera de mi rango**:
1. la altura de `divisor d = ∏(2d_i)!` y de `Q_fix`, `d_i` (`choose_fixed`/`choose_prime_scale`, Part035:1733–1767,
   salen de `.exists` sobre `scale_ok_eventually ∧ eventual_fixed_bound`); el informe 16 da «el factorial en `exp₃`»
   por bueno sin releer, y yo tampoco lo releí;
2. la altura de `D` (Part035:1843) y de `B`, `K`;
3. la altura de `M`, de `t` y de `b` en los dos sitios que llaman a `split` (Part014:1873 y Part015:69): `M` y `B`
   son argumentos universales de `PoolLemma` (Part000:556) y no seguí quién los fija.
Con eso: **quedan ≤ `exp₄` si y sólo si** (por la regla de arriba) las constantes `K` tienen altura ≤ 3 y los
exponentes `b/α`, `M` altura ≤ 2. Si `divisor d` tuviera altura 3 como valor, estas filas darían `exp₄`; si 4, `exp₅`.

**Dos filas decididas bajo una condición que no verifiqué hasta el final** (25 y 8): dependen de `1/ρ` y `1/σ` del
`Rich5` con que se llama a `split`. Leí que `local_splits` los pasa sin cambio desde `PoolLemma` (`ρ`, `σ/4`); no
seguí la altura de los `ρ, σ` de `PoolLemma` (en el informe 16 son datos del problema, altura 0). La fila 25 es la
más cara del rango y va con cuenta completa:

> **Fila 25, `tail_large` (Part029:550–556), primitivo.** El filtro es
> `Real.tendsto_log_atTop.eventually (eventually_ge_atTop C)` y `…(1)`: pide **`log L ≥ max(C, 1)`**, o sea
> `L ≥ e^C`, `n ≥ exp₂(C)`. (La prueba sólo necesita `(log L)² ≥ C/2`; el filtro escrito pide más.) Se llama en
> Part029:672–673 con `C = 2·triangles θ = 2⌈2/θ⌉` y `C = (2/β+2)/θ`; con `θ = ρ/100`, `β = ρ/10` (Part030:429–430):
> `C = 2⌈200/ρ⌉` y `C = (20/ρ+2)·100/ρ ≤ 2200/ρ²`. Umbral: **`n ≥ exp₂(2200/ρ²)`**. Con `1/ρ` de altura `h`:
> altura `h + 2`. Con `ρ` dato del problema (`h = 0`): `exp₂(poly)`, dentro de `exp₃`. Superaría `exp₄` sólo si el
> `ρ` de `Rich5` tuviera altura ≥ 3; en `local_splits` es el `ρ` de `PoolLemma`, sin achicar.

## Tabla (39 filas)

Abreviaturas: **P** primitivo, **D** derivado, **H** hipótesis de un lema (no afirma nada: el umbral lo trae quien
lo instancia), **Def** definición. «Camino»: sí/no según `grep` de consumidores en Part028–036.
`k = original A L = ⌈A L⌉`. «SD» = SIN DECIDIR (ver arriba).

### Part028 (22)

| # | Línea | Lema | Variable | Condición «para todo valor grande» | Depende de | Tipo | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|---|
| 1 | 1508 | `Tiny` (def) | `x` genérico (en uso `L = log n`) | `0 ≤ f x ≤ x^a`, para cada `a > 0` | `f`, `a` | Def | no es un umbral en `n`: es el esquema de todos | sí (lo usa todo) |
| 2 | 1528 | `Tiny.mono`, hip. `h` | `x` | `0 ≤ g x ≤ f x` | `f, g` | H | no es umbral propio | sí |
| 3 | 1573 | `Tiny.absorb` | `x` | `f x·x^a ≤ x^b` (`a < b`) | `Tiny f` en `b−a`; `x > 0` | D (`hf (b−a)`) | no decidido: **sin consumidores** (`grep`: sólo su definición) | no |
| 4 | 1582 | `original_bounds` | `x = L` | `A x ≤ ⌈Ax⌉ ≤ (A+1)x`, `1 ≤ ⌈Ax⌉` | `x ≥ max(1, 1/A)` | **P** (leída la prueba: dos `eventually_ge_atTop`) | `≤ exp₂` (`n ≥ e^{max(1,1/A)}`, `A = 4(C+1)`) | sí |
| 5 | 1592 | `Tiny.original_le` | `L` | `f L ≤ k^a` | `Tiny (f·A^{-a})` en `a`; fila 4; `L > 0` | D (fila 4 + `Tiny f`) | SD: la de la `f` instanciada | sí |
| 6 | 1601 | `Tiny.original_absorb` | `L` | `f L·k^a ≤ k^b` | fila 5 con exponente `b−a`; fila 4 | D | SD | sí |
| 7 | 1645 | `Small.scale`, hip. `ht` | `L` | `0 < τ L` | `τ` | H | no es umbral propio; **sin consumidores** | no |
| 8 | 1654 | `control_power` | `L` | `max(128, 2/ρ, 1/σ) ≤ k^{1/128}` y `(k^{1/128})^{80} ≤ L` | `L ≥ max(128,2/ρ,1/σ)^{128}/A`; `k ≥ (A+1)^{8/3}`; fila 4 | D de constantes (filas 5, 6, 4): condición explícita | `≤ exp₂` **si** `1/ρ, 1/σ` del `Rich5` son de altura 0 (`n ≥ exp(poly)`); en general altura(`1/ρ`)+1 | sí (Part030:460) |
| 9 | 1694 | `cycles_large`, hip. `hj`, `hh` (dos `∀ᶠ` en la línea) | `L` | `0 < J L`; `0 < H L` | `J, H` | H | no es umbral propio | sí |
| 10 | 1695 | `cycles_large` | `L` | `f L ≤ cycles k (J L) (H L)` | `Tiny (f·J·H)` en `99/100`; `hj, hh` | D (fila 5) | SD | sí (fila 17) |
| 11 | 1705 | `cycles_small`, hip. | `L` | `0 < J L`; `0 < H L` | — | H | no es umbral propio | sí |
| 12 | 1707 | `cycles_small` | `L` | `z L·(cycles·J·H) ≤ k` | `Tiny(J·H)` en `99/100`; `Tiny(2z)` absorbido `99/100 → 1` (margen `1/100`); `Tiny z` en 1 | D (filas 5, 6) | SD | sí (filas 17, 20) |
| 13 | 1720 | `cycles_error`, hip. | `L` | `0 < J L`; `0 < H L` | — | H | no es umbral propio | sí |
| 14 | 1721 | `cycles_error` | `L` | `10·k·error C k H f ≤ cycles²` | `Tiny(10(1+f+H+C)(JH)²)` absorbido con margen `0,01125`: `L ≳ [10(1+f+H+C)(JH)²]^{89}/A` | D (fila 6, fila 4) | SD (el margen más chico del rango; sigue siendo polinomial en las constantes) | sí (fila 17) |
| 15 | 1979 | `ready_eventually`, hip. `hj`, `hh` | `L` | `0 < J L`; `0 < H L` | — | H | no es umbral propio | sí |
| 16 | 1980 | `ready_eventually`, hip. `hm` | `L` | `100 ≤ θ·H L` | `θ = ρ/100`, `H` | H; se descarga en Part035:1892 con `reserve_large` (fila 23): vale para todo `L` con `0 < f L ≤ 1` | no es umbral propio | sí |
| 17 | 1981 | `ready_eventually` | `L` | `Ready k J H R (cycles) F θ C` (11 campos) | filas 12 (con `z = 8J/θ` y `z = 1`), 10 (con `f = 10`, `R`, `F+1`), 14 | D (12 ×2, 10 ×3, 14, hip.) | SD | sí (Part029:674) |
| 18 | 2103 | `message_bound`, hip. `hj`, `hh` | `L` | positividad | — | H | no es umbral propio | sí |
| 19 | 2104 | `message_bound`, hip. `hz'` | `L` | `0 < Z L` | `Z = 4096/τ` | H | no es umbral propio | sí |
| 20 | 2105 | `message_bound` | `L` | `(1 + H·k)^{N·J} ≤ exp(L/Z)`, `N = cycles·J` | fila 12 con `z = (A+1)·Z·J·log(1+Hk)`; `log(1+Hk) ≤ log 2 + 2log(A+1) + 2 log L` (`log_message_tiny`, 2073–2096) | D (fila 12, fila 4) | SD | sí (Part029:676) |
| 21 | 2130 | `tiny_cost`, hip. `hz'` | `L` | `0 < Z L` | — | H | no es umbral propio | sí |
| 22 | 2131 | `tiny_cost` | `L` | `B L ≤ L/Z L` | `Tiny(B·Z)` en `a = 1` | D (`Tiny`) | SD (depende de `B` instanciada: Part030:179, 191; Part032:1989) | sí (por `mark_budget_eventually`, Part030:640) |

### Part029 (17)

| # | Línea | Lema | Variable | Condición «para todo valor grande» | Depende de | Tipo | Altura en `n` | Camino |
|---|---|---|---|---|---|---|---|---|
| 23 | 430 | `reserve_large` | `d : ℕ` (escala; en uso `d = b`, Part035:1797) | `1 ≤ d`, `2·need M (reserve β) ≤ d`, `2·reserve β·(6M+6)/β ≤ d`, y `d³ ≤ H ⇒ 100 ≤ θH` | `d ≥ max(1, 2[2(M+1)²+(⌈8/β⌉+1)(3M+2)], 2⌈8/β⌉(6M+6)/β, 100/θ)`; `M = Q_fix`, `β = ρ/10`, `θ = ρ/100` | **P** (cuatro `eventually_ge_atTop`) | **no es un umbral en `n`**: acota por abajo a `D` (vía `choose_binary`, Part035:1842–1858, `b L ≥ D ≥ d₀`), polinomial en `Q_fix` y `1/ρ` | sí |
| 24 | 550 | `tail_large`, hip. `hl` | `L` | `0 < l L ≤ 1` | `l = rate θ J H` | H (se prueba en fila 32) | no es umbral propio | sí |
| 25 | 551 | `tail_large` | `L` | `C ≤ tailCycles L (l L)` | **`log L ≥ max(C, 1)`**; `C ∈ {2⌈200/ρ⌉, (20/ρ+2)·100/ρ}` | **P** (leída la prueba) | `n ≥ exp₂(2200/ρ²)`: `≤ exp₃` si `1/ρ` es de altura 0 (≤ `exp₂` en el sentido laxo si `1/ρ² = O(X)`); en general altura(`1/ρ`)+2. Cuenta arriba | sí (Part029:672–673) |
| 26 | 560 | `tail_rows` | `L` | `∀ l > 0`, `2·log(2000k)/l + 1 ≤ tailCycles L l` | `log L ≥ max(log(2000(A+1)), 2)`; fila 4 | **P** (leída) | `≤ exp₂` (`n ≥ exp(max(2000(A+1), e²))`) | sí (Part029:675) |
| 27 | 610 | `control_sizes` | `L` | `3F ≤ k^{1/128}` y `Q·T + 2 ≤ k^{1/128}` | `Tiny(3F)`, `Tiny(QT+2)` en `1/128` | D (fila 5 ×2) | SD (exponente `1/128`: `L ≳ (3F)^{128}/A`; `F = bank` es el polinomio de mayor grado del rango) | sí (Part029:675) |
| 28 | 651 | `scheduled_eventually`, hip. `hj`, `hh` | `L` | positividad | — | H | no es umbral propio | sí |
| 29 | 652 | íd., hip. `hm` | `L` | `100 ≤ θ·H L` | — | H (como fila 16) | no es umbral propio | sí |
| 30 | 653 | íd., hip. `hz'` | `L` | `0 < Z L` | — | H | no es umbral propio | sí |
| 31 | 654 | `scheduled_eventually` | `L` | `∃ R T E f, Scheduled … ∧ (1+H·k)^{T·J·J} ≤ exp(L/Z)` | filas 25 (×2), 32, 17, 26, 27, 20 | D (los siete nombrados) | SD = máx de esas; la parte decidida (25, 26) es `≤ exp₃` bajo la condición sobre `ρ` | sí (Part030:429) |
| 32 | 663 | íd., `have hl` | `L` | `0 < l L ≤ 1` | `hj`, `hh` (y `potential_window`, sin filtro) | D (hipótesis 28) | sin umbral propio | sí |
| 33 | 835 | `choices`, hip. `ht` | `L` | `0 < τ L` | — | H | no es umbral propio | **no**: `choices` sólo lo usan `prepared_eventually` (Part030:61) y `choices_eventually` (Part030:308), ambos sin consumidores; el camino usa `explicit_choices` (Part030:401) |
| 34 | 836 | `choices`, hip. `hm` | `L` | `100 ≤ ρ/100·H L` | — | H | no es umbral propio | no |
| 35 | 837 | `choices` | `L` | `∃ J Q R T E f, Choices L ρ (τ L) C (W L) k (H L) …` | fila 31, filas 36–39, `Tiny b` en 1, `L ≥ 1` | D | SD (misma forma que `explicit_choices`) | no |
| 36 | 848 | `choices`, `have hz'` | `L` | `0 < Z L` | `ht` | D (fila 33) | sin umbral propio | no |
| 37 | 852 | `choices`, `have hH` | `L` | `0 < H L` | `hm` | D (fila 34) | sin umbral propio | no |
| 38 | 857 | `choices`, `have hd` | `L` | `0 < denominator (Z L) (H L) (W L)` | 36, 37, `Tiny W` en `a = 1` (sólo para `W ≥ 0`) | D | la de `0 ≤ W`: SD, trivial si `W ≥ 0` siempre | no |
| 39 | 861 | `choices`, `have hj` | `L` | `0 < J L` | 38, `L ≥ 1` | D | `≤ exp₂` dada 38 | no |

Recuento: 39 filas. **18** no son umbral en `n` (1 definición, 16 hipótesis, 1 sobre `d`); **4** primitivos en `L`
(4, 8, 25, 26; 8 es derivado de constantes con condición explícita), todos `≤ exp₃` bajo la condición sobre `ρ, σ`;
**10** derivados en el camino SIN DECIDIR (5, 6, 10, 12, 14, 17, 20, 22, 27, 31); **7** fuera del camino o sin umbral
propio (3, 32, 35–39; la 7 y las 33–34 son hipótesis ya contadas). En `exp₄`: **0**. `> exp₄`: **0**.

## Qué queda probado

Nada sube a PROBADO: es una tabla de lectura.

- **PARCIAL (lectura):** en Part028–029 no hay ningún primitivo que por sí pida más que `log L ≥ poly(1/ρ, A)`
  (fila 25) o `L ≥ poly(A, 1/ρ, 1/σ)` (filas 4, 8, 26). Todo lo demás es `Tiny`-aritmética con exponentes absolutos.
- **PARCIAL (lectura):** `choices` (filas 33–39), `Tiny.absorb` (3) y `Small.scale` (7) no tienen consumidores en el
  camino a `target` (búsqueda de texto en Part028–036).
- **Leído en la fuente:** todas las líneas citadas de Part028/029/030/033/034/035 y Part014:1148, 1873, Part015:69,
  Part017:512–522, Part000:543–552. **Dado por bueno:** que `ρ, σ, C` de `PoolLemma` son de altura 0 (informe 16).

## Qué no

- No decidí la altura de las 10 filas derivadas del camino: depende de `divisor d`, `Q_fix`, `D`, `B`, `K`, `M`, `t`,
  `b`, todos elegidos en Part033–035 y en los llamadores de `split`.
- No verifiqué la altura de los `ρ, σ` con que `pool_lemma` recibe `Rich5` más allá de `local_splits`.
- La «regla de altura» es una cuenta mía de una línea, no un enunciado leído.

## Primer paso que falla o falta

Seguir `d_i` y `divisor d = ∏(2d_i)!` en `choose_fixed`/`choose_prime_scale` (Part035:1733–1767): son testigos de
`.exists` sobre `scale_ok_eventually ∧ eventual_fixed_bound`, y `H(L) ≥ divisor d·D⁶`. Con la fila 14 (margen
`0,01125`) el umbral es `L ≳ [(divisor d)^{c₁}·D^{c₂}·…]^{89}`: polinomial, así que la altura en `n` es
altura(`divisor d`)+1. Ese número es el que decide si este rango queda en `exp₃`, `exp₄` o más.

## Siguiente paso concreto

1. Leer `packet_scale` y `eventual_fixed_bound` (Part034) y dar la altura de `d_i`, `Q_fix`, `D` con escalas mínimas.
2. Leer quién fija `M`, `B` y `τ` al llamar a `PoolLemma` (Part014:1873, Part015:69, Part017:544–550).
3. Con eso, cerrar las 10 filas SD por la regla `máx(altura(K)+1, altura(c)+2)`.
4. Recorte barato, si hiciera falta: en `tail_large` basta `(log L)² ≥ C/2`; el filtro pide `log L ≥ C`.

ESTADO: PARCIAL — 39 filas (coincide el conteo); 0 por encima de `exp₄`, 0 en `exp₄`, 4 primitivos decididos en `≤ exp₃` (bajo `ρ, σ` de altura 0), 18 que no son umbral en `n`, 7 fuera del camino o sin umbral propio y 10 derivadas del camino SIN DECIDIR, porque su altura la fijan `divisor d`, `D`, `M` y `τ`, elegidos fuera de Part028–029.
