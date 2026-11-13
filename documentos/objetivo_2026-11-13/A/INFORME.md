# Camino A — `F ≤ m^{2/3+o(1)}` en grafos aleatorios de spread ≤ 2 con grados prescritos

**Procedencia:** frente A de la ola 1 del objetivo del 13/11 (Claude Code, Opus 5.5), 13/11/2026.
Fuente obligatoria: `../OBJETIVO.md` §3.1. **Sin gate.** Las pruebas de §3 son de una sesión: su
etiqueta es **«prueba candidata sin gate»** y no sube hasta el gate de otro frente (M4, ola 4).
Las lecturas de PDF (§1) se pueden reproducir con `codigo/objetivo_2026-11-13/A/verifica_citas.py`.
**#82 sigue abierto.** Este resultado no acerca la cota inferior de #82: fija el techo de lo que
puede valer en Q (OBJETIVO §3.1, «Alcance declarado»).

Sin cómputo: no se midió nada. El único programa es un chequeo de texto de las citas (§6).

---

## 0. Resumen

1. **La ruta de tres factores, como estaba planteada, tiene un hueco de literatura** (A0, H-3F). El
   factor bipartito `S × T`, con `|S| = k = m^α` y `0 < α < 1`, es una matriz 0-1 **densa y
   desbalanceada**. CGM 2008 (p. 2) y Greenhill–McKay 2009 (p. 4) piden lados comparables
   (`n = o(m^{1+ε})`). Isaev–McKay 2018 (p. 43) pide los dos lados lineales. Liebenau–Wormald (p. 3) pide
   densidad `< μ₀`, y GMW 2006 trata el caso ralo. Ninguno cubre la banda `m^{2/3} ≤ k ≤ m^{0,9}`.
2. **No hace falta.** Para el primer momento basta precisión `e^{O(k)}`, no `1 + o(1)`. Eso permite
   reemplazar la enumeración bipartita por dos lemas elementales sobre una matriz de **columnas
   independientes**: una cota puntual (A3) y una cota inferior de ventana con timón (A4). Las otras dos
   enumeraciones (interna en `S` y de `T`) sí están en rango: McKay–Wormald 1990, en la forma de McKay
   2011 Thm 3 (p. 4).
3. **Teorema A** (prueba candidata sin gate). Sea `G` uniforme con secuencia de spread ≤ 2, no
   constante, y densidad `q ∈ [q₀, 1−q₀]`. Para todo `δ > 0`, con probabilidad `1 − o(1)`, `G` no tiene
   inducidos regulares de orden `≥ m^{2/3+δ}`. Es la forma **fuerte** que el OBJETIVO esperaba («como
   KSW»). Cubre **todo** `k ∈ [m^{2/3+δ}, m]`, que era el grave G1 de GA sobre (LOC):
   - el régimen medio con A3–A5;
   - los `r` extremos con A6;
   - `k ≥ (1−κ)m`, por el conjunto borrado `T`, con A7. Ahí basta McKay–Wormald.
4. **Corolarios.** (A-h₁) Con secuencia de spread 2 **balanceada**, `h₁ ≤ m^{2/3+o(1)}` con alta
   probabilidad: es P9 corregido, ya no condicional a (LOC). El balance es necesario por el testigo B1
   de GA. (A-rm) «Regular menos matching» en el modelo emparejado (`M` fijo, o `(R, M)` uniforme).
5. **No cubierto.** `rm1` tal como lo generó G (`M` elegido dentro de `R` por un algoritmo, tamaño no
   fijo). Densidad `q → 0`. `k < m^{2/3}`. Que las instancias sean primas. Ver §4.

---

## 1. Tabla de rangos, leída del PDF

Todas las páginas son del PDF de arXiv (coinciden con la numeración impresa) y salvo indicación están
verificadas por `verifica_citas.py`. Los PDF están en `pdf/`, salvo McKay 2011, que ya estaba en
`paper/publicados/`.

### A0 — Tabla teorema / rango / error [Lectura]

