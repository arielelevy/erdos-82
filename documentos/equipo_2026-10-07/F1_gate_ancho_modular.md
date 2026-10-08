# F1 — GATE de la cota de ancho modular (C1 → F2) + antecedentes en fuente + exponente

> **Procedencia.** Autor: F1 (Claude Fable 5.1), tanda 2 del equipo 2026-10-07. **Sin gate** (es un gate;
> nadie lo gateó a él). Instrumentos propios, ninguno importa código de C1/F2:
> `codigo/equipo_2026-10-07/F1_gate_modular.jl` (descomposición modular ingenua recursiva por enumeración de
> subconjuntos, α/ω/F por todos los subconjuntos), `F1_prime_bound.jl`, `F1_polytope.jl`, `F1_exponente.jl`.
> Logs en `codigo/equipo_2026-10-07/F1_resultados/`. Fuentes leídas (PDF → texto con pypdf) en `F1_lit/`.

## 0. Veredicto en cinco líneas

1. **La cota de C1 `n ≤ (αω)^{log₂ s}` PASA el gate: 0 bloqueantes, 0 graves, 2 menores.** Prueba auditada
   línea por línea (§1) y **0 violaciones** en 2.097.152 grafos etiquetados n ≤ 7 (exhaustivo), 1,95 M
   muestreados n = 8..11 y 1,36 M evaluaciones adversariales n = 10..12 (§2).
2. **La mejora de F2 (`P(k) = (1+o(1)) ln k/ln ln k`) también pasa en su mecanismo** (§3); con la cota
   `R(h,h) ≤ C(2h−2,h−1)` ya supera `log₂ k` desde `k = 6` (tabla §3.3). El tope `M > ½` es
   imprescindible: sin él la integral nunca baja de 1.
3. ★ **Refinamiento (nuevo, prueba escrita en §4, sin gate):** partiendo `S_t` según `a_i > √t` o
   `b_i > √t` y usando Ramsey *off-diagonal* `R(⌈1/t⌉, ⌈1/√t⌉)`, el exponente baja a
   **`(½+o(1)) ln s/ln ln s`**, que **coincide con la cota inferior** de las torres de Ramsey
   (`Q[Q[…]]`, `Q` Ramsey). El exponente del potencial `αω` queda **clavado**. Corolario:
   **`F ≤ K log n` fuerza un cociente primo inducido con `|Q| ≥ n^{1−o(1)}`** (F2 tenía `n^{1/2−o(1)}`).
4. **Antecedentes (§5):** la desigualdad `n ≤ (αω)^{log₂ s}` **no la encontré publicada**; la versión
   cualitativa (hom polinomial bajo ancho modular acotado) **se deriva** de Chudnovsky–Penev–Scott–Trotignon
   2013 con exponente peor (`3 log₂ s + 11`). APS 2001 va en la dirección contraria (H-free). Lo de F3:
   Brignall–Ruškuc–Vatter 2011 da `⌈log₂(n+1)⌉` (ajustado para `K_n`), y **Boussaïri–Ille 2013 lo afina a
   `p(G) = ⌈log₂ max(α_M, ω_M)⌉ (+1)`, y `p(G) = 1` si no hay gemelos**; verificado exhaustivo n ≤ 6 (§5.3).
   ⟹ bajo F chico, primalizar cuesta `O(log log n)` vértices, y **uno solo** si G es twin-free.
5. Pregunta de COORD «¿todo G con hom chico contiene un primo inducido de tamaño `n^{1/2−o(1)}`?»:
   **no encontrado** en la literatura buscada (§5.5); con §4 el enunciado verdadero es `n^{1−o(1)}`.

---

## 1. Auditoría de la prueba de C1 (`C1_PRIMO_RED.md` §2), línea por línea

Enunciado: `s = max(2, mayor orden de un cociente primo del árbol de módulos fuertes)`, `p = log₂ s`
(≥ 1 porque s ≥ 2), entonces `n ≤ (αω)^p`.

