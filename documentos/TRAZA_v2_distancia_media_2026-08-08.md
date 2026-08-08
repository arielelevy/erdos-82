# (TRAZA) v2: la identidad de distancia media, y el steering como b-matching

**2026-08-08.** Continúa `TRAZA_plotkin_2026-08-08.md`. Tres avances: (1) una **identidad
elemental** que reemplaza a Plotkin con mejores constantes y da además un control por
vértice; (2) el análisis **por par**, con una obstrucción que **la normalización propia del
proyecto elimina gratis**; (3) el steering reformulado como **b-matching**, que es
estrictamente más débil que pedir swaps por par prescripto. Etiquetas:
**Probado / Estándar / Abierto**.

## 1. ★ La identidad de distancia media (Probado — y es de dos líneas)

> **Lema D.** Para todo grafo `G` de orden `m`, con `D(a,c) = |N(a) Δ N(c)|`:
> ```
> Σ_{(a,c) ordenados} D(a,c)  =  2·Σ_{j∈V} deg(j)·(m − deg(j))  ≤  m³/2 ,
> ```
> luego la **distancia de Hamming media entre filas de `A` es `≤ m/2`**, con igualdad si y
> sólo si todos los grados son `m/2`.
>
> *Prueba.* `D(a,c) = Σ_j |A_{aj} − A_{cj}|`; intercambiando el orden de suma, la columna `j`
> aporta `2·k_j(m−k_j)` con `k_j = deg(j)`, y `k(m−k) ≤ m²/4`. ∎

> **Corolario D1 (fracción de pares lejanos).** Para todo `x > 1/2`:
> `#\{pares con D ≥ x·m\} ≤ m²/(2x) < m²`. En particular una fracción `≥ 1 − 1/(2x) > 0` de
> los pares tiene `D < x·m`.

Esto **sustituye a Plotkin + Turán** en el Teorema T: mismo rol, prueba de dos líneas,
constantes mejores (`1 − 1/(2x)` contra `1/(2M(x))`), y sin teoría de códigos. Plotkin sigue
siendo más fuerte en su régimen (dice que **a lo sumo 2** vértices pueden estar mutuamente
lejos, no sólo que los pares son pocos): se conserva como herramienta complementaria.

> **Corolario D2 (vértices buenos).** Llamemos `a` **bueno** si `Σ_c D(a,c) ≤ (2/3)m²`. Por
> Markov sobre el Lema D, **al menos `m/4` vértices son buenos**, y para un `a` bueno y
> cualquier `x`: `#\{c : D(a,c) ≥ x·m\} ≤ (2/(3x))·m`.

Es el control **por vértice** que Plotkin no da, y es lo que hace falta para el análisis por
par (§3).

> **Observación.** La igualdad en el Lema D se alcanza exactamente en los hosts
> **regulares de grado `m/2`** — o sea el caso extremal de este lema es precisamente donde el
> proyecto sabe que vive la dificultad. Coherente, y avisa que las constantes no se pueden
> mejorar sin usar más estructura.

## 2. Teorema T v2 (Probado, constantes limpias)

> **Teorema T v2.** Sea `c < 1`, `y = c·log₂ m`, `x_f = 1 − 2^{−1/c} > 1/2`. Entonces para
> todo `G` de orden `m` grande vale al menos una:
> 1. `F(G) ≥ η·m` con `η = η(c) > 0` — caso de gemelos exactos, vía **Lema A1**;
> 2. `E_S[Z(S)] = Ω(y²)`, con `Z(S)` el número de 1-swaps de `S`.
>
> *Prueba.* Igual que T, con el Corolario D1 en lugar de Plotkin+Turán: una fracción
> `≥ 1 − 1/(2x_f)` de los pares tiene `D < x_f m`; si la mitad de ellos son gemelos exactos,
> `Σ τ_i² = Ω(m²)` ⟹ `max τ_i = Ω(m)` ⟹ caso 1; si no, los pares con `1 ≤ D < x_f m` aportan
> `ψ ≥ 1/(2m)` cada uno al primer momento `(†)`, y `E[Z] = Ω(y²)`. ∎

