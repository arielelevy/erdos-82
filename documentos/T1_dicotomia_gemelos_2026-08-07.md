# T1: grafos de spread acotado tienen `F ≥ m^{2/3−o(1)}` — la dicotomía de gemelos

**2026-08-07.** Etiquetas: **Probado / Reducción / Abierto**. Objetivo: primera cota
superlogarítmica de `F` para una clase natural.

> **T1.** Existe `c > 0` tal que todo grafo `G` de orden `m` con `spread(G) = Δ − δ ≤ t`
> (`t` acotado) cumple `F(G) ≥ c·m^{2/3−o(1)}`.

Evidencia: `F ≈ 1.4·m^{2/3}` en spread 1 con exactos certificados hasta `m = 48`, **robusto
bajo minimización adversarial** (ratios 1.44, 1.41, 1.39 en `m = 24, 28, 32`), y
`F ≥ 27, 26` en `m = 64, d = 15` (ratios 1.69, 1.63).

## 1. El parámetro: distancia de vecindades

Para `u ≠ v` sea `dist(u,v) = |N(u) Δ N(v)|` (Hamming entre filas de `A`, ignorando las
coordenadas `u, v`). Para `θ ∈ (0,1)`:

- `u, v` son **`θ`-gemelos** si `dist(u,v) ≤ θ·m`.
- `G` es **`θ`-twin-free** si ningún par lo es.

## 2. Caso A — muchos casi-gemelos ⟹ regular grande

**Idea.** Si `u, v` son `θ`-gemelos, en cualquier `S` sus grados difieren en a lo sumo
`|N(u) Δ N(v) ∩ S| ≤ θm`; y si además `dist` es chica en valor absoluto (no relativo), la
diferencia es chica **uniformemente en `S`**, lo que permite intercambiarlos libremente.

> **Lema A1 (clases de gemelos exactos — Probado).** Sea `G` con una clase `T` de gemelos
> exactos (`N(u)∖{v} = N(v)∖{u}` para todo `u,v ∈ T`), `|T| = τ`. Entonces `T` es o bien
> independiente o bien una clique, y **todo** subconjunto `T' ⊆ T` induce un grafo regular
> (vacío o completo). Luego `F(G) ≥ τ`.
>
> *Prueba.* Si `u,v ∈ T` y `uv ∈ E`, entonces para todo `w ∈ T∖{u,v}`: `w ∈ N(u)` ⟺
> `w ∈ N(v)`, y como `u ∈ N(v)` se sigue por transitividad de la relación de gemelidad que
> todo par de `T` es adyacente. El caso no adyacente es simétrico. ∎

> **★ Lema A2 (gemelos aproximados — PROBADO, y lineal).** Sea `T ⊆ V` con
> `dist(u,v) ≤ s` para todo `u,v ∈ T`, `|T| = τ`. Entonces
> ```
> F(G) ≥ (τ − 1) / (2(s+1)).
> ```
>
> *Prueba.* Fijar `u₀ ∈ T` y partir `T∖{u₀} = T₁ ⊔ T₂` con `T₁ = T ∩ N(u₀)`,
> `T₂ = T ∖ N(u₀)`; una de las dos tiene `≥ (τ−1)/2` elementos.
>
> Si `u ∈ T₂` entonces todo vecino suyo dentro de `T₂` pertenece a `N(u) ∖ N(u₀)` (porque
> `T₂ ∩ N(u₀) = ∅`), y `|N(u) ∖ N(u₀)| ≤ dist(u,u₀) ≤ s`. Luego `Δ(G[T₂]) ≤ s`, y un grafo
> de grado máximo `≤ s` tiene un conjunto independiente de tamaño `≥ |T₂|/(s+1)`
> (voraz/Caro–Wei), que es un inducido **0-regular**.
>
> Si `u ∈ T₁`, sus **no**-vecinos dentro de `T₁` están en `N(u₀) ∖ N(u)`, de tamaño `≤ s`;
> luego el complemento de `G[T₁]` tiene grado máximo `≤ s` y `G[T₁]` contiene una **clique**
> de tamaño `≥ |T₁|/(s+1)`, inducido regular. ∎