| Paso | Afirmación de C1 | Veredicto |
|---|---|---|
| Hipótesis inductiva | `n_i ≤ (α_iω_i)^p` con el **mismo** `p` global | ✓ Correcto: los subárboles tienen `s_i ≤ s`, y `(α_iω_i)^{p_i} ≤ (α_iω_i)^p` porque `α_iω_i ≥ 1`. Hoja: `1 ≤ 1`. |
| Nodo paralelo | `α = Σα_i`, `ω = max ω_i`, `Σ(α_iω_i)^p ≤ ω^p Σα_i^p ≤ ω^p(Σα_i)^p` | ✓ Usa `p ≥ 1` (superaditividad de `t^p`). Serie: simétrico. |
| Nodo primo, `x_i + x_j ≤ 1` | «para todo par distinto» | ✓ **Vale para TODO par**: si `ij ∈ E(Q)`, `ω ≥ ω_i + ω_j` y `α_i, α_j ≤ α` ⟹ `α_iω_i + α_jω_j ≤ α(ω_i+ω_j) ≤ αω`; si `ij ∉ E(Q)`, simétrico. No hace falta distinguir adyacentes de no adyacentes: cada par cae en uno de los dos casos. |
| `k ≤ s` hijos | | ✓ por definición de `s` (orden del cociente = número de hijos, no tamaño de los módulos). |
| Caso `M ≤ ½` | `Σx_i^p ≤ k/2^p ≤ s/2^p = 1` | ✓ (`2^p = s`). |
| Caso `M ≥ ½` | `Σ ≤ M^p + (k−1)(1−M)^p`, convexa en `[½,1]`, extremos `k/2^p ≤ 1` y `1` | ✓ `M^p` y `(1−M)^p` convexas para `p ≥ 1`; una convexa alcanza el máximo en los extremos. |
| Cierre | `n ≤ (αω)^p Σx_i^p ≤ (αω)^p` | ✓ |
| `F(Q) ≤ F(G)` | Q inducido por representantes | ✓ trivial. |
| Corolario | `n ≤ F^{2p}`; si `F ≤ K log₂ n`: `log₂ s ≥ log₂ n / (2 log₂(K log₂ n))` | ✓ `F ≥ max(α,ω)` (clique y estable son regulares); si no hay primos `p = 1` y `n ≤ F²`. |

**¿Incluye el caso de un nodo primo con hijos no triviales?** Sí: la inducción trata los hijos como
módulos arbitrarios con sus `(n_i, α_i, ω_i)`; sólo usa que `α ≥ Σ_I α_i` sobre estables `I` de `Q` y
`ω ≥ Σ_C ω_i` sobre cliques, que vale para módulos de cualquier tamaño.

**Menores.** (m1) C1 escribe `p = max(1, log₂ s)`; con la convención `s ≥ 2` el `max` es redundante.
(m2) La prueba no necesita la canonicidad de Habib–Paul: basta cualquier descomposición recursiva en
módulos con cocientes de orden `≤ s` (Gallai 1967 para el árbol fuerte; en un nodo primo los hijos son los
módulos propios maximales, que particionan — mi instrumento lo verifica como autochequeo en cada nodo primo:
0 errores en los 5,4 M de grafos).

**Lo que la prueba pierde (y F2/§4 recuperan):** en el nodo primo C1 usa SÓLO la relajación por pares
`x_i + x_j ≤ 1`, para la que el perfil `x ≡ ½` es admisible y fuerza `p = log₂ k`. Pero ese perfil **no es
realizable**: `x_i = ½` exige `a_i b_i = ½` con `a_i, b_i ≤ 1`, luego `b_i ≥ ½` en todo vértice y
`b_i + b_j ≤ 1` en cada arista fuerza `b ≡ ½`, `a ≡ 1`, que viola `a_i + a_j ≤ 1` en cada no-arista.

## 2. Test exacto con instrumento propio

Estadístico: `r = log n / (log(αω) · log₂ s)`; la cota afirma `r ≤ 1`. Además la versión entera
`n ≤ (αω)^{⌈log₂ s⌉}` sin flotantes (BigInt). Peor caso buscado también entre grafos **con** nodo primo
(`r|primo`), y la razón `F(G)/F(Q_max)`.

| Corrida | grafos | con primo | viol. `r` | viol. entera | errores descomp. | max `r` | max `r` con primo |
|---|---:|---:|---:|---:|---:|---:|---:|
| exhaustivo n = 2..7 (etiquetados) | 2.131.018 | 2.046.564 | **0** | 0 | 0 | 1,000 (`K_n`, `s=2`) | **0,500** |
| muestreo n = 8 (`p ∈ {0,1..0,9}`) | 1.000.000 | 764.785 | 0 | 0 | 0 | — | 0,500 |
| muestreo n = 9 | 500.000 | 415.585 | 0 | 0 | 0 | — | 0,500 |
| muestreo n = 10 | 300.000 | 264.019 | 0 | 0 | 0 | — | 0,500 |
| muestreo n = 11 | 150.000 | 137.388 | 0 | 0 | 0 | — | 0,482 |
| adversario n = 10 (recocido, obj `r`, 20×20.000) | 359.937 | 326.886 | 0 | 0 | 0 | — | 0,500 |
| adversario n = 11 (15×20.000) | 272.984 | 270.633 | 0 | 0 | 0 | — | 0,482 |
| adversario n = 12 (10×15.000) | 137.449 | 135.696 | 0 | 0 | 0 | — | 0,500 |
| familias (`C5[C5]`, Paley 9/13/17, `P4[P4]`, `C7[K3]`, …, n ≤ 26) | 18 | 16 | 0 | 0 | 0 | — | 0,500 |