| Fuente | Objeto | Rango (textual) | Error | Pág. |
|---|---|---|---|---|
| McKay–Wormald 1990 (EJC 11), **según McKay 2011** | grafos con grados `𝐝` (`X = 0`) | el de McKay 2011 Thm 3 con `X = 0` | `√2·Ĝ(𝐝,0)·exp(¼ − R²/(16A²n⁴) + o(1))` | McKay 2011 p. 4 |
| **McKay 2011, Thm 3** (arXiv:1002.3018) | grafos con grados `𝐝` disjuntos de un grafo prohibido `X` | `a + b < ½`, `ε = ε(a,b)`; `d_j − d, x_j = O(n^{1/2+ε})`; `X = O(n^{1+2ε})`; `min{d, n−d−1} ≥ n/(3a log n)` | `√2·Ĝ(𝐝,X)·exp(¼ − R²/(16A²n⁴) + λX₂/((1−λ)n²) − D/(2An²) + O(n^{−b}))` | p. 4 (notación `λ = d/(n−1)`, `A = ½λ(1−λ)`, `δ_j = d_j − d + λx_j`: p. 2) |
| McKay 2011, Thm 7 | inducido prescrito | además `m = O(n^{1/2+ε})` | — | p. 7 (ya gateado por GA) |
| **Canfield–Greenhill–McKay 2008, Thm 1** (math/0606496) | matrices 0-1 `m × n` densas, sumas de línea dadas | `|s_j − s| = O(n^{1/2+ε})`, `|t_k − t| = O(m^{1/2+ε})`; **`n = o(A²m^{1+ε})`, `m = o(A²n^{1+ε})`**; `(1−2λ)²/(8A)·(1 + 5m/6n + 5n/6m) ≤ a log n`, `a + b < ½`, «ε small enough» | `exp(−½(1 − R/2Amn)(1 − C/2Amn) + O(n^{−b}))` | pp. 2–3 |
| Greenhill–McKay–Wang 2006 (JCTA), **citado** por CGM | matrices ralas | `max s_j · max t_k = o((λmn)^{2/3})` | o(1) | CGM p. 2; LW-bip p. 4. **PDF no leído** |
| Greenhill–McKay 2009, Thm 2.1 (math/0701600) | bipartitos densos con `H` prohibido/forzado | `n = o(m^{1+ε})`, `m = o(n^{1+ε})`, `X = O(n^{1+2ε})` | `O(n^{−b})` | p. 4 |
| **Isaev–McKay 2018, Thm 5.2** (1604.08305) | grafos con grados `δ`-tame, `H` prohibido/forzado | `s_max ≤ c₁n^{1/6}`, `S₂ ≤ c₂n`; tame si `α(n−1) < d_j < β(n−1)`, `(α+β)² < 4α` (Lema 5.1) | `|K| ≤ e^{c(1+s_max³)n^{−1/2+ε}} − 1` | pp. 38–39 |
| Isaev–McKay 2018, Thm 5.8 | bipartitos | **`δ`-bitame: `n₁, n₂ ≥ δn`** | ídem | pp. 43–44 |
| Liebenau–Wormald, Thm 1.4 (1702.08373) | grafos | **`μ ≤ μ₀`** (densidad chica), `(log n)^K/n = o(μ)`, `|d_i − d| ≤ d^α`, `½ < α < 3/5` | `O(log²n/√n + d^{5α−3})` | p. 5 |
| Liebenau–Wormald, Thm 1.1 (2006.15797) | bipartitos | **`m/(nℓ) < μ₀`** (densidad chica); lados desiguales permitidos (`ℓ log^K n + n log^K ℓ = o(m)`) | `O(log²ℓ/√ℓ + log²n/√n + …)` | p. 3 |
| Barvinok–Hartigan 2013, Thm 1.4 (1003.0356) | grafos con grados `δ`-tame | tame: `δ ≤ ζ_{jk} ≤ 1−δ` (p. 2) | error relativo `→ 0` | pp. 2–3 |
| McKay–Wormald 1990, **PDF propio** | — | **no obtenido** (el sitio de McKay no respondió dos veces) | — | — |

**Lectura (Lectura, sin gate).** En densidad constante `q`, las enumeraciones **de grafos** cubren lo
que hace falta:
- grafos casi regulares en `k` vértices y en `n' = m − k` vértices, con cualquier `k → ∞` y `n' → ∞`
  (McKay 2011 Thm 3, `X = 0` o un matching);
- secuencias `δ`-tame con desvíos lineales (Isaev–McKay 5.2, Barvinok–Hartigan 1.4).

El **bipartito denso desbalanceado** no lo cubre nadie:
- CGM y Greenhill–McKay piden `k ≥ (m−k)^{1/(1+ε)}` con `ε` «suficientemente chico»;
- Isaev–McKay pide los dos lados lineales;
- Liebenau–Wormald (bipartito) pide densidad `< μ₀`, y la densidad ½ queda afuera también por
  complemento;
- GMW es ralo.

### Hueco H-3F [Hueco]

Enumeración asintótica (o con error `e^{o(k ln k)}`) de matrices 0-1 de `k × (m−k)` con `k = m^α`,
`0 < α < 1`, densidad en `[q₀, 1−q₀]` y sumas de línea con spread acotado en las filas. Ninguna fuente
leída la cubre. **El Teorema A no la usa** (§2, Observación 1). El hueco queda nombrado por si otra
ruta la necesita: por ejemplo, el segundo momento de KSW en este modelo.

Una corrección menor de lectura (§5.7): `vara_8b_cita_2026-08-26.md` atribuye a Liebenau–Wormald
Thm 1.4 la extensión «hasta `q ∈ [polylog k, k − polylog k]`». Ese teorema pide `μ ≤ μ₀` (p. 5). El
rango completo sale de **LW + MW juntos**. No cambia nada del 8b, porque su rebanada es densa.

---

## 2. Marco