**Estado**: A1 y A2 **probados**, ambos elementales. El Caso A está cerrado y da una cota
**lineal en `τ`**, no `τ^{2/3}` como había supuesto.

## 2bis. La dicotomía, en forma limpia (Reducción)

La distancia de Hamming es una **métrica**, así que se puede usar empaquetamiento. Fijado
`τ`, exactamente una de las dos cosas ocurre:

- **(A)** alguna bola `B(w, s)` contiene `≥ τ` vértices. Por desigualdad triangular sus
  pares están a distancia `≤ 2s`, y el Lema A2 da `F ≥ (τ−1)/(2(2s+1))`.
- **(B)** toda bola de radio `s` tiene `< τ` vértices. Entonces un empaquetamiento voraz
  produce `P ⊆ V` con `|P| ≥ m/τ` y todos sus pares a distancia `> s`: las filas de `A`
  restringidas a `P` están **separadas**, que es la hipótesis del Caso B.

**Balance ingenuo.** Si el Caso B entregara `(m/τ)^{2/3}`, igualar con `τ/(4s)` daría
`τ = (4s)^{3/5}m^{2/5}` y `F ≳ m^{2/5}/(4s)^{2/5}` — que sería `≫ log m` y bastaría.

## 2ter. ⚠ Por qué la dicotomía MÉTRICA no funciona (resultado negativo, 2026-08-07)

El parámetro `s` es libre, y **los dos lados lo quieren en direcciones opuestas**:

- **Caso A** da `F ≥ τ/(2(s+1))`: sólo sirve con `s` **constante**.
- **Caso B** necesita filas separadas lo bastante como para que el vector de grados se
  comporte como coordenadas casi independientes. La identidad
  `|N(u) Δ N(v)| = d_u + d_v − 2·codeg(u,v)` dice que separación grande ⟺ **codegrees
  chicos**, y para imitar el caso aleatorio (`codeg ≈ d²/m ≈ d/2` en régimen denso) hace
  falta `s ≈ d = Θ(m)`.

Con `s = Θ(m)` el Caso A da `F ≥ τ/(2Θ(m)) ≤ O(1)`: **inútil**. Con `s` constante el Caso B
es **vacuo** (casi todo grafo tiene sus filas a distancia `> s`). No existe `s` que haga
funcionar ambos lados.

> **Conclusión.** La dicotomía correcta **no es métrica**. Tiene que ser **aritmética** —
> que es exactamente por qué Kwan–Sah–Sauermann–Sawhney usan RLCD y no distancia de
> Hamming: su parámetro no mide cuán distintas son las filas, sino cuánta **estructura
> aditiva** tiene la secuencia de grados, y ése sí admite un umbral donde las dos ramas
> cierran.

⚠ Y una observación que refuerza el punto: **los gemelos NO son el enemigo**. Por el
Lema A1, vértices de vecindad idéntica tienen grados idénticos en todo `S`, o sea que
**ayudan** a la regularidad. Lo que obstruye no es la similitud de filas sino la estructura
aritmética conjunta — el mismo patrón autorreferencial que el proyecto viene encontrando.

## 3. Caso B — twin-free ⟹ el conteo funciona

Es el corazón. Se quiere: para `S` aleatorio de tamaño `y = m^{2/3−ε}`,

```
P(todos los deg_S(v) iguales, v ∈ S)  ≥  e^{−(1+o(1))·(y/2)·log y}
```

que es el valor "genérico" (coordenadas independientes con CLT local). Con la entropía
`C(m,y) = e^{y·log(m/y)}` eso da `E[X] → ∞` hasta `y ≈ m^{2/3}` ✓.

**La vía que evita Littlewood–Offord vectorial** (que no existe): **inducción sobre los
vértices**. Ordenar `v_1,…,v_y` y acotar

```
P(deg_S(v_j) = r | deg_S(v_1),…,deg_S(v_{j−1}))  ≥  c/√y
```

