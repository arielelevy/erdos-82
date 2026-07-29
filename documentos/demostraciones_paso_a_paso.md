# Erdős #82 — Demostraciones paso a paso

Compañero de `writeup_crossover_attack_EN.md`. Acá está **cada demostración desarrollada**,
para verificar línea por línea. Al final, el hueco abierto enunciado con precisión.

Notación: `F(G) = max{|U| : G[U] regular}`, `f(n) = min{F(G) : |V(G)|=n}`.
`M_q(G) = max{|U| : ∃c, deg_{G[U]}(v) ≡ c (mod q) ∀v∈U}` ("U es q-modular").

La suite `codigo/test_all_claims.py` verifica identidades y modelos finitos; no sustituye una
demostración de afirmaciones universales ni certifica mínimos de `f(n)`.

---

## 1. Valores pequeños y monotonía

### Lema 1.1 (monotonía). `f` es no decreciente.

**Demostración.**
1. Sea `G` un grafo cualquiera en `n+1` vértices. Hay que ver `F(G) ≥ f(n)`.
2. Elegí un vértice `w ∈ V(G)` y poné `G' = G[V(G)∖{w}]`, que tiene `n` vértices.
3. Por definición de `f(n)` como mínimo sobre **todos** los grafos de `n` vértices,
   `F(G') ≥ f(n)`. Luego existe `U ⊆ V(G')` con `|U| ≥ f(n)` y `G'[U]` regular.
4. Como `U ⊆ V(G)∖{w}` y `G'` es un subgrafo **inducido** de `G`, se tiene `G'[U] = G[U]`.
   Luego `G[U]` es regular y `|U| ≥ f(n)`, o sea `F(G) ≥ f(n)`.
5. Como `G` era arbitrario, `f(n+1) = min_G F(G) ≥ f(n)`. ∎

### Proposición 1.2 (inversión de Dyson–McKay).
`f(16)=4`, `f(17)=f(18)=f(19)=f(20)=5`, y `5≤f(n)≤6` para `21≤n≤29`.

**Demostración.** Dyson–McKay prueban `N_{≥5}=17`, `N_{≥6}≥21` y `N_{≥7}≥30`, con
`f(n)=max{k:n≥N_{≥k}}`. Esto da los valores hasta 20 y la cota inferior 5 hasta 29. Sus
grafos de orden 29 en `R_{≥7}` y sus subgrafos inducidos dan la cota superior 6 hasta 29. ∎

**Computación local.** Los grafos almacenados con `F(G)=6` en órdenes 21, 22 y 23 son testigos
independientes de `f(n)≤6`; no prueban igualdad.

---

## 2. El marco del cruce modular

### Proposición 2.1 (criterio terminal). Si `U` es q-modular y `|U| ≤ q`, entonces `G[U]` es regular.

**Demostración.**
1. Los grados internos `deg_{G[U]}(v)` son enteros en `{0, 1, …, |U|−1}`.
2. Como `|U| ≤ q`, ese rango tiene longitud `|U| ≤ q`, o sea está contenido en `{0,…,q−1}`.
3. Dos enteros del rango `{0,…,q−1}` que son congruentes mod `q` son **iguales**.
4. Por q-modularidad todos los grados son congruentes mod `q`; por 3 son todos iguales. ∎

### Corolario 2.2 (el cruce). Sea `q* = min{q ≥ 2 : M_q(G) ≤ q}`. Entonces `F(G) ≥ M_{q*}(G)`.

**Demostración.**
1. *`q*` existe:* `M_q` es no creciente en `q` (Lema 2.3 abajo) y `M_q = F(G)` para `q > Δ(G)`,
   así que para `q` grande vale `M_q = F(G) < q`. El conjunto no es vacío y tiene mínimo.
2. Sea `U` un conjunto `q*`-modular con `|U| = M_{q*}(G)`. Por definición de `q*`,
   `|U| = M_{q*} ≤ q*`.