`m` vértices; secuencia `𝐝 = (d_v)`; `spr(𝐝) = max d − min d ≤ 2`; `q := d̄/(m−1) ∈ [q₀, 1−q₀]` con
`q₀ ∈ (0, ½]` fijo. `G` es uniforme sobre `𝒢(𝐝)`. Para `S ⊆ V` con `|S| = k`, escribimos `T = V ∖ S` y
`n' = m − k`. `P_q` es la medida producto: cada par es arista con probabilidad `q`, de manera
independiente. Para `e ∈ ℤ^S`, `A_{S,e} := {deg_{G[S]}(v) = e_v ∀ v ∈ S}`. «`G[S]` regular» es
`⋃_r A_{S, r·1}` y «`spr(G[S]) ≤ 1`» es `⋃_{r, σ ∈ {0,1}^S} A_{S, r·1+σ}`. Tomamos `κ := q₀/4`.

### A1 — Identidad de la partición [Probado, elemental]

Para todo `G ∈ 𝒢(𝐝)`: `deg_{G[S]}(v) = e_v ⟺ deg_T(v) = d_v − e_v`. Luego
`A_{S,e} = {∀ v ∈ S: deg_T(v) = d_v − e_v}`, una condición sólo sobre las aristas de `S × T`.
(Es la observación de OBJETIVO §3.2, ahí con `R` regular.) ∎

### A2 — Representación producto [Probado, elemental]

Notación:
- `B` es la matriz de `S × T`;
- `b_x = deg_S(x)` (`x ∈ T`) son sus sumas de columna;
- `ρ_v = deg_T(v)` (`v ∈ S`) son sus sumas de fila;
- `P_k` es la ley de `G(k, q)` sobre `S`;
- `P(b) = Π_x P(Bin(k,q) = b_x)`;
- `g(b) := P_{G(n',q)}(deg = 𝐝_T − b)`.

Entonces

    P_unif(A_{S,e}) = P_k(deg = e) · Σ_b P(b) g(b) P(ρ = 𝐝_S − e | b)
                      ─────────────────────────────────────────────────
                         Σ_b P(b) g(b) E[ P_k(deg = 𝐝_S − ρ) | b ]

donde, dado `b`, las columnas de `B` son **independientes** y la columna `x` es un `b_x`-subconjunto
uniforme de `S`.

*Prueba.* `P_q(·|D) = P_unif` con `D = {deg = 𝐝}`, porque todo grafo de `𝒢(𝐝)` tiene peso
`q^E(1−q)^{C(m,2)−E}`. Escribimos `D = D_T ∩ D_S` con `D_T = {deg(x) = d_x ∀ x ∈ T}`. Las aristas
internas de `S` son independientes de las de `S × T` y `T × T`, y `D_T` sólo mira estas últimas. En
`A_{S,e}`, `D_S ⟺ ρ = 𝐝_S − e`. Luego `P_q(A ∩ D) = P_k(deg = e)·P_q(ρ = 𝐝_S − e, D_T)` y
`P_q(D) = E[1_{D_T} P_k(deg = 𝐝_S − ρ)]`. Dado `b`, `D_T` es el evento «`G[T]` tiene grados `𝐝_T − b`»,
de probabilidad `g(b)` e independiente de `B`. Una columna de Bernoulli(`q`) condicionada a su suma es
uniforme. ∎

### Observación 1 — Por qué no hace falta el factor bipartito [Lectura]

En A2 la matriz `B` sólo aparece a través de la **razón** entre la probabilidad puntual
`P(ρ = s | b)` y la masa de una ventana `P(ρ ∈ s + W | b)`. Para el primer momento basta controlar esa
razón a menos de `e^{O(k)}`. Con columnas independientes, eso sale de exponer fila por fila (A3, A4),
sin enumerar matrices. La enumeración exacta (CGM) daría `1 + o(1)`, y no se usa. Las dos
enumeraciones que sí se usan son de **grafos**: `P_k` en `S` y `g` en `T`, las dos en el rango de
McKay 2011 Thm 3.

---

## 3. Lemas y teorema

Constantes: `C_BE ≤ 0,56` (Berry–Esseen para sumandos independientes no idénticos, Shevtsova 2010,
**de memoria**; cualquier constante absoluta sirve). Hoeffding 1963 Thm 4 (muestreo sin reposición,
mismas colas que con reposición; **de memoria**, enunciado estándar). Los `C, c` cambian de línea en
línea y dependen sólo de `q₀` y de `δ`.

### A3 — Lema de filas: cota puntual [Prueba candidata sin gate]

*Enunciado.* Sea `B` una matriz `k × N` cuyas columnas son independientes, la `x` uniforme entre los
`b_x`-subconjuntos de las filas. Sea `θ ∈ (0, ½)`, y llamemos a `b` **`θ`-buena** si al menos `N/2`
columnas tienen `b_x ∈ [θk, (1−θ)k]`. Para `δ ∈ (0, ½)` y `b` `θ`-buena, para todo `s ∈ ℤ^k`:

    P(ρ = s) ≤ (C_θ/√N)^{⌊(1−δ)k⌋} + k·exp(−N(θ²δk/8 − 2)).

