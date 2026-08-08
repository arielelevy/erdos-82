# (TRAZA): la dicotomía cierra con Plotkin + Lema A1 — teorema, y el hueco que queda

**2026-08-08.** Ataque a (TRAZA) (`SEED_algebra_swaps_y_tres_topes_2026-08-08.md` §6).
**Resultado: probado que el adversario NO puede evitar los 1-swaps** — o tiene `F` lineal.
La herramienta que lo cierra es la **cota de Plotkin** (teoría de códigos), que no estaba en
el catálogo del proyecto. Etiquetas: **Probado / Estándar / Abierto**.

Notación: `D_{uv} = |N(u) Δ N(v) ∖ \{u,v\}| ∈ [0, m−2]`, `x_{uv} = D_{uv}/m`,
`y = c·log₂ m` con **`c < 1`**, `S` uniforme de tamaño `y`.

## 1. El primer momento de los 1-swaps (Probado)

Un 1-swap de `S` es `(u ∈ S, v ∉ S)` con `|Δ_{uv} ∩ (S∖\{u\})| = 1`. Como el conteo es una
**suma sobre pares**, tiene primer momento — a diferencia de "¿es `S` regular?", que no lo
tiene. Con `Z(S) = #\{1\text{-swaps de } S\}`:

```
E[Z] = Σ_{(u,v)} P(u∈S, v∉S) · P(|Δ_{uv} ∩ (S∖u)| = 1 | ·)
     = (y(y−1)/m)·(1−o(1))·Σ_{(u,v)} ψ(x_{uv}),      ψ(x) := x(1−x)^{y−2}        (†)
```

*(La probabilidad interna es hipergeométrica; `ψ` es su forma binomial, válida con error
`1+O(y²/m)` — estándar. Los dos coordenadas `u,v` omitidas mueven `D` en `≤ 2`: absorbido en
las constantes.)*

`ψ` es unimodal, máxima en `x ≈ 1/y`, y **se anula en los dos extremos**: `x → 0` (gemelos)
y `x → 1` (anti-gemelos). Luego, para matar los swaps, el adversario debe empujar
**casi todos** los pares a uno de los dos extremos. Los dos extremos tienen dueño:

## 2. El extremo lejano lo mata PLOTKIN (Probado)

> **Cota de Plotkin.** Un código binario de longitud `n` con distancia mínima `d > n/2` tiene
> a lo sumo `M ≤ 2⌊d/(2d−n)⌋` palabras.

Las filas de la matriz de adyacencia son `m` palabras de longitud `m`. Fijado un umbral
`x_f > 1/2`, el conjunto de pares con `D ≥ x_f·m` forma un grafo `𝔉` ("lejano") **sin
`K_{M+1}`**, con `M = M(x_f) = 2⌊x_f/(2x_f−1)⌋` constante: si hubiera `M+1` vértices
mutuamente a distancia `≥ x_f m`, serían un código que viola Plotkin. Por **Turán**:

```
#\{pares lejanos\}  ≤  (1 − 1/M)·m²/2 .
```

> **Corolario (Probado).** Al menos `m²/(2M)` pares tienen `D < x_f·m`. **El extremo lejano
> no puede contener a casi todos los pares** — y esto vale para **cualquier** umbral
> `x_f > 1/2`, con `M` constante.

## 3. El extremo cercano lo mata el Lema A1 (Probado)

Los pares con `D = 0` son **gemelos exactos**. Si `N_0 ≥ βm²` pares son gemelos, entonces con
`τ_i` los tamaños de las clases: `Σ_i τ_i² ≥ 2βm²` y `Σ_i τ_i = m`, luego
`max_i τ_i ≥ 2βm`. Por el **Lema A1** del proyecto (clase de gemelos exactos ⟹ es clique o
independiente ⟹ todo subconjunto es regular):

```
F(G) ≥ 2β·m   —   lineal en m, muchísimo más que y.
```

## 4. El teorema (Probado)

> **Teorema T.** Para todo `c < 1` existen `η = η(c) > 0` y `m₀` tales que para todo grafo
> `G` de orden `m ≥ m₀`, con `y = c·log₂ m`, vale **al menos una**:
>
> 1. `F(G) ≥ η·m` (caso gemelo), o
> 2. `E_S[Z(S)] = Ω(η·y²)` — y en particular **existe `S` de tamaño `y` con `Ω(y²)`
>    1-swaps disponibles**.

*Prueba.* Elegir `η > 0` con `c·(1 + 2η/\ln 2) < 1` (posible **porque `c < 1`**) y umbral
`x_f = ½ + η > ½`. Por §2 con `M = M(x_f)`, al menos `m²/(2M)` pares tienen `D < x_f m`.
Partirlos:

- si al menos la mitad son gemelos exactos, §3 con `β = 1/(8M)` da `F ≥ m/(4M)`: caso 1;
- si no, hay `≥ m²/(8M)` pares con `1 ≤ D < x_f·m`. Para ellos
  `ψ(x) ≥ \min\{ψ(1/m), ψ(x_f)\}`. Ahora `ψ(1/m) = (1/m)(1−1/m)^{y−2} ≥ 1/(2m)` y
  `ψ(x_f) = (½+η)(½−η)^{y−2} ≥ m^{−c(1+2η/\ln 2)} \gg 1/m` por la elección de `η`. Luego el
  mínimo es `≥ 1/(2m)` y
  ```
  Σ ψ ≥ (m²/(8M))·(1/(2m)) = m/(16M)   ⟹   E[Z] ≥ (y²/m)·m/(16M)·(1−o(1)) = Ω(y²/M).
  ```
  Caso 2. ∎

**Coherencia con el teorema de umbral**: la prueba necesita exactamente **`c < 1`** — el
mismo umbral que la cuenta de disponibilidad de swaps (`RAM_umbral_swaps`, §3, probado y
medido). Los dos resultados, obtenidos por caminos independientes (uno por conteo directo en
hosts random-like, el otro por Plotkin en el peor caso), **ponen la frontera en el mismo
lugar**.

## 5. Qué queda, dicho con precisión (Abierto)

El Teorema T da **muchos** swaps para **algún** `S`. El steering de §1 de
`SEED_algebra_swaps...` necesita más:

> **(PASO)** A lo largo del camino de steering (`O(y·\text{spread}) = O(y^{3/2})` movimientos),
> en cada `S` visitado tiene que haber un 1-swap **con el par `(u,w)` prescripto** y en la
> dirección requerida.

Tres razones para pensar que (PASO) es alcanzable con esta misma técnica, y una para dudar:

- El Teorema T se aplica a **cada** `S` visitado (es un enunciado sobre el host, no sobre un
  `S` particular): lo que da es `E_S[Z] = Ω(y²)`, o sea abundancia **en promedio**. Falta
  pasar de promedio a **uniforme sobre los `S` visitados**.
- El caso 1 del teorema (`F ≥ ηm`) es **absurdamente** más fuerte que lo que se necesita, así
  que hay un margen enorme para gastar en refinamientos del caso gemelo (p. ej. clases de
  casi-gemelos vía Lema A2, no sólo exactos).
- Con `Ω(y²)` swaps y `y²` pares `(u,w)` posibles, el conteo está **justo** en el borde: la
  versión promediada dice "un swap por par", que es exactamente lo que el steering pide. Es
  un indicio de que la técnica está calibrada, no sobrada.
- ⚠ La duda: el adversario podría concentrar los `Ω(y²)` swaps en pocos pares `(u,w)`. Para
  excluirlo hace falta un primer momento **por par**, o sea
  `E_S[Z_{u,w}(S)] > 0` para todos los pares — y ahí el conteo se divide por `y²`, dejando
  `Ω(1)` sin margen. **Es el punto exacto donde el argumento hay que afinar.**

## 6. Estado

```
Primer momento de swaps (†)        PROBADO — el conteo de swaps SÍ tiene primer momento
Extremo lejano                     PROBADO por PLOTKIN + Turán (para todo x_f > ½)   ← herramienta nueva
Extremo cercano                    PROBADO por Lema A1 (da F ≥ ηm, linealísimo)
Teorema T                          PROBADO: F ≥ ηm  o  E[Z] = Ω(y²), para todo c < 1
(PASO) → (RAM)                     ABIERTO: pasar de abundancia promedio a por-par
```

**Lo que se ganó**: (TRAZA) dejó de ser una conjetura sobre trazas y pasó a ser un **teorema
de dicotomía probado** (Plotkin/Turán/A1), con el hueco reducido a un enunciado de
**uniformidad** — de "muchos swaps en promedio" a "el swap que hace falta, cuando hace
falta". Y el umbral `c < 1` apareció por segunda vez, desde una dirección independiente.

**Herramienta nueva para el catálogo**: la **cota de Plotkin** (y con ella el punto de vista
de teoría de códigos sobre las filas de `A`). Es lo que convierte "las vecindades no pueden
estar todas lejos entre sí" en un enunciado cuantitativo con constantes explícitas — algo que
el proyecto venía necesitando desde el Lema A2 y no tenía.