3. Por la Proposición 2.1 (con `q = q*`), `G[U]` es regular.
4. Luego `F(G) ≥ |U| = M_{q*}(G)`. ∎

### Lema 2.3 (monotonía en q). `M_q(G) ≥ M_{2q}(G)`. Más aún, todo conjunto `2q`-modular es `q`-modular.

**Demostración.** Si `deg(v) ≡ c (mod 2q)` para todo `v ∈ U`, entonces `2q | (deg(v) − c)`,
y como `q | 2q`, también `q | (deg(v) − c)`, o sea `deg(v) ≡ c (mod q)`. ∎

**Consecuencia (útil en la práctica).** Como las cotas de un ILP con límite de tiempo son
cotas inferiores válidas de `M_q`, se pueden **propagar hacia abajo**: `M_q := max(M_q, M_{2q})`.

---

## 3. La base: `M₂(G) ≥ n/2`

### Teorema 3.1 (Gallai). Todo grafo admite una partición `V = V₁ ∪ V₂` con `G[V₁]` y `G[V₂]` de grados todos pares.

**Demostración** (desarrollada; es álgebra lineal sobre `F₂`).
1. Sea `x = 1_{V₁} ∈ F₂^n` el indicador buscado, `A` la matriz de adyacencia, `d = A·1` el
   vector de grados.
2. *Traducción de la condición.* Para `v ∈ V₁` queremos `deg_{V₁}(v) = (Ax)_v` par, o sea
   `(Ax)_v = 0` en `F₂`. Para `v ∈ V₂` queremos `deg_{V₂}(v) = d_v − (Ax)_v` par, o sea
   `(Ax)_v = d_v` en `F₂`.
3. Ambas se resumen en `(Ax)_v = (1 + x_v)·d_v` sobre `F₂` (si `x_v=1` da `0`, ✓; si `x_v=0`
   da `d_v`, ✓; usando `1+1=0`).
4. Reescribiendo: `(Ax)_v + d_v x_v = d_v`, o sea `(A + D)x = d` con `D = diag(d mod 2)`.
5. Poné `M = A + D` sobre `F₂`. `M` es **simétrica** y su diagonal es `δ := diag(M) = d`
   (porque `A` tiene diagonal nula).
6. *Sublema:* si `M` es simétrica sobre `F₂` y `δ = diag(M)`, entonces `Mx = δ` tiene solución.
   - Para todo `z`: `zᵗMz = Σ_i M_{ii} z_i² + 2·Σ_{i<j} M_{ij} z_i z_j`. Sobre `F₂` el término
     cruzado se anula (`2 = 0`) y `z_i² = z_i`, luego **`zᵗMz = zᵗδ`**.
   - Si `Mz = 0` entonces `zᵗMz = 0`, luego `zᵗδ = 0`. O sea `δ ⊥ ker(M)`.
   - Sobre un cuerpo, `ker(M)^⊥ = Im(Mᵗ) = Im(M)` (`M` simétrica). Luego `δ ∈ Im(M)`. ∎
7. Tomando `x` con `Mx = δ` y `V₁ = supp(x)`, la condición de 2 se cumple. ∎

### Corolario 3.2. `M₂(G) ≥ n/2` para todo grafo `G`.

**Demostración.** Por el Teorema 3.1 tomá la parte mayor de la partición: tiene `≥ n/2`
vértices y todos sus grados son pares, o sea `≡ 0 (mod 2)`. Es 2-modular. ∎

**Observación.** Esto es exactamente la Conjetura de Densidad Modular en `q = 2` **con la
constante `c = 1`**. No hace falta Ferber–Krivelevich (que es el enunciado *impar*, más
difícil): MD admite cualquier clase de residuo, así que basta Gallai.

---

## 4. El acarreo, y por qué mod 4 es distinto

### Identidad 4.1. Para `s ≥ 0` entero: `s ≡ 2·(binom(s,2) mod 2) + (s mod 2) (mod 4)`.