*Prueba.* Se exponen las filas en orden.
1. Dadas las primeras `i−1` filas, las entradas de la fila `i` son Bernoulli(`π_x`) independientes,
   con `π_x = h_x/r_i`. Acá `r_i = k−i+1` y `h_x` es el número de unos de la columna `x` que quedan
   en las últimas `r_i` filas. La columna es uniforme dado su prefijo.
2. Luego `ρ_i` es una Poisson-binomial con varianza `V_i = Σ π_x(1−π_x)`. Por Berry–Esseen,
   `P(ρ_i = t | F_{i−1}) ≤ (1/√(2π) + 2C_BE)/√V_i`, porque `E|Y−π|³ ≤ π(1−π)`.
3. Para una columna con `b_x ∈ [θk, (1−θ)k]`, `h_x` es hipergeométrica con media `b_x r_i/k`. Por
   Hoeffding, `P(π_x ∉ [θ/2, 1−θ/2]) ≤ 2e^{−θ²r_i/2}`.
4. Con `r_i ≥ δk` y columnas independientes, la probabilidad de que menos de `N/4` columnas
   cumplan `π_x ∈ [θ/2, 1−θ/2]` es a lo sumo `2^N(2e^{−θ²δk/2})^{N/4}`. Fuera de ese evento,
   `V_i ≥ θN/16`.
5. Sea `𝒢` la intersección de esos eventos sobre `i ≤ (1−δ)k`. Por la propiedad de torre,
   `P(ρ_{≤L} = s_{≤L}, 𝒢) ≤ (C/√(θN))^L` con `L = ⌊(1−δ)k⌋`, porque `{V_i ≥ θN/16}` es
   `F_{i−1}`-medible. Además `P(𝒢ᶜ) ≤ k·2^N·(2e^{−θ²δk/2})^{N/4}`. ∎

### A4 — Lema de ventana con timón: cota inferior [Prueba candidata sin gate]

*Enunciado.* Las mismas columnas independientes, ahora con `b` **arbitrario**. Sea `c ∈ ℤ^k` con
`Σ_v c_v = Σ_x b_x` y `max c − min c ≤ 3`. Entonces, para `k ≥ k₀` (absoluto),

    P(|ρ_v − c_v| ≤ 5√k  ∀ v) ≥ (0,12 · min(1, √(k/N)))^{k}.

*Prueba.* Notación:
- `μ_i = (Σb − Σ_{j<i} ρ_j)/r_i` es la media condicional de `ρ_i`, y `V_i ≤ N/4`;
- `E_{i−1} := −Σ_{j<i}(ρ_j − c_j)`. Como `Σb = Σc`, vale `μ_i = c̄_{≥i} + F_{i−1}` con
  `F_{i−1} := E_{i−1}/r_i`;
- `ξ_i := ρ_i − μ_i` y `γ_i := c̄_{≥i} − c_i`, con `|γ_i| ≤ 3`.

Recurrencia exacta, para `i ≤ k−1`: `F_i = F_{i−1} − (γ_i + ξ_i)/r_{i+1}`.

En cada paso se elige un intervalo `J_i ∋ μ_i`, `F_{i−1}`-medible:

- **`V_i < V₀ = 400`:** `J_i = [μ_i ± k^{1/4}]`. Por Chebyshev, `P ≥ 1 − V₀/√k ≥ ½`.
- **`V_i ≥ V₀` y `|F_{i−1}| ≤ √k`:** `J_i = [μ_i ± √k]`.
- **`V_i ≥ V₀` y `F_{i−1} > √k`** (timón): `J_i = [μ_i, μ_i + √k]`. Simétrico si `F_{i−1} < −√k`.

Por Berry–Esseen, `P(μ ≤ X ≤ μ+√k) ≥ Φ(√(k/V)) − ½ − 2C_BE/√V`:
- si `V ≤ k`, esto es `≥ 0,341 − 0,056 ≥ 0,28`;
- si `V > k`, es `≥ √(k/V)(0,24 − 1,12/√k) ≥ 0,12√(k/V)` para `k ≥ 88`.

Así `P(ρ_i ∈ J_i | F_{i−1}) ≥ 0,12·min(1, √(k/N))` en todos los casos.

Invariante (inducción sobre la recurrencia):

    |F_i| ≤ 2√k + 3 + (k^{1/4}+3)(1 + ln k) ≤ 3√k.

- Un paso bilateral deja `|F_i| ≤ √k + (√k+3)/r_{i+1}`.
- El timón deja `|F_i| ≤ max(|F_{i−1}|, 3) + 3/r_{i+1}`.
- Un paso de varianza chica suma a lo sumo `(k^{1/4}+3)/r_{i+1}`.

Por lo tanto `|ρ_i − c_i| ≤ |F_{i−1}| + 3 + √k ≤ 5√k`. La última fila está determinada
(`ρ_k = μ_k`) y cumple `|ρ_k − c_k| ≤ 3√k + 3`. El producto de las `k − 1` probabilidades da la cota. ∎