usando que `N(v_j)` está lejos en Hamming de `N(v_1),…,N(v_{j−1})`: la parte "nueva" de la
vecindad de `v_j` aporta `≥ dist/2` variables de Bernoulli **no condicionadas**, y sobre
ellas vale el CLT local escalar (Erdős–Littlewood–Offord / Halász), que **sí** existe.

> **Lema B1 (paso inductivo — Abierto, enunciado preciso).** Si `|N(v_j) ∖ (N(v_1) ∪ … ∪
> N(v_{j−1}))| ≥ ρ·m` con `ρ > 0` fijo, entonces la probabilidad condicional de acertar el
> grado de `v_j` es `≥ c(ρ)/√y`.

⚠ **La dificultad real, dicha con precisión**: el condicionamiento no es sobre variables
independientes — los eventos `deg_S(v_i) = r` acoplan las mismas indicadoras `1_{u∈S}`. El
paso inductivo necesita que la parte fresca de `N(v_j)` sea **grande y poco tocada** por los
condicionamientos previos, y eso es una condición de **dispersión** de las filas de `A`, no
sólo de distancia por pares.

## 4. La dicotomía cuantitativa, y por qué la constante `2/3` es la correcta

- Si `G` tiene `m^{1−o(1)}` vértices en clases de gemelos aproximados ⟹ Caso A da
  `F ≥ m^{2/3−o(1)}` por el Lema A2.
- Si `G` es `θ`-twin-free con `θ` fijo ⟹ las filas están dispersas y el Lema B1 aplica.
- El umbral entre los dos casos: `θ` tal que un vértice tenga `Ω(m)` vecindad fresca — un
  argumento de conteo (a lo sumo `m/(θm)^{...}` clases) debería cerrarlo.

**El exponente `2/3` no es negociable**: es el balance entropía-contra-costo
(`y·log(m/y) = (y/2)·log y` ⟹ `y = m^{2/3}`), el mismo de Krivelevich–Sudakov–Wormald. T1
es exactamente "KSW para grafos deterministas de spread acotado".

## 5. Relación con la tecnología existente

Kwan–Sah–Sauermann–Sawhney (Forum Math Pi 2023) prueban la conjetura de Erdős–McKay con una
**dicotomía de estructura aditiva sobre la secuencia de grados** vía RLCD: RLCD chico ⟹
buckets de grado casi igual (≈ nuestro Caso A); RLCD grande ⟹ CLT local (≈ nuestro Caso B).
Diferencia: ellos controlan `e(G[U])`, un escalar cuadrático; T1 pide el **vector de grados
completo** constante, o sea `y` condiciones simultáneas — de ahí la inducción de §3.

## 6. Plan, actualizado tras el resultado negativo de §2ter

1. ~~**Lema A2**~~ **PROBADO** (§2): `F ≥ (τ−1)/(2(s+1))`, elemental y lineal en `τ`. Es
   un enunciado que vale por sí solo (ver §6bis).
2. ~~**Dicotomía métrica**~~ **DESCARTADA** (§2ter): no hay valor del parámetro `s` que
   sirva a los dos lados. La lección: el eje correcto es aritmético (RLCD), no métrico.
3. **Lo que queda**: reformular el Caso B con el parámetro de KSSS. Concretamente, definir
   el RLCD de la secuencia de grados de `G` restringida al conjunto candidato, y
   verificar que (i) RLCD chico ⟹ buckets ⟹ una versión del Lema A2 aplica sobre los
   buckets; (ii) RLCD grande ⟹ CLT local del vector de grados. La pieza (ii) sigue siendo
   la dura: KSSS la tienen para un escalar cuadrático, T1 pide `y` condiciones
   simultáneas.

## 5bis. ★ Anatomía de los testigos óptimos (MEDIDO, `anatomia_testigos.py`)

Testigos regulares **máximos y certificados** en grafos de spread 1, `m = 24, 28, 32`:

```
d_reg/d_host:        media 0.517  (rango 0.44–0.57)
dist(S)/dist(host):  media 1.015
fracción en la clase de grado bajo: entre 0.12 y 0.93, sin patrón
```