**Demostración.** Escribí `s = 4a + r` con `r ∈ {0,1,2,3}`. Se verifica caso por caso:
`r=0`: `binom(s,2) = s(s−1)/2 ≡ 0`, y `2·0 + 0 = 0` ✓.
`r=1`: `binom(s,2) ≡ 0`, `2·0 + 1 = 1` ✓.
`r=2`: `binom(s,2) ≡ 1`, `2·1 + 0 = 2` ✓.
`r=3`: `binom(s,2) ≡ 1`, `2·1 + 1 = 3` ✓. ∎

**Interpretación.** Con `s = |N(v) ∩ R|` y `y = 1_R`, se tiene `s mod 2 = L_v(y)` (lineal) y
`binom(s,2) mod 2 = Q_v(y) := Σ_{u<u' ∈ N(v)} y_u y_{u'}` (cuadrática sobre `F₂`).
**El "acarreo" del segundo bit es una forma cuadrática.**

### Observación 4.2 (por qué Gallai no se extiende a mod 4).

En el paso 6 de la demostración del Teorema 3.1 se usaron **tres** hechos de cuerpo:
1. Los términos cruzados `2·Σ_{i<j}` se anulan (`2 = 0`). **En `Z/4`, `2 ≠ 0`** y sobreviven
   como `2·Q(z)` — exactamente el acarreo de la Identidad 4.1.
2. `ker(M)^⊥ = Im(M)` es dualidad de **espacios vectoriales**. `Z/4` es un anillo, no un
   cuerpo, y la implicación falla.
3. La restricción `x ∈ {0,1}` es **gratis** sobre `F₂` (donde `{0,1} = F₂`), pero es una
   restricción real sobre `Z/4`.

Las tres fallan a la vez. Por eso parchear una sola no alcanza (verificado: se intentó
arreglar (1) con subespacios isotrópicos y `Q ≡ 0` en `ker(M)` **no** predice solubilidad —
12 contraejemplos en 40 casos).

---

## 5. Resultados sobre MD

### Proposición 5.1 (auto-complementariedad). `M_q(G) = M_q(Ḡ)` para todo `q`.

**Demostración.**
1. Sea `U ⊆ V` y `v ∈ U`. En `G[U]` y en `Ḡ[U]` los grados suman
   `deg^G_U(v) + deg^{Ḡ}_U(v) = |U| − 1`, constante independiente de `v`.
2. Si los `deg^G_U(v)` son todos `≡ c (mod q)`, entonces
   `deg^{Ḡ}_U(v) = (|U|−1) − deg^G_U(v) ≡ (|U|−1) − c (mod q)` para todo `v`: también
   todos congruentes.
3. Simétricamente en la otra dirección. Luego `U` es q-modular en `G` ⟺ en `Ḡ`, y los
   máximos coinciden. ∎

**Consecuencia.** MD es auto-complementaria: **se puede suponer sin pérdida que la densidad
de `G` es `≤ 1/2`.**

### Proposición 5.2 (MD completa para blow-ups). Sea `H` cualquier grafo, `G = H[t]` el `t`-blow-up (cada vértice → `t` copias no adyacentes). Para `t = 2^{k−1}` y `N = t·n`: `M_{2^k}(G) ≥ t·M₂(H) = Ω(N)`.

**Demostración.**
1. Por el Corolario 3.2 hay `S ⊆ V(H)` con `|S| ≥ n/2` y todos los grados de `H[S]` pares.
   *(También sirve Ferber–Krivelevich con grados impares; usamos Gallai por la constante.)*
2. Poné `U = {todas las t copias de v : v ∈ S} ⊆ V(G)`, así `|U| = t|S|`.
3. Para una copia `v'` de `v ∈ S`: sus vecinos en `U` son exactamente las `t` copias de cada
   vecino de `v` en `S` (las copias de `v` mismo no son adyacentes a `v'`). Luego
   `deg_U(v') = t · deg_{H[S]}(v)`.