### A5 — Lema (LOC-reg), régimen medio [Prueba candidata sin gate]

*Enunciado.* Dados `q₀`, `δ ∈ (0, 1/10)`, existen `η = η(q₀) > 0`, `C` y `m₀` tales que, para
`m ≥ m₀`:
- todo `k ∈ [m^{0,6}, (1−κ)m]`;
- todo `S` con `|S| = k`;
- todo `e ∈ ℤ^S` con valores en `{r, r+1}` y `|r/(k−1) − q| ≤ η`

cumplen

    P_unif(A_{S,e}) ≤ exp( C k − (k/2) ln k + (δk/2) ln m ).

*Prueba.* Se parte de A2 con `s := 𝐝_S − e`.

1. **Rebanada.** El numerador sólo tiene `b` con `Σb = Σs`. El denominador se acota por abajo
   restringido a la misma rebanada.
2. **Ventana interna.** Para `ρ` con `|ρ_v − s_v| ≤ 5√k` y `Σρ = Σs`, la secuencia `e' = 𝐝_S − ρ`
   tiene la misma suma que `e` y desvíos `≤ 5√k + 1`. Por McKay 2011 Thm 3 (`X = 0`, en `k`
   vértices), `P_k(deg = e')/P_k(deg = e) ≥ e^{−Ck}`. Los cocientes de binomiales tienen término
   lineal `Σ_v w_v·log((1−λ)/λ) = 0`, porque `Σw = 0` (el mecanismo de `vara_8b_cita` §2), y
   cuadrático `O(k)`. El factor `exp(−R²/(16A²k⁴))` es `e^{−O(1)}` porque `R ≤ 36k²`.
3. **Cociente.** Con A4 (`c = s`, spread ≤ 3), el cociente queda
   `≤ e^{Ck} max_{b buena} P(ρ = s|b) / (0,12 min(1,√(k/n')))^k + e^{Ck}·(parte mala)`. Con A3
   (`θ = q₀/2`, `N = n' ≥ κm`), el primer término es `≤ e^{Ck}·m^{δk/2}·min(k, n')^{−k/2}`, y como
   `n' ≥ κm ≥ κk`, eso es `≤ e^{C'k} k^{−k/2} m^{δk/2}`.
4. **Parte mala.** Hay que comparar `Σ_{rebanada, mala} P(b)g(b)` contra
   `Σ_{rebanada} P(b)g(b)` (con `g ≤ 1`).
   - Bajo `P(b)`, `P(b mala) ≤ exp(−n'(q₀²k/4 − 2))` (Hoeffding por columna).
   - La rebanada tiene `P ≥ exp(−Cη²k³/n' − C ln m)`, por la cota inferior puntual de
     `Bin(kn', q)` a desvío `≤ ηk²`.
   - Condicionado a la rebanada, el tiltado exponencial (densidad `q_s = Σs/(kn')`) hace típicas
     todas las columnas: `|b_x − q_s k| ≤ k^{1/2+ε'}` con probabilidad `≥ ½`.
   - En esas `b`, McKay 2011 Thm 3 en `T` (`n'` vértices, desvíos `≤ k^{1/2+ε'} ≤ n'^{1/2+ε}`) da
     `g(b) ≥ exp(−(n'/2) ln n' − Cn' − Ck^{1+2ε'} − Cη²k⁴/n'²)`.
   - Como `q₀²kn'/4 ≫ (n'/2) ln n' + Cη²k²/κ + k ln m`, la parte mala es `≤ e^{−k ln m}` para `η`
     chico y `k ≥ m^{0,6}`. ∎

### A6 — `r` extremos [Prueba candidata sin gate]

*Enunciado.* Si `k ≥ 4/η` y `|r/(k−1) − q| > η`, entonces

    P_unif(spr(G[S]) ≤ 1 con grados en {r, r+1}) ≤ exp(−η²k(k−1)/4 + (m/2) ln m + Cm).

*Prueba.* El evento implica `|e(G[S])/C(k,2) − q| ≥ η/2`. Vale
`P_unif(E) ≤ P_q(E)/P_q(D)`. Por Hoeffding, `P_q(E) ≤ 2e^{−η²C(k,2)/2} = 2e^{−η²k(k−1)/4}`. Por McKay 2011 Thm 3
(`X = 0`, `R ≤ 4m`), `P_q(D) = √2e^{1/4+o(1)} Π_v P(Bin(m−1,q) = d_v) ≥ exp(−(m/2) ln m − Cm)`. ∎

### A7 — `T` chico, por comparación con el producto [Prueba candidata sin gate]

*Enunciado.* Para `t := m − k ∈ [1, κm]`, todo `S` con `|S| = k` y todo `e ∈ {r, r+1}^S`:

    P_unif(A_{S,e}) ≤ e^{C(1+t)} · m^{t/2} · Π_{v∈S} P(Bin(t,q) = d_v − e_v).