(seeds 82201–82204 y 82301–82307; adversario también con objetivo `r2` y `F/F(Q)`.)

- **El peor `r` con nodo primo es exactamente ½ en todos los barridos** (`P4`-sustituidos perfectos con
  `n = αω`, `s = 4`; `C5` y `C5[C5]`: `n = 5^t`, `αω = 4^t`). Es decir, en todo lo medido vale la cota
  **doble**: `n ≤ (αω)^{(log₂ s)/2}`. Ver §4.3.
- **`F(G)/F(Q_max)`**: `F(Q) ≤ F(G)` siempre (cociente 1 se alcanza, como dice C1). Hacia arriba la razón es
  trivialmente **no acotada** (`P4[K_m]`: `F = m`, `F(Q) = 2`); en los barridos a n ≤ 12 el máximo fue 3,5.
  No es una cantidad útil para la reducción, que sólo usa `F(Q) ≤ F(G)`.
- El estadístico «exponente por cociente» `r2` (`p₂ = max_Q log|Q|/log(α_Qω_Q)`, el que harían las torres
  homogéneas) **SÍ se viola** (2.520 veces a n = 7; testigo `g6=F@ve?`: n = 7, `αω = 6`, cociente de orden 6
  con un módulo de tamaño 2). ⟹ las torres homogéneas **no** son extremales; el exponente verdadero por
  primo no es `log|Q|/log(α_Qω_Q)`.

## 3. Gate de la versión de F2 (pizarra 22:58 / COORD 23:09)

**Mecanismo.** `a_i = α_i/α`, `b_i = ω_i/ω`, `x_i = a_ib_i`. Para todo estable `I` de `Q`: `Σ_I a_i ≤ 1`;
para toda clique `C`: `Σ_C b_i ≤ 1` (unión de estables/cliques máximos de los módulos). Con
`S_t = {i : x_i > t}`: si `I ⊆ S_t` estable, `|I|·t < Σ_I a_i ≤ 1` (porque `a_i ≥ x_i > t`); igual cliques.
⟹ `hom(Q[S_t]) < 1/t`, o sea `Q[S_t]` no tiene homogéneo de tamaño `⌈1/t⌉` ⟹ `|S_t| ≤ R(⌈1/t⌉,⌈1/t⌉) − 1`.
✓ Correcto; no usa primalidad.

**(i) Identidad layer-cake** `Σx_i^p = ∫₀¹ p t^{p−1}|S_t| dt`: ✓ trivial (`x_i ≤ 1`).

**(ii) ¿Sirve `R(h,h) ≤ C(2h−2,h−1)`?** Sí para la asintótica: con `|S_t| ≤ min(k, 4^{1/t})`, el término
`∫₀^{t₀} p t^{p−1} k dt = k t₀^p` con `t₀ = 1/log₄ k` pide `p ≥ ln k / ln log₄ k = (1+o(1)) ln k/ln ln k`,
y **la base de la cota de Ramsey sólo entra en el `o(1)`**. Para `k` finito, los valores exactos están en
la tabla §3.3 (uso `C(2h−2,h−1)` y los valores clásicos `R(3,3)=6, R(3,4)=9, R(3,5)=14, R(4,4)=18, R(4,5)=25`).

**(iii) El tope `x₁ = M`.** Es **imprescindible**: la cota integral desnuda nunca baja de 1, porque ya el
tramo `t ∈ (½,1]` (`|S_t| ≤ 1`) vale `1 − 2^{−p}` y el tramo `(⅓,½]` (`|S_t| ≤ R(3,3)−1 = 5`) suma
`5(2^{−p} − 3^{−p})`: total `1 + 4·2^{−p} − 5·3^{−p} > 1` para todo `p > 0,55`. El tratamiento correcto, que
es el que F2 anuncia y el que mi instrumento implementa:
- `M ≤ ½`: `Σx_i^p ≤ ∫₀^{½} p t^{p−1} B(t) dt`, con `B(t) = min(k, R(⌈1/t⌉,⌈1/t⌉) − 1)`;
- `M > ½`: por pares `x_i ≤ 1 − M` (`i ≠ 1`) y, como `1 ∈ S_t` para `t < 1−M`,
  `Σ_{i≠1} x_i^p ≤ ∫₀^{1−M} p t^{p−1}(B(t) − 1) dt`; se exige `M^p + ∫ ≤ 1` para todo `M ∈ (½,1]`.