4. Con `t = 2^{k−1}` y `deg_{H[S]}(v)` par... — para obtener un residuo **común** conviene
   usar la versión impar: si todos los `deg_{H[S]}(v)` son **impares** (Ferber–Krivelevich,
   `|S| = Ω(n)`), entonces `deg_U(v') = 2^{k−1}·(impar) ≡ 2^{k−1} (mod 2^k)`, el **mismo**
   residuo para todo `v'`. Luego `U` es `2^k`-modular y `|U| = t|S| = Ω(N)`. ∎

### Proposición 5.3 (Gallai mod 4 para 2-blow-ups). Para todo `H`, el 2-blow-up `G = H[2]` tiene un subgrafo inducido en `≥ |V(G)|/2` vértices con todos los grados `≡ 0 (mod 4)`.

**Demostración.**
1. Por el Corolario 3.2 hay `S ⊆ V(H)` con `|S| ≥ |V(H)|/2` y todos los grados de `H[S]` pares.
2. Poné `U =` las dos copias de cada vértice de `S`, así `|U| = 2|S| ≥ |V(G)|/2`.
3. Por el mismo cálculo del paso 3 anterior (con `t=2`): `deg_U(v') = 2·deg_{H[S]}(v)`.
4. `deg_{H[S]}(v)` es par, digamos `2m`. Luego `deg_U(v') = 4m ≡ 0 (mod 4)` para todo `v'`. ∎

**El mecanismo, nombrado.** Una clase de gemelos de tamaño 2 vuelve **todos** los grados pares
por construcción, así que el factor 2 **absorbe un nivel del módulo**: una condición mod `2^k`
en `G` se vuelve mod `2^{k−1}` en el cociente. Iterando se llega a `F₂`, donde el álgebra
lineal funciona — **sin hacer aritmética en `Z/4` en ningún momento.**

---

## 6. Los dos lemas de absorción

### Lema 6.1 (absorción por vecinos privados). Sean `v₁,…,v_k` vértices y `W` un absorbedor. Si cada `v_i` tiene `≥ 3` vecinos en `W` **privados** (no adyacentes a ningún `v_j`, `j≠i`), entonces para todo `(t₁,…,t_k) ∈ (Z/4)^k` existe `R ⊆ W` con `|N(v_i) ∩ R| ≡ t_i (mod 4)` para todo `i`.

**Demostración.**
1. Para cada `i` fijá tres vecinos privados `p_{i1}, p_{i2}, p_{i3} ∈ W ∩ N(v_i)`.
2. Definí `R = ⋃_i {p_{i1},…,p_{i,j_i}}` donde `j_i := t_i mod 4 ∈ {0,1,2,3}`
   (incluir `j_i` de los tres privados; `j_i ≤ 3` siempre).
3. `|N(v_i) ∩ R| = j_i + |N(v_i) ∩ (R ∖ {privados de i})|`. Pero los elementos de `R` que no
   son privados de `i` son privados de algún `j ≠ i`, y por definición de privacidad **no**
   son adyacentes a `v_i`. Luego el segundo término es `0`.
4. Entonces `|N(v_i) ∩ R| = j_i ≡ t_i (mod 4)`, para cada `i` independientemente. ∎

### Lema 6.2 (criterio de rango, vía sumas de Gauss sobre `F₂`). Con las notaciones de la Identidad 4.1: si las formas lineales `L_i` son linealmente independientes y para todo `T ⊆ [k]` no vacío la forma bilineal asociada a `Q_T = Σ_{i∈T} Q_i` tiene rango `r_T ≥ 4k+2` sobre `F₂`, entonces el sistema `{L_i(y) = a_i, Q_i(y) = b_i}_{i≤k}` tiene solución `y ∈ F₂^m`.

**Demostración.**
1. *Conteo por caracteres.* El número de soluciones es
   `N = 2^{−2k} Σ_{y∈F₂^m} Π_i (1 + (−1)^{L_i(y)−a_i})(1 + (−1)^{Q_i(y)−b_i})`,
   porque cada factor vale `2` si la ecuación se cumple y `0` si no.