*Prueba.* Se usan tres cotas.
1. Las aristas de `S` y de `S × T` son conjuntos disjuntos. Si se olvida `D_T`,
   `P_q(A ∩ D) ≤ P_k(deg = e) · Π_v P(Bin(t,q) = d_v − e_v)`.
2. Por McKay 2011 Thm 3 en `k` vértices, `P_k(deg = e) ≤ e^{C} Π_v P(Bin(k−1, λ_e) = e_v)`. Se
   usa el factor `e^{−C(k,2) KL(λ_e‖q)} ≤ 1`. Eso da
   `P_k(deg = e) ≤ e^{C}(2πλ_e(1−λ_e)(k−1))^{−k/2}`.
3. `P_q(D) ≥ e^{−C}(2πq(1−q)(m−1))^{−m/2}`.

Como `deg_T(v) ∈ [0, t]`, vale `|λ_e − q| ≤ (t+2)/(k−1)`. Entonces
`(q(1−q)/(λ_e(1−λ_e)))^{k/2} ≤ e^{C(1+t)}` y `((m−1)/(k−1))^{k/2} ≤ e^{t/2+1}`. Además
`λ_e ≥ q₀/2`, dentro del rango de Thm 3. ∎

### Teorema A — `F ≤ m^{2/3+δ}` [Prueba candidata sin gate]

*Enunciado.* Sean `q₀ ∈ (0, ½]` y `δ > 0` fijos. Sea `𝐝 = 𝐝(m)` una secuencia **no constante**, con
`spr(𝐝) ≤ 2` y `q ∈ [q₀, 1−q₀]`. Sea `G` uniforme en `𝒢(𝐝)`. Entonces

    E #{S : |S| ≥ m^{2/3+δ}, G[S] regular} → 0,

y en particular `F(G) < m^{2/3+δ}` con probabilidad `1 − o(1)`. Vale en particular para `ds1`
(`{d, d+1}`, mitad y mitad) y `ds2` (`{d, d+2}`) en su modelo uniforme.

*Prueba.* Unión sobre `k`, `S` y `r` (a lo sumo `m` valores).

- **`k = m`.** `G` no es regular, porque `𝐝` no es constante.
- **`t = m−k ∈ [1, κm]`.** A7 con `e = r·1`. Se usa
  `Π_v P(Bin(t,q) = ·) ≤ min(1−q₀, C₂/√t)^{m−t}`. La suma es
  `Σ_t (em/t)^t · m · e^{C(1+t)} m^{t/2} · min(1−q₀, C₂/√t)^{m−t}`:
  - con `t ≤ C'` es `≤ m^{O(1)}(1−q₀)^{m/2} → 0`;
  - con `t ∈ [C', m/ln²m]`, el exponente es `≤ 1,5 t ln m + O(t) − ((1−κ)m/2) ln(t/C₂²)`. Si
    `ln(C'/C₂²) ≥ 10`, eso es `≤ −m`;
  - con `t ∈ [m/ln²m, κm]`, es `≤ κm(½ ln m + O(ln ln m)) − ((1−κ)m/2)(ln m − O(ln ln m))`,
    negativo de orden `m ln m` porque `κ < ½`.
- **`k ∈ [m^{2/3+δ}, (1−κ)m]`.**
  - Para `|r/(k−1) − q| > η`, A6. La suma es `≤ Σ_k exp(k ln(em/k) + ln m − η²k(k−1)/4 + (m/2) ln m + Cm)
    → 0`, porque `k² ≥ m^{4/3+2δ}`.
  - Para el resto, A5 con el mismo `δ`. Escribiendo `k = m^α` con `α ≥ 2/3 + δ`, el exponente es
    `k(ln(em/k) − ½ ln k + (δ/2) ln m) + Ck + ln m = k((1 − 3α/2 + δ/2) ln m + C) + ln m
    ≤ −δk ln m + Ck + ln m`, que es sumable. ∎

**Observación 2 [Lectura].** A5 vale desde `k ≥ m^{0,6}`. El `2/3` sale **sólo** de la unión
`C(m,k)`, no de los lemas: la cota por conjunto es `k^{−(½−o(1))k}`, el exponente fuerte que pedía
(LOC). Por debajo de `m^{2/3}` el primer momento no muerde. El OBJETIVO esperaba ese orden «como KSW
en `G(n,½)`» (cita de memoria, sin leer acá).

### Corolario A-h₁ — `h₁` en spread 2 balanceado (P9 corregido) [Prueba candidata sin gate]

*Enunciado.* Con las hipótesis del Teorema A, `spr(𝐝) = 2` y cada valor extremo tomado por
`≥ θm` vértices (`θ > 0` fijo): con probabilidad `1 − o(1)`, `h₁(G) < m^{2/3+δ}`. En particular,
«todo host de spread 2 tiene `h₁ ≥ m/2`» es falso para `m` grande.

*Prueba.* La misma unión, ahora también sobre los patrones `σ ∈ {0,1}^S`.