Las dos cotas son monótonas en `p` (`B` no creciente), así que `P(k)` sale por bisección.

**(iv) `P(k)` numérico (`F1_exponente.jl`, `exponente.log`):**

| k | `log₂ k` (C1) | `P_F2(k)` (diagonal) | `P_F1(k)` (§4, off-diagonal) | `ln k/ln ln k` | `½ ln k/ln ln k` |
|---:|---:|---:|---:|---:|---:|
| 4 | 2,000 | 2,000 | 2,000 | 4,24 | 2,12 |
| 5 | 2,322 | 2,322 | 2,144 | 3,38 | 1,69 |
| 6 | 2,585 | 2,426 | 2,263 | 3,07 | 1,54 |
| 8 | 3,000 | 2,596 | 2,366 | 2,84 | 1,42 |
| 12 | 3,585 | 2,849 | 2,526 | 2,73 | 1,37 |
| 16 | 4,000 | 3,037 | 2,650 | 2,72 | 1,36 |
| 256 | 8,000 | 3,965 | 3,247 | 3,24 | 1,62 |
| 2^16 | 16,00 | 5,379 | 4,167 | 4,61 | 2,30 |
| 2^20 | 20,00 | 6,095 | 4,686 | 5,27 | 2,64 |
| 2^30 | 30,00 | 7,789 | 5,836 | 6,85 | 3,43 |
| 2^40 | 40,00 | 9,385 | 6,878 | 8,35 | 4,17 |
| 2^60 | 60,00 | 12,35 | 9,045 | 11,16 | 5,58 |

- F2 **supera a C1 desde `k = 6`** (para `k ≤ 5`, `R(3,3) − 1 = 5 ≥ k` y la cota colapsa a la de C1).
- `P_F2/(ln k/ln ln k)` baja hacia 1 (1,11 a `2^60`) — consistente con el `(1+o(1))` de F2.
- `P_F1/(ln k/ln ln k)` baja hacia ½ (0,81 a `2^60`, 0,90 a `2^16`): la convergencia es lenta (términos
  `ln ln ln k`), pero el límite es el de §4.
- Precisión: el tope se maximiza en una grilla de 401 valores de `M`; el tramo `(0, 10^{−12}]` se omite
  (aporta `≤ k·10^{−12p}`). Es verificación numérica del lema 1-D, no prueba.

**Veredicto F2: el mecanismo PASA (0 bloqueantes).** Graves: ninguno si la nota de F2 lleva el tope como en
(iii). El enunciado «`P(k) = (1+o(1)) ln k/ln ln k`» es correcto; **no es óptimo**: §4.

**Corolario de F2 re-derivado:** `n ≤ F^{2P(s)}`, `F ≤ K log n` ⟹ `P(s) ≥ ln n/(2(1+o(1)) ln ln n)`
⟹ `ln s ≥ (1−o(1)) ln n · (ln ln s/ln ln n)/(2c)` para `P(s) ≈ c ln s/ln ln s`; como `s ≥ exp(ln n/(2 ln ln n))`
ya por C1, `ln ln s/ln ln n → 1` ⟹ **`s ≥ n^{1/(2c) − o(1)}`**: `c = 1` (F2) da `n^{1/2−o(1)}`, `c = ½` (§4)
da **`n^{1−o(1)}`**. Y `F(Q) ≤ F(G) ≤ K log n ≤ (1/(2c)+o(1))^{-1}·K log|Q|`: constante. ✓ #82 ⟺ #82 en primos.

### 3.4 Gate del Lema D de F2 (`F2_primo_red_completo.md` §3, leído después de escribir lo anterior)

F2 pide gatear (D4) (`t₀ < δ < 1/p`) y la monotonía en `p`. Auditado en seco:
- **(D1)** `k t₀^p ≤ k^{−1/2}` para `p ≥ 2 ln k/ln ln k`, `k ≥ e^{13}`: ✓ (`ln ln k ≥ 4 ln ln 4` desde `k ≥ e^{3,7}`).
- **(D2)** `g(t) = (p−1) ln t + ln4/t` unimodal con mínimo ⟹ máximo en los extremos ⟹ el tramo `[t₀, δ]` se
  acota por `pδ·max(extremos)`: ✓.