2. Expandiendo el producto sobre los `2^{2k}` subconjuntos de ecuaciones:
   `N = 2^{m−2k} + 2^{−2k} Σ_{S≠∅} ±Σ_y (−1)^{F_S(y)}`, donde `F_S` es la suma de las formas
   seleccionadas por `S` (más una constante).
3. *Sumas de Gauss sobre `F₂`.* Para una forma cuadrática `F` en `m` variables cuya forma
   bilineal asociada tiene rango `r`, vale `|Σ_y (−1)^{F(y)}| ∈ {0, 2^{m−r/2}}` (hecho
   estándar; para `F` puramente lineal no nula la suma es `0`).
4. Luego `|error| ≤ 2^{m−2k} Σ_{S≠∅} 2^{−r_S/2}`. Con `r_S ≥ 4k+2`:
   `Σ_{S≠∅} 2^{−r_S/2} ≤ (2^{2k}−1)·2^{−2k−1} < 1/2`.
5. Entonces `N ≥ 2^{m−2k}(1 − 1/2) > 0`, o sea existe solución. ∎

**Observación.** La forma bilineal de `Q_i` es `J − I` restringida a `N(v_i) ∩ W`, cuyo rango
sobre `F₂` es `|N(v_i) ∩ W|` o eso menos uno. Así que la hipótesis dice en esencia: **cada
vértice restringido necesita `≳ 4k` vecinos en el absorbedor** — más débil que la privacidad
del Lema 6.1 (no pide disjunción).

---

## 7. El testigo conjunto, vía Ramsey clásico

### Identidad 7.1 (promediado). Para todo grafo `K`: `Σ_{triángulos xyz de K} |N(x)∩N(y)∩N(z)| = 4·K₄(K)`.

**Demostración.** El lado izquierdo cuenta pares `(triángulo, vértice adyacente a los tres)`.
Un tal par es exactamente un `K₄` con un triángulo distinguido. Cada `K₄` tiene `4` triángulos,
y para cada uno el cuarto vértice es adyacente a los tres. Luego cada `K₄` aporta exactamente
`4` pares. ∎

### Lema 7.2. Si `K` es `K₄`-libre y `α(K) ≤ s`, entonces `d := |V(K)| < R(4, s+1)`; y como `R(4,t) = O(t³)`, resulta `s = Ω(d^{1/3})`.

**Demostración.** Por definición del número de Ramsey, todo grafo en `≥ R(4,s+1)` vértices
contiene `K₄` o un conjunto independiente de `s+1` vértices. `K` no tiene ninguno de los dos,
luego `d < R(4,s+1) = O(s³)`, y despejando `s = Ω(d^{1/3})`. ∎

### Proposición 7.3. Sea `K` con `α(K) ≤ d^{o(1)}`. Entonces `K₄(K) ≥ d^{4−o(1)}`, y en consecuencia algún triángulo de `K` tiene `≥ d^{1−o(1)}` vecinos comunes.

**Demostración.**
1. Poné `s = α(K) ≤ d^{o(1)}` y `m = R(4, s+1) = O(s³) = d^{o(1)}`.
2. Sea `Y ⊆ V(K)` con `|Y| = m`. Como `α(K[Y]) ≤ α(K) ≤ s` (la independencia es monótona) y
   `|Y| = m ≥ R(4,s+1)`, el Lema 7.2 aplicado a `K[Y]` da que `K[Y]` **contiene un `K₄`**.
3. *Conteo.* Cada `K₄` de `K` está contenido en exactamente `binom(d−4, m−4)` subconjuntos de
   tamaño `m`. Todo subconjunto de tamaño `m` contiene al menos un `K₄` (paso 2). Luego
   `binom(d,m) ≤ K₄(K) · binom(d−4,m−4)`, o sea
   `K₄(K) ≥ binom(d,m)/binom(d−4,m−4) = d(d−1)(d−2)(d−3) / (m(m−1)(m−2)(m−3)) ≈ (d/m)⁴`.