- **Régimen medio.** El factor `2^k` se absorbe en `e^{Ck}` (A5 y A6 valen para cualquier `e` de
  spread ≤ 1).
- **`T` chico, `t ≥ C'`.** Se acota `Π_v P(Bin(t,q) ∈ {d_v−r−1, d_v−r}) ≤ (2C₂/√t)^k`.
- **`T` chico, `t < C'`.** Acá entra el balance. Los vértices de grado mínimo y los de grado máximo
  necesitan ventanas de `deg_T` **disjuntas**, `{a−1, a}` y `{a+1, a+2}`. Sus probabilidades suman
  `≤ 1`, así que el producto es `≤ 4^{−(θm−t)}`.
- **`k = m`.** `spr(G) = 2`.

El balance es necesario: el testigo B1 de GA (un vértice `d+2`, uno `d`) tiene `h₁ ≥ m−1` siempre. ∎

### Corolario A-rm — regular menos matching, modelo emparejado [Prueba candidata sin gate]

*Enunciado.* Sea `U ⊆ [m]` de tamaño par, `M` un matching perfecto **fijo** de `U`, y
`q = d/(m−1) ∈ [q₀, 1−q₀]`. Sea `G` uniforme entre los grafos con grado `d−1` en `U` y `d` fuera de
`U` que son disjuntos de `M`. Equivalentemente:
- `G = R − M` con `R` uniforme entre los `d`-regulares que contienen a `M`; o
- por simetría bajo `Sym(U)`, `(R, M)` uniforme entre los pares (`d`-regular, matching perfecto de
  `R[U]`), y `G = R − M`.

Entonces `F(G) < m^{2/3+δ}` con probabilidad `1 − o(1)`.

*Prueba.* La misma, con `P_q` reemplazada por el producto sobre los pares que no están en `M`, y
McKay 2011 Thm 3 con `X = M`, `M ∩ S` o `M ∩ T` (`x_j ≤ 1`, `X ≤ m/2`) en lugar de `X = 0`. Los
términos `λX₂/((1−λ)n²)` y `D/(2An²)` son `O(1/n)`, porque `|δ_j| ≤ 3`. En A3 y A4, la columna `x`
con pareja `M(x) ∈ S` es uniforme sobre `S ∖ {M(x)}`: sigue habiendo independencia, y `V_i` baja a lo
sumo `¼`. ∎

---

## 4. Qué no cubre (huecos nombrados)

- **`rm1` tal como lo generó G** [Hueco]. `R` por Havel–Hakimi más swaps, y `M` elegido dentro de
  `R[U]` sin tamaño fijo (GA M6). Con `R` uniforme y `M` uniforme entre los matchings de `R[U]`, la ley
  de `(R, M)` es la emparejada tilteada por `E[pm]/pm(R[U])`. Para transferir hace falta que
  `pm(R[U])` se concentre a factor `e^{o(m^{2/3} ln m)}`. Las cotas de Brégman y de van der Waerden
  sólo dan `e^{o(m)}`. Con `M` adversarial, la unión sobre `M` cuesta `e^{(m/4) ln m}`.
- **Densidad `q → 0`** (`d = o(m)`) [Hueco]. Cambia el rango de McKay 2011 Thm 3 (sale de
  `min{d, n−d−1} ≥ n/(3a log n)`) y de A3–A4. No se intentó.
- **`k < m^{2/3}`** [Abierto]. El primer momento no alcanza (Observación 2). Haría falta un segundo
  momento en el modelo de grados prescritos, y ahí sí podría volver H-3F.
- **«Prima»** [Abierto]. El OBJETIVO pide una familia prima. El Teorema A no prueba que `G` sea primo
  con alta probabilidad (las instancias medidas de G sí lo eran). La comparación por producto no
  alcanza para módulos de tamaño 2 o `m−2`.
- **Constantes.** No están explícitas (`m₀`, `C`, `η`). El teorema es asintótico. No dice nada de
  `m ≤ 64`, y no se midió (regla del OBJETIVO).

---

## 5. Correcciones documentales propuestas

Este frente no escribe fuera de `A/`. Lo que sigue es texto para que la coordinadora lo aplique en la
ola 4, después del gate. Si el gate tira la prueba, se aplican sólo §5.5–§5.7.

**5.1 — P/INFORME §5, P9 (cayó en GA, B1).** Reemplazar el enunciado por:
> **P9 (corregido 13/11, Camino A).** Si `𝐝` tiene spread 2, cada valor extremo en `≥ θm` vértices y
> `q ∈ [q₀,1−q₀]`, el grafo uniforme cumple `h₁ ≤ m^{2/3+o(1)}` w.h.p. *Prueba candidata sin gate*:
> `documentos/objetivo_2026-11-13/A/INFORME.md`, Corolario A-h₁. Ya no es condicional a (LOC): A5–A7
> cubren todo `k ∈ [m^{2/3+δ}, m]` (grave G1 de GA). El balance es necesario (testigo B1 de GA).