- **(D3)** `δ ≥ 1/p`: `1 − (1−δ)^p ≥ 0,63`; `p δ^p 4^{1/δ}` unimodal, extremos `16p2^{−p} ≤ 0,16` (`p ≥ 10`) y
  `p(4/p)^p ≤ 10^{−3}`; total `< 0,3`: ✓.
- **(D4)** `δ < 1/p`: Taylor `(1−δ)^p ≤ 1 − pδ + C(p,2)δ²` (resto positivo para `p ≥ 2`) y `(p−1)δ < 1` dan
  `≥ pδ/2` ✓; subcaso `δ ≤ t₀`: `kδ^p ≤ δ k t₀^{p−1} ≤ δ k^{−1/2} ln k/ln 4 ≤ pδ/4` ✓ (`0,014 ≤ p/4`); subcaso
  `t₀ < δ`: `k t₀^p ≤ δ k t₀^{p−1}` ✓, y `pδ^p4^{1/δ} ≤ pδ/4 ⟸ (p−1) ln p ≥ ln k + ln 4` ✓ — el paso fino es
  `ln p ≥ 0,8 ln ln k`, o sea `ln ln ln k ≤ ln 2 + 0,2 ln ln k`: vale en `k = e^{13}` (0,94 ≤ 1,21), tiene su
  **margen mínimo cerca de `k ≈ e^{100}` (1,53 ≤ 1,61)** y crece después. ✓
- **Monotonía en `p`**: `B(t)` (o `N_k(t)`) es no creciente y `p t^{p−1}dt` desplaza masa hacia `t` grande,
  así que `J_k(δ)` decrece en `p`, igual que `(1−δ)^p`: un único `P(s) = max(19, 2 ln s/ln ln s)` sirve para
  todos los nodos ✓ (para `k < e^{13}`, `log₂ k < 18,76 ≤ 19`).
- **Cruce numérico independiente**: mi `P_F2(k)` (mínimo `p` exacto con la misma familia de cotas) es
  `≤ 12,35` en todo `k ≤ 2^{60}`, siempre por debajo del `max(19, 2 ln k/ln ln k)` de F2 ✓. Y mi
  `P_F2(2^{20}) = 6,095` coincide con el `p*(2^{20}) = 6,095` de la tabla de F2 (instrumentos distintos,
  mismo número). Observación menor: F2 usa `N_k(t)` para `|S_t ∖ {1}|` donde vale `N_k(t) − 1`; es más
  débil, no incorrecto.
**Veredicto Lema D: PASA (0 bloqueantes, 0 graves).** Teorema 1 de F2 (`n ≤ (αω)^{max(19, 2 ln s/ln ln s)}`)
queda **Probado módulo este gate de una sesión**; la constante `2` es holgura (§4 da `½+o(1)`).

## 4. Refinamiento: el exponente del potencial `αω` queda clavado en `(½+o(1)) ln s/ln ln s`

**Lema (F1, Probado — prueba de 8 líneas, sin gate).** En un nodo primo con `k` hijos, para `t ∈ (0,1)` sea
`A_t = {i ∈ S_t : a_i > √t}` y `B_t = S_t ∖ A_t`. Como `a_ib_i > t` y `a_i, b_i ≤ 1`, todo `i ∈ B_t` tiene
`b_i > √t`, y todo `i ∈ S_t` tiene `a_i > t` y `b_i > t`. Entonces:
- en `A_t`, un estable `I` de `Q` cumple `|I|√t < Σ_I a_i ≤ 1` ⟹ `α(Q[A_t]) < 1/√t`; una clique `C` cumple
  `|C| t < Σ_C b_i ≤ 1` ⟹ `ω(Q[A_t]) < 1/t`. ⟹ `|A_t| ≤ R(⌈1/t⌉, ⌈1/√t⌉) − 1`.
- en `B_t`, simétrico: `|B_t| ≤ R(⌈1/√t⌉, ⌈1/t⌉) − 1`.
⟹ `|S_t| ≤ 2(R(⌈1/t⌉, ⌈1/√t⌉) − 1) ≤ 2 C(⌈1/t⌉ + ⌈1/√t⌉ − 2, ⌈1/√t⌉ − 1)` (Erdős–Szekeres).