## 3. El análisis por par: una obstrucción, y la normalización que la borra

Para el steering hace falta, dado `S` y un par `(a,b) ⊆ S`, un testigo `c ∉ S` con
`N(c) ∩ (S∖a)` igual a `N(a) ∩ (S∖a)` salvo en `b`. Condicionando en `a, b ∈ S`:

```
E[Z_{a,b} | a,b ∈ S]  =  (1−o(1))·Σ_{c : b ∈ Δ_{ac}} (1 − x_{ac})^{y−2} .          (‡)
```

Dos factores, y cada uno tiene su historia:

**(i) El conjunto de testigos candidatos.** `#\{c : b ∈ Δ_{ac}\}` es `deg(b)` si `a ≁ b`, y
`m−1−deg(b)` si `a ~ b`. Y la **dirección** del movimiento queda atada a eso: subir el grado
de `b` exige `a ≁ b` y `c ~ b` (o sea `≈ deg(b)` testigos), bajarlo exige lo contrario.

> ⚠ **Obstrucción**: en un host con grados muy dispares, un `b` de grado chico tiene pocos
> testigos para **subir**, que es justo lo que un vértice deficiente necesita.
>
> ✅ **Y se borra gratis con la normalización del proyecto** (MAPA §4, (N1)+(N2)): #82 es
> **equivalente** a #82 restringido a grafos casi-regulares y densos, así que **WLOG
> `deg(b) = Θ(m)` y `m−deg(b) = Θ(m)` para todo `b`** — los testigos candidatos son
> `Θ(m)` en las dos direcciones. La normalización, que se había construido para otra cosa,
> resuelve exactamente esta obstrucción.

**(ii) El peso por testigo.** `(1−x_{ac})^{y−2}` se muere si `x_{ac} → 1`. Por el
**Corolario D2**, si `a` es bueno entonces a lo sumo `(2/(3x_f))m` testigos son lejanos, y
los `Ω(m)` restantes tienen `x_{ac} < x_f`, o sea peso `≥ 2^{−1/c·(y−2)}·… = m^{−c·θ}` con
`θ < 1/c`: suficiente para que `(‡)` diverja cuando `c < 1`.

> **Consecuencia parcial (Probado).** Refinando el Corolario D2 con un segundo momento en
> vez de Markov crudo: sea `γ(a) = \#\{c : D(a,c) < x_f m\}/m`. El Lema D da
> `Σ_a (1−γ(a)) ≤ m/(2x_f) = (2/3)m`, o sea `E_a[γ] ≥ 1/3`: **en promedio, un tercio de los
> vértices está "cerca" de un vértice dado**. Y por Markov, `≥ m/5` vértices (los **ricos**)
> tienen `γ(a) ≥ 1/6`, o sea `≥ m/6` testigos cercanos. Para esos `a`, `(‡)` diverge.

### ⚠ Corrección al cierre (verificada en esta misma sesión)

Escribí arriba que la abundancia por par quedaba "probada módulo constantes". **Al hacer la
cuenta, las constantes NO cierran.** El problema es la **clausura**: para que el steering no
se salga del conjunto donde vale la abundancia, los testigos `c` que entran a `S` tienen que
ser también ricos. Eso exige que los `≥ γ(a)m` testigos cercanos **intersequen** al conjunto
rico, o sea `γ₀ + ρ(γ₀) > 1` con `ρ(γ₀) ≥ (1/3 − γ₀)/(1 − γ₀)` (Markov sobre `E[γ] ≥ 1/3`):

```
máx sobre γ₀ de  [ γ₀ + (1/3 − γ₀)/(1 − γ₀) ]  ≈  0.37   <   1.
```