**5.2 — P/INFORME §5, P10.**
> **P10.** El uniforme con secuencia en `{d, d+1}` (o de spread ≤ 2, no constante, densidad constante)
> tiene `F ≤ m^{2/3+o(1)}` w.h.p. *Prueba candidata sin gate* (Teorema A).

**5.3 — P/INFORME §5, P11 (GA M3).** Cambiar «`F(H) ≥ h₁(H)^γ`» por «`F(H) ≥ c·h₁(H)^γ` (o «si
`h₁(H) ≥ m₀`»)».

**5.4 — G/INFORME §3, G1 y «Qué no se obtuvo».**
> **G1 (prueba candidata sin gate, Camino A).** En el modelo uniforme, `ds1` y `ds2` tienen
> `F ≤ m^{2/3+o(1)}` w.h.p. (Teorema A). `rm1` está cubierta sólo en el modelo emparejado
> (Corolario A-rm). `rm1` tal como se generó (`M` elegido dentro de `R`, tamaño no fijado, GA M6) no
> está cubierta (INFORME A §4). Las instancias medidas son aproximaciones por swaps del modelo
> uniforme: el teorema no habla de ellas a `m ≤ 48`.

En «Qué no se obtuvo», borrar «Ninguna familia con cota superior de `F` probada» y poner «la cota
superior está en INFORME A (sin gate)».

**5.5 — C2/INFORME §6.2, línea «Por N1 no puede ser una sustitución» (GB, G-N1b).** Reemplazar por:
> Por N1 no puede ser una sustitución con cociente `Q` regular. Con `Q` irregular N1 no dice nada:
> los blow-ups por gemelos `T[K₂]`, `T[2K₁]` de un terminal de spread 1 siguen siendo candidatos a
> gadget (gate GB, G-N1b).

`CIERRE.md` §6.1 ya tiene esa corrección (verificado con `grep`), y no se toca.

**5.6 — OBJETIVO.md §2, segundo ítem.** «Sobrevive para secuencias balanceadas y bajo (LOC\*) en todo
`k ∈ [m^β, m]`» pasa a «para secuencias balanceadas, `h₁ ≤ m^{2/3+o(1)}` es prueba candidata sin gate
(A, Corolario A-h₁)».

**5.7 — `vara_8b_cita_2026-08-26.md` §1 y §3 (precisión de lectura).** Liebenau–Wormald Thm 1.4 pide
`μ ≤ μ₀` (p. 5). «Hasta `q ∈ [polylog k, k − polylog k]` por LW Thm 1.4» pasa a «por LW Thm 1.4
(`μ ≤ μ₀`, y por complemento) junto con MW1990 en la franja densa». El 8b no cambia.

---

## 6. Pruebas focales

- **Citas contra el PDF.** `codigo/objetivo_2026-11-13/A/verifica_citas.py` extrae con pypdf la
  página indicada y busca la subcadena textual (sin espacios). Resultado: **33/33 coinciden** en
  6 PDF nuevos más McKay 2011.
  - Control negativo: con una cadena falsa agregada, el script la reporta como FALLA y termina con
    código 1.
  - Revisa también que cada encabezado de enunciado numerado de este informe lleve etiqueta.
  - No verifica los dos «de memoria» (Berry–Esseen, Hoeffding) ni MW1990 propio (PDF no obtenido).
    Esas filas quedan **declaradas, no verificadas**.
- **`grep` antes de anunciar.**
  - `LOC-reg`, `Poisson-binomial`, `Berry–Esseen`, `columnas independientes`, `deg_T(v) = d_v`,
    `β-model`: sin una prueba previa de lo mismo. Berry–Esseen por coordenada aparece en
    `M1_bulk_2026-08-09.md` y en `molienda_C2_entrada_blanda`, para otro objeto (la entrada blanda de
    RAM). `T5_segundo_momento` usa la cota puntual de Poisson-binomial para AKS.
  - El esquema «comparación con el producto condicionando sólo `D_T`, y razón punto/ventana con
    columnas independientes» no figura en el repo.
- **Criterio de corte (OBJETIVO §3.1), fijado antes.** Si alguna de las tres enumeraciones no cubría
  `m^{2/3} ≤ k ≤ m^{0,9}` con error `e^{o(k ln k)}`, había que nombrar el hueco y bajar a la forma
  débil.
  - El hueco existe (H-3F) y está nombrado.
  - La forma débil no hizo falta, porque la ruta de A3–A4 da la forma fuerte sin ese factor. Eso es
    una afirmación más fuerte que la que pedía el criterio, y por eso va con gate.

## 7. Archivos

- `documentos/objetivo_2026-11-13/A/INFORME.md` (este).
- `documentos/objetivo_2026-11-13/A/pdf/`: seis PDF de arXiv (CGM 2008, Greenhill–McKay 2009,
  Barvinok–Hartigan 2013, Isaev–McKay 2018, Liebenau–Wormald grafos y bipartitos).
- `codigo/objetivo_2026-11-13/A/verifica_citas.py` (chequeo de texto; no es cómputo matemático).