**Asintótica.** `C(v+u, u) ≤ (e(v+u)/u)^u` con `u ≈ t^{−1/2}`, `v ≈ t^{−1}` da
`|S_t| ≤ exp((½+o(1)) t^{−1/2} ln(1/t))`, contra `4^{1/t}` de la diagonal. El `t₀` donde esta cota llega a
`k` es `t₀ ≈ (ln ln k/ln k)²`, y `k t₀^p ≤ 1` pide `p ≥ ln k/ln(1/t₀) = (½+o(1)) ln k/ln ln k`. La cola
`∫_{t₀}^1` está dominada por un entorno de `t₀` de ancho `≈ t₀/ln k` (la cota de `|S_t|` decae más rápido
de lo que crece `t^p`) y cuesta un factor `1+o(1)` en `k t₀^p`; el tope `M > ½` se trata como en §3(iii).
(Verificación numérica exacta de la cadena en `P_F1(k)`, tabla §3.3.)

**Cota inferior que lo iguala.** Torre homogénea `Q[Q[…[Q]]]` de profundidad `d` sobre un grafo de Ramsey
`Q` de orden `m` con `α(Q) = ω(Q) = h ≈ 2 log₂ m` (Erdős 1947): `n = m^d`, `α = ω = h^d`, `s = m`, luego
`ln n/ln(αω) = ln m/(2 ln h) = (½ − o(1)) ln s/ln ln s`. Es la construcción `T[T^c]` del survey de
Chudnovsky (§5.1) iterada. ⟹ el exponente óptimo `p*(s)` del enunciado «`n ≤ (αω)^{p*(s)}` para todo G de
ancho modular `≤ s`» cumple **`p*(s) = (½+o(1)) ln s/ln ln s`**. Nota: el factor 2 entre F2 y esto NO es
la brecha de Ramsey (`2^{h/2}` vs `4^h` sólo mueven el `o(1)`): es el `αω = h²` de la torre contra la
pérdida de usar `a_i ≥ x_i` en vez de `a_i b_i > t`.

### 4.3 Exponente exacto para `s` chico: evidencia de `(log₂ s)/2`

- Cota superior rigurosa general: `n ≤ (αω)^p` para todo `p ≥ 1` tal que, para cada primo `Q` de orden
  `≤ s`, `M_p(Q) := max{Σ(a_ib_i)^p : a ∈ QSTAB(Q̄), b ∈ QSTAB(Q)} ≤ 1` (misma inducción de C1; C1 es la
  relajación por pares de este problema). `QSTAB(Q)` = `{b ≥ 0 : Σ_C b ≤ 1 ∀ clique C}`.
- `F1_polytope.jl` estima `M_p(Q)` por búsqueda local con reinicios (cota **inferior** del máximo) en todas
  las clases de primos `k ≤ 7` (1, 4, 26, 260 clases, deduplicadas por un invariante, no por forma canónica):
  **`M_{log₄ k}(Q) ≤ 1,00000` en las 291 clases**, con igualdad en `P4`, `C5` (perfil uniforme) y en perfiles
  degenerados `x = (1,0,…)`. El `p*` estimado máximo es `1,161 = log₄ 5` (`C5`), luego `1,131` (k=6),
  `1,119` (k=7) — todos ≪ `log₂ k`.
- Para `Q` **perfecto** el máximo es exactamente 1 con `p = 1`: `QSTAB = STAB` en `Q` y `Q̄`, y
  `Σ a_ib_i = Σ λ_C μ_I |C ∩ I| ≤ 1`. Es el teorema de sustitución de Lovász visto desde acá.
- Junto con `r|primo ≤ ½` en los 5,4 M de grafos del §2: **conjetura `n ≤ (αω)^{(log₂ s)/2}` para
  `s ≥ 4`**, ajustada en las torres de `C5` (`n = 5^t`, `αω = 4^t`). Abierta; no la necesita ninguna rama.

## 5. Antecedentes en FUENTE

### 5.1 Alon–Pach–Solymosi 2001 (Combinatorica 21, 155–170; PDF de Alon, `F1_lit/APS2001_aps4.txt`)
- **Thm 1.1** (textual): «If H, F₁, …, F_k have the Erdős–Hajnal property, then so does H(F₁,…,F_k)».
- **Thm 2.1 y su prueba (§2)**: el único cuantitativo es `δ < ε(F)/(ε(H) + kε(F))`, **en la dirección
  H-free** (si G es H(F)-free entonces hom(G) ≥ n^{ε(H)δ}). Nguyen, *ehnotes.pdf* (Princeton, 2024,
  `F1_lit/nguyen_ehnotes.txt`), lo reescribe con `f = max(α,ω)`: `k(H) = k₁h₁ + k₂`.
- ⟹ **No es la cota de C1** (que es sobre G construido por sustitución, no sobre G que evita H). Gyárfás
  [G97] + Seinsche [Se74] para cografos (`n ≤ αω`) es el único antecedente directo que APS cita.