4. Con `m = d^{o(1)}`: `K₄(K) ≥ d^{4−o(1)}`.
5. Por la Identidad 7.1 y `T₃(K) ≤ binom(d,3) ≤ d³/6`, el **promedio** de `|N∩N∩N|` sobre
   triángulos es `4K₄/T₃ ≥ 4d^{4−o(1)}/(d³/6) = d^{1−o(1)}`. Algún triángulo alcanza el
   promedio. ∎

**Traducción.** En `H = K̄`: tres vértices **independientes** de `H` (= triángulo de `K`) cuyo
conjunto de no-vecinos comunes (= vecinos comunes en `K`) tiene tamaño `≥ d^{1−o(1)}`.

**Cota cuantitativa concreta.** En un host `C`-Ramsey, `α(G) = O(log n)`, luego `s = O(log n)`,
`m = O(log³n)` y `#K₄ ≥ (d/log³n)⁴`, dando **escape `≥ c·d/log¹²n`** — pérdida
**polilogarítmica**, no `d^{o(1)}` vago.

---

## 8. La torre 2-ádica: la cuenta

### Proposición 8.1. Supongamos que por nivel `2^k → 2^{k+1}` la pérdida es un factor `L` (independiente de `k`). Entonces `M_q ≥ n/L^{log₂ q}`, el cruce ocurre en `log q* = log n/(1 + log₂ L)`, y `f(n) ≥ q*`.

**Demostración.**
1. Por inducción: `M_2 ≥ n/2` (Corolario 3.2) y `M_{2^{k+1}} ≥ M_{2^k}/L`, luego
   `M_{2^k} ≥ n/(2·L^{k−1})`, que absorbiendo constantes es `≥ n/L^{k}` salvo factores.
2. Con `q = 2^k`, o sea `k = log₂ q`: `M_q ≥ n/L^{log₂ q}`.
3. El cruce `M_q = q` da `n/L^{log₂ q} = q`. Tomando logaritmos:
   `log n − log₂q · log L = log q`, o sea `log n = log q (1 + log L/log 2)`, es decir
   `log q* = log n/(1 + log₂ L)`.
4. Por el Corolario 2.2, `f(n) ≥ q*`. ∎

### Corolario 8.2 (el umbral). Con `L` polilogarítmico en `n`, `q* = n^{Θ(1/log log n)}`, que es `ω(log n)`. Con `L = n^ε` para `ε > 0` fijo, `q* = O(1)` y el argumento no sirve.

**Demostración.** Si `L = log^a n` entonces `log₂L = a·log₂log n = O(log log n)`, luego
`log q* = Θ(log n/log log n)` y `q* = n^{Θ(1/log log n)}`. Como
`log q*/log log n = Θ(log n/(log log n)²) → ∞`, se tiene `q*/log n → ∞`. Si `L = n^ε`,
`log₂L = Θ(ε log n)` y `log q* = Θ(1/ε) = O(1)`. ∎

**Dos pérdidas por nivel, y su tamaño.**
1. *Selección de residuo:* un grado ya `≡ c (mod 2^k)` es uno de **dos** valores mod `2^{k+1}`
   (`c` o `c + 2^k`), así que quedarse con la clase correcta cuesta factor `2` —
   **independiente de `k`**.
2. *Escape:* por la Proposición 7.3 en versión cuantitativa, `c·d/log¹²n`, o sea `L`
   polilogarítmico.

Combinando con el Corolario 8.2: **`f(n) ≥ n^{Θ(1/log log n)}`, que resolvería #82** — muy por
encima de `log n`, aunque lejos del `√n` del MD fuerte.

**Caveat cuantitativo.** El umbral es enorme: con `L = 2log¹²n`, la razón `q*/log n` recién
supera `1` cerca de `n ≈ 10³²⁰`. Legítimo para un enunciado asintótico, sin contenido numérico.

---

## 9. EL HUECO ABIERTO

Las proposiciones algebraicas anteriores tienen demostración. Lo que **falta** para cerrar la cadena:

### 9.1 Lo que falta enunciado con precisión

Para llevar la Proposición 5.3 (blow-ups **exactos**) al caso general hay que tratar la
**rama `|L|` chico** de la arquitectura de Ferber–Krivelevich, donde
`L(G;β) = {v : ∃u∼v, |N(u)∖N(v)| ≥ β|N(u)∪N(v)|}`. La lectura de la fuente primaria distingue
dos objetos: bloques `U_i` disjuntos y sin aristas entre sí que cubren al menos `n/14`, y núcleos
`R_i⊆U_i` con centro universal. Los `U_i` no son casi-cliques. Se tiene
`|U_i|≤39|R_i|/20`, `Σ|R_i|≥10n/273` y la cota derivada
`Δ(complemento(G[R_i]))<(10/171)(|R_i|-1)`. FK aplica su Lema 2.1 (`f_o ≥ Δ/2`) a cada `U_i`.

**El problema:** la demostración del Lema 2.1 de FK aplica **Gallai al vecindario** de un
vértice de grado máximo. Su análogo mod 4 requeriría **Gallai mod 4** — que es exactamente el
enunciado que se quiere probar. **Circularidad.**

### 9.2 Cuatro rutas intentadas, y por qué cada una falla (medido)

| ruta | falla porque |
|---|---|
| Descartar los pares defectuosos | el ruido permitido en un núcleo sigue siendo proporcional, no `O(1)`; descartar puede costar masa lineal |
| Extraer un clique del núcleo | densidad constante no fuerza un clique proporcional |
| Pasar al complemento (`Δ<10s/171`) y tomar independiente | la cota trivial sigue dando sólo `O(1)` vértices |
| Esperar que la rama sea vacía en el régimen Ramsey | **se activa**: `|L(G;1/20)|/n = 0` para `K₃₀` (vs `1` para `K₁₂`, Paley y aleatorios de todo tamaño), o sea se dispara para hosts de cliques de orden `> 1/β = 20` |

La ironía útil: para cliques **exactos** la construcción explícita sí funciona (quedarse con
`k ≡ 1 mod 4` da fracción `0.62`–`1.00` medida), pero los nucleos FK no tienen por que ser cliques.

### 9.3 Estado de la rama de expansión (`|L|` grande)

Esta rama **sí** tiene mecanismo completo: toggles privados en `Z/4` (Lema 6.1) en lugar del
matching de FK, más `X` independiente para evitar la llamada circular a Gallai, más la
estructura garantizada por la Proposición 7.3. Verificado: salida lineal (`|S|/n = 0.41`–`0.57`).
Lo que falta ahí es **contabilidad**: rehacer el proceso de FK consumiendo 4 vértices por paso
en lugar de 2 y comprobar que el invariante `|X_i| ≥ c|V∖V_i|` sobrevive.

---

## 10. Resumen del estado

| pieza | estado |
|---|---|
| valores/rangos pequeños de la Proposición 1.2 | **Dyson–McKay + inversión** (§1) |
| criterio terminal y cruce `F ≥ M_{q*}` | **demostrado** (§2) |
| `M₂ ≥ n/2` (MD en `q=2` con `c=1`) | **demostrado** vía Gallai (§3) |
| el acarreo es cuadrático; las 3 fallas de cuerpo | **demostrado** (§4) |
| Prop A (auto-complementariedad) | **demostrado** (§5.1) |
| Props B y C (blow-ups) | **demostrado** (§5.2–5.3) |
| Lemas de absorción 6.1 y 6.2 | **demostrado** (§6) |
| identidad de promediado + derivación Ramsey | **demostrado** (§7) |
| la cuenta de la torre y su umbral | **demostrado** (§8) |
| rama expansión mod 4 | mecanismo verificado; falta contabilidad (§9.3) |
| **rama `\|L\|` chico mod 4** | **ABIERTO — circularidad** (§9.1–9.2) |

Las pruebas computacionales son controles de regresión; la justificación matemática es la
demostración indicada en cada fila.