**(i) El grado del testigo es el grado MEDIO.** Se verifica `d_reg ≈ d·|S|/m` en todos los
casos (`m=28, d=10, |S|=14` predice `5.0`, mide `5`; `m=24, d=8, |S|=12` predice `4.0`,
mide `4`). El conjunto regular tiene el grado **típico** de un conjunto aleatorio de su
tamaño, no un valor extremo: firma del mecanismo **entrópico** (objetivo en el centro de la
distribución, fluctuaciones que se alinean).

**(ii) Los testigos NO son estructurados.** La distancia de Hamming media entre vecindades
*dentro* del testigo es `1.015×` la del host — **idéntica**. Si fueran conglomerados de
gemelos o de vértices parecidos, ese cociente sería `< 1`.

**Consecuencias:**

- **Muere la ruta algorítmica**: si los testigos son genéricos, ningún greedy los encuentra
  por estructura, porque no hay estructura que seguir.
- **Se confirma desde los datos** el resultado negativo de §2ter: los gemelos no son ni el
  obstáculo ni el mecanismo.
- **Se refuerza la ruta RLCD/anticoncentración**: la existencia es por **abundancia**, no
  por construcción, así que la demostración debe ser de conteo.
- ⚠ **Y desactiva la interpretación del `0.5`** que el proyecto arrastraba desde la familia
  (H): `d_reg/d_host = |S|/m ≈ 1.4·m^{−1/3}`, que en el rango medible da casualmente ≈ 0.5
  pero **tiende a 0** al crecer `m`. No era una constante estructural.

## 5ter. ★ La abundancia en spread 1 EXCEDE la predicción genérica (MEDIDO)

`abundancia_spread1.py`, conteo **exhaustivo** de `N_y = #\{S : |S| = y, G[S]` regular`\}`
en grafos de spread 1 (`m = 20`, dos densidades, dos muestras cada una), contra la
predicción genérica `log\binom my − \frac{y-1}2\log(2\pi\sigma^2)` con `σ² = y·p(1−p)`:

```
desvío medio: +0.63    rango [−0.19, +1.53]    (creciente en y)
```

**Hay MÁS conjuntos regulares que los predichos**, por un factor `e^{0.63} ≈ 1.9` en
promedio y hasta `≈ 4.5` en los tamaños grandes. La causa es identificable: para `S`
aleatorio de tamaño `y`, `deg_S(v)` tiene varianza **hipergeométrica**
`≈ y·p(1−p)(1 − y/m)`, menor que la binomial usada en la predicción; menos varianza ⟹
probabilidades puntuales mayores ⟹ más conjuntos. El desvío crece con `y` porque el factor
`(1 − y/m)` pesa más.

> **Consecuencia para T1.** Lo que hay que probar es que en spread acotado el conteo es al
> menos el genérico; la medición dice que la desigualdad va **en la dirección correcta y
> con margen**. T1 pasa de "conjetura con evidencia de tamaños chicos" a "conjetura con
> mecanismo identificado, dirección correcta y margen medido".

## 5quater. ★★ El conteo lo gobierna un DETERMINANTE de codegrees (MEDIDO, y reduce T1)

El desvío +0.63 de §5ter **no era ruido: era el modelo equivocado**. Para `S` aleatorio de
tamaño `y`, el vector `(deg_S(v))_{v∈S}` es intercambiable con

    σ² = Var(deg_S(v)),    ρ = Cov(deg_S(u), deg_S(v))  (u ≠ v)

y `ρ` es, a primer orden, `q(1−q)·codeg(u,v)`: la **matriz de codegrees** `(A²)_{S,S}`.
Regularidad ⟺ el vector de `y−1` diferencias cae en `0`. Para un vector intercambiable la
covarianza de las diferencias es `(σ²−ρ)(I+J)`, con `det = (σ²−ρ)^{y−1}·y`, y el CLT local
en el retículo `ℤ^{y−1}` (covolumen 1) da la masa puntual `det(2πΣ)^{−1/2}`:

    log N_y ≈ log C(m,y) − (y−1)/2·log(2π(σ²−ρ)) − ½ log y  + [y par]·log 2      (*)

**Medido** (`abundancia_det.py`, `m=20`, conteo exhaustivo, `σ²`/`ρ` por Monte Carlo sobre
subconjuntos de tamaño `y`, o sea que la corrección hipergeométrica entra sola):