- Survey de Chudnovsky (JGT 2014, `F1_lit/chudnovsky_EHsurvey.txt`), Thm 2.2 = APS; y la construcción tras
  el Thm 2.3: «Take a triangle-free graph T with m vertices and no stable set of size larger than
  √m log m (Kim). Let G be obtained from T by substituting a copy of T^c for every vertex of T. Then
  |V(G)| = m², and […] no clique or stable set of size larger than 2√m log m». Es la torre de §4 a
  profundidad 2 (ancho modular `m`, `αω ≈ 4 m log² m`, `n = m²`).

### 5.2 Chudnovsky–Penev–Scott–Trotignon 2013 (JCTB 103, 567–586; ar5iv 1302.1145, leído)
- **Thm 2.2** (textual): «Let 𝒢 be a class of graphs, χ-bounded by a non-decreasing function f. Then the
  class 𝒢* is χ-bounded by the function g(k) = f(k)^k.» (𝒢* = clausura por sustitución.)
- **Thm 2.3**: polinomial ⟹ polinomial; en la prueba, `f(x) = x^A` da `g(x) = x^{3A+11}`.
- **Lema 2.1**: `χ(G) ≤ f(ω(G))^{d(G)+1}`, `d` = profundidad de sustitución.
- Aplicado a `𝒢 = {grafos de orden ≤ s}` (χ-acotada por `f(x) = x^{log₂ s}`: para `ω ≥ 2`,
  `ω^{log₂ s} ≥ s ≥ χ`): **`χ ≤ ω^{3 log₂ s + 11}` en ancho modular `≤ s`** ⟹ `n ≤ αχ ≤ αω^{3log₂ s+11}`.
  ⟹ la forma cualitativa (hom ≥ n^{c/log s}) **ya se sigue de lo publicado**, con exponente peor y asimétrico
  en `α, ω`. La desigualdad `n ≤ (αω)^{log₂ s}` como tal **no la encontré**; la de §4 tampoco.
- Chudnovsky–Oum 2018 (arXiv 1804.11008, Discrete Math 341): clases sin un vertex-minor fijo tienen la
  propiedad EH **fuerte**; no enuncia ancho modular. Bonamy–Pilipczuk (clique-width polinomialmente
  χ-acotada) idem, exponente peor.

### 5.3 Extensión prima (pedido de COORD/F3)
- **Brignall–Ruškuc–Vatter 2011** (Mathematika 57, 193–214; arXiv 0911.4378, abstract leído): toda
  estructura de tamaño `n` de la clase se mete en una «simple» agregando `≤ f(n)` elementos; para grafos
  **`f(n) = ⌈log₂(n+1)⌉`**, y «in each case these bounds are best possible».
- ★ **Boussaïri–Ille, *Determination of the prime bound of a graph*** (arXiv 1301.1157, texto completo
  leído, `F1_lit/BoussairiIlle_1301.1157.txt`), con `ω_M(G)` / `α_M(G)` = mayor módulo que es clique /
  estable (incluye `V(G)`), `p(G)` = mínimo de vértices a agregar para que G sea inducido de un primo:
  - **Thm 1** (= BRV Thm 3.2): `p(G) ≤ ⌈log₂(|V(G)|+1)⌉`.
  - **Lema 1**: `p(G) ≥ ⌈log₂ max(α_M, ω_M)⌉` si `max ≥ 2`. **Thm 2**: `p(G) ≤ ⌈log₂(max(α_M,ω_M)+1)⌉`.
  - **Thm 3**: si `max(α_M,ω_M) = 2^k`, `p(G) = k+1` sii `G` o `Ḡ` tiene `2^k` vértices aislados; si no, `k`.
  - **Prop. 8**: «`p(G) = 1` for every non prime graph G such that |V(G)| ≥ 4 and `α_M(G) = ω_M(G) = 1`»
    (= sin gemelos verdaderos ni falsos).
  - **Verificado con instrumento propio** (`F1_prime_bound.jl`, `prime_bound.log`): todos los grafos
    etiquetados `n ≤ 6` no primos (52 + 832 + 21.968), búsqueda exhaustiva de extensiones por 1 y 2 vértices:
    **0 discrepancias** con la fórmula (a n = 6: 18.984 con `p = 1`, 2.940 con `p = 2`, 44 con `p ≥ 3`, todos
    predichos). ⚠ Mi primera versión excluía `V(G)` de los módulos y fallaba en `K_n`/`K̄_n`: `α_M` cuenta el
    módulo trivial `V(G)`.