**Falta un factor ≈ 3.** Y no es un descuido de constantes recuperable con Markov más fino:
`E[γ] ≥ 1/3` viene del Lema D, que es **ajustado** (igualdad en los `m/2`-regulares), y el
umbral `x_f ≈ 3/4` viene del primer momento y tampoco se mueve. Lo que haría falta es
**estructura**, no conteo: si un vértice `a` tiene pocos testigos cercanos, entonces `≥ f(a)m`
filas viven en una bola de Hamming de radio `m/4` alrededor de `\bar{N(a)}` — un
conglomerado enorme, pero de radio `m/2` entre sí, y ahí el Lema A2 pierde el factor `s` y
no dice nada. **Convertir ese conglomerado en estructura utilizable es el hueco real.**

## 4. ★ El steering es un problema de b-matching (la reformulación correcta)

Pedir "un swap para cada par prescripto" es **más de lo necesario**. Por el álgebra de §1 de
`SEED_algebra_swaps...`, cada movimiento suma `e_i + e_j` (o resta). Sea `Δ ∈ ℤ^S` el vector
de deficiencias (`Δ_v = r − deg_S(v)`) y `𝔄` el **grafo de disponibilidad** sobre `S`
(aristas = pares con al menos un swap disponible). Entonces:

> **Reformulación.** El steering llega a la regularidad si y sólo si `Δ` se realiza como
> secuencia de grados de un **multigrafo soportado en `𝔄`**. Condición clásica:
> Erdős–Gallai / Gale–Ryser (existencia de `b`-matching con grados prescriptos), que para
> `𝔄` de densidad constante y `Δ` con `Σ Δ_v` par y `max_v |Δ_v| ≤ Σ_{u≠v}|Δ_u|` está
> **satisfecha**.

Y los dos ingredientes ya están: `Σ Δ_v` par es la **paridad** (probada, y el move-set genera
exactamente ese subretículo); `𝔄` de densidad constante es el Teorema T v2 caso 2
(`Ω(y²)` swaps sobre `y²` pares) **más** la abundancia por par de §3, que da `𝔄` **completo**.

⚠ Lo que falta para cerrar, y es de naturaleza dinámica, no combinatoria: cada movimiento
**cambia `S`** (sale `u`, entra `v`), así que `𝔄` se recalcula en cada paso. Hace falta que la
propiedad "todos los vértices de `S` son buenos" se **preserve** a lo largo del camino
(`O(y^{3/2})` pasos) — o elegir los testigos `v` dentro del conjunto de buenos, que tiene
`≥ m/4` elementos y por lo tanto no se agota. **Ése es el último enunciado.**

## 5. Estado

```
Lema D (distancia media ≤ m/2)        PROBADO — reemplaza Plotkin, 2 líneas, mejores constantes
Vértices ricos (m/5 con γ ≥ 1/6)      PROBADO — control por vértice que Plotkin no da
Teorema T v2                          PROBADO — F ≥ ηm  o  E[Z] = Ω(y²), para todo c < 1
Obstrucción de direcciones            BORRADA por (N1)+(N2) del proyecto (WLOG casi-regular)
Steering = b-matching en 𝔄            REFORMULACIÓN correcta (Erdős–Gallai/Gale–Ryser)
Clausura del steering (testigos ricos) ⚠ ABIERTO — el conteo falla por factor ≈3; pide ESTRUCTURA
```

**Lo que se ganó, sin inflarlo**: el primer momento de swaps + Lema D + Lema A1 dan un
**teorema de dicotomía probado** (T v2), la reformulación del steering como b-matching es la
correcta, y dos piezas viejas del proyecto encontraron su uso real — la **normalización
(N1)+(N2)** (construida para el bootstrap) borra la obstrucción de direcciones, y el **Lema
A1** (una curiosidad elemental) mata el extremo gemelo con `F ≥ ηm` lineal.

**Lo que NO se ganó**: la clausura. El conteo se queda a un factor ≈3 y el Lema D es ajustado,
así que cerrar (RAM) por esta vía necesita explotar la **estructura** del conglomerado en la
bola de radio `m/4` — que es exactamente el tipo de objeto que el Lema A2 no sabe usar. Es un
hueco identificado y cuantificado, no un detalle técnico.