| modelo | desvío medio | **sd** | rango |
|---|---|---|---|
| viejo (binomial) | +0.693 | 0.510 | [−0.26, +1.55] |
| determinante | +0.143 | 0.388 | [−0.62, +0.59] |
| determinante + paridad | −0.273 | **0.160** | [−0.62, +0.12] |

La dispersión cae **3,2×** y, sobre todo, **desaparece la deriva**: el modelo viejo se degradaba
de +0.7 a +1.5 al crecer `y`; el nuevo no. Lo que queda es un corrimiento **constante** de −0.27
(la corrección de Gaussiana a `y` chico), no un error de forma.

**El término de paridad tiene demostración, no es ajuste.** `Σ_{v∈S} deg_S(v) = 2e(G[S])` es
siempre par, luego el vector de grados vive en un subretículo de `ℤ^y` de índice 2. Si `y` es
par, `y·d'` es par para todo `d'` y la masa se **duplica**; si `y` es impar hace falta `d'` par,
o sea la mitad de los valores objetivo, y el factor 2 se cancela. Razón par/impar = 2 exacta.
Medido: **1.043 × log 2**.

Verificación independiente de que `(*)` es la fórmula correcta: `σ² = y·p(1−p)(1−y/m)`
(hipergeométrica). A `m=20, y=8, p=8/19`: `8·0.42·0.58·0.6 = 1.17` contra `σ²` medido `1.169`.

### La reducción de T1 que sale de acá

`σ²−ρ ≍ y` (medido `≈0.14y`; y `σ² ≤ y/4` siempre), así que el umbral de `(*)` es
`(y−1)/2·log(2πcy)` contra `y·log(m/y)+y`, o sea **`y ≍ m^{2/3}`, sin cambio**. Sólo se mueve la
constante. Luego:

> **T1 ⟸ (a)** varianza efectiva `σ²−ρ = O(y)` — **automático**, porque `σ² ≤ y/4`; **más
> (b)** validez del CLT local multidimensional, o sea **ausencia de degeneración de retículo**
> más allá de la de paridad.

Y **(b) es exactamente un enunciado inverso de Littlewood–Offord / RLCD**, que es la tecnología
de KSSS. O sea: la dicotomía correcta es **aritmética (retículo)**, confirmando §2ter, y la
única degeneración que aparece empíricamente es la de paridad — que ahora está identificada y
contabilizada con constante exacta.

### Por qué esto no toca el paper

`(*)` corrige el conteo por un factor `O(1)` (el `log 2` de paridad, el `½log y`). Contra la
escala exponencial que fija la constante `√(2e)`, un factor `O(1)` es invisible. Los Teoremas A
y B quedan **como están**. Lo que aporta es evidencia de que el mecanismo del determinante que el
paper usa en la familia por tipos **también gobierna hosts determinísticos**, que es el terreno
de T1.

## 6bis. Lo que queda en firme de esta sesión

> **Proposición (elemental, PROBADA).** Si un grafo `G` tiene `τ` vértices mutuamente a
> distancia de Hamming `≤ s` entre sus vecindades, entonces `F(G) ≥ (τ−1)/(2(s+1))`. En
> particular, una clase de gemelos exactos de tamaño `τ` da `F(G) ≥ τ`.

Diez líneas de demostración, no la encontré en la literatura, y es citable como lema
independiente: dice que **la similitud de vecindades favorece la regularidad**, lo cual
además corrige la intuición inicial de este programa (los gemelos no eran el obstáculo).

**Observación sobre el valor parcial.** El Caso A solo ya dice algo no trivial: *todo grafo
con `τ` vértices mutuamente `s`-cercanos tiene `F ≥ (τ−1)/(2(s+1))`*. Es un enunciado
elemental, con demostración de diez líneas, que no encontré en la literatura y que puede
valer como observación independiente — por ejemplo, todo grafo con una clase de gemelos de
tamaño `τ` tiene `F ≥ τ` (Lema A1), y la versión robusta pierde sólo el factor `2(s+1)`.