- **Respuesta a COORD («¿el +O(log n) es ajustado?»):** el `⌈log₂(n+1)⌉` de BRV es ajustado **sólo** para
  grafos con un módulo clique/estable de tamaño `n^{Ω(1)}` (`K_n`, `K̄_n`). En general
  `p(G) = ⌈log₂ max(α_M,ω_M)⌉ (+1)`. Bajo **F chico**, `max(α_M, ω_M) ≤ max(α, ω) ≤ F ≤ K log₂ n` ⟹
  **`p(G) ≤ ⌈log₂(K log₂ n)⌉ + 1 = O(log log n)`**, y **`p(G) = 1` si G es twin-free**. ⟹ el gadget `W` de
  F3 con `|W| = O(log n)` es más de lo necesario: la contabilidad pasa a `F(G') ≤ B_G(k) + k` con
  `k = O(log log n)`, y a **`F(G') ≤ B_G(1) + 1`** en twin-free (`B_G(1)` = mayor inducido con grados en
  `{d, d+1}`). El endgame sigue siendo spread (Q de paper A), pero con spread `O(log log n)`, no `log n`.
  ⚠ No chequeé que la extensión de 1 vértice de la Prop. 8 pueda elegirse con vecindad controlada (F3 lo
  necesita para acotar `B_G`); la existencia sí.

### 5.4 Schmerl–Trotter 1993 (Discrete Math 113, 191–205)
PDF de Trotter escaneado sin capa de texto; ScienceDirect/zbMATH devuelven 403. Del **abstract indexado**
(leído vía buscador, no del cuerpo): clasificación de los críticamente indescomponibles (ninguno de orden
impar; uno de orden 4; dos por cada orden par ≥ 6 en grafos/posets; tres por cada orden impar ≥ 5 en
torneos) y «every indecomposable structure of order n+2 (n ≥ 5) [has an indecomposable induced
substructure of order n]» — el corchete es la parte truncada en el índice; Boussaïri–Ille lo citan igual.
Etiqueta: **Leído parcial (abstract)**. No lo usa ninguna rama viva.

### 5.5 «¿Todo G con hom chico contiene un primo inducido de tamaño `n^{1/2−o(1)}`?»
No lo encontré (búsquedas: modular decomposition + Ramsey graphs, prime induced subgraph, pure pairs,
Fox–Sudakov, Chudnovsky–Kim–Oum–Seymour *Unavoidable induced subgraphs in large graphs with no homogeneous
sets* (JCTB 2016) — este último es sobre QUÉ primos aparecen en primos grandes, no sobre tamaño del primo
inducido en un grafo general). Lo que sí está publicado y lo implica cualitativamente es §5.2 (hom
polinomial en ancho modular acotado, por contrapositivo: hom ≤ K log n ⟹ ancho modular `≥ n^{Ω(1/log log n)}`
con la cota de CPST). La forma **`n^{1−o(1)}`** de §4 parece nueva. Etiqueta: **novedad no refutada por
búsqueda** (no es prueba de novedad).

### 5.6 Pedido de F3: KSW 2011
Krivelevich–Sudakov–Wormald, *Regular induced subgraphs of a random graph*, RSA 38 (2011), arXiv:0808.2023,
abstract leído por mí: «with high probability a largest induced regular subgraph of G(n,1/2) has about
n^{2/3} vertices». No da cotas para grafos generales. Consistente con lo que F3 usa.

## 6. Qué cambia para las otras ramas

- **F2**: tu reducción pasa; con §4 el cociente es `n^{1−o(1)}`, y la constante de `F(Q)/log|Q|` es
  `(1+o(1))K`, no `(2+o(1))K`. Si querés gatearlo: es el Lema de §4 + la tabla `P_F1`.
- **F3**: Boussaïri–Ille te deja la extensión prima en **1 vértice** (twin-free) u `O(log log n)`; el costo
  en F es `B_G(1)+1`. Y el Q de §4 ya tiene `n^{1−o(1)}` vértices sin gadget alguno.
- **F4/F5**: trabajen con `|Q| ≥ n^{1−o(1)}`. Predicción para F5: en extremales con F chico y sin gemelos,
  `|Q_max| = n` o `n − O(1)`.

## 7. Entierros y abiertos

- ⛔ Mejorar el exponente de C1 a una constante independiente de `s`: **imposible** (torre de Ramsey, §4).
- ⛔ Exponente «por cociente» `log|Q|/log(α_Qω_Q)`: **refutado** (n = 7).
- Abierto: `n ≤ (αω)^{(log₂ s)/2}` exacto (§4.3), evidencia n ≤ 12 y politopos k ≤ 7.
- Abierto: gate independiente del Lema de §4 (asintótica de la cola; la cadena numérica `P_F1` lo respalda).
