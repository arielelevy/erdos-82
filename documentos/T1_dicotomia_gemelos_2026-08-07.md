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

> **Lema A2 (gemelos aproximados — Reducción).** Sea `T` con `dist(u,v) ≤ s` para todo
> `u,v ∈ T`, `|T| = τ`. Entonces existe `T' ⊆ T` con `|T'| ≥ τ/2` tal que `G[T']` tiene
> spread `≤ s` (es o casi-clique o casi-independiente). Combinado con la iteración de la
> §3, da un regular de orden `≥ (τ/2)^{2/3−o(1)}` si `s` es acotado.

**Estado**: A1 probado; A2 requiere la misma tecnología que T1 pero sobre `τ` en vez de
`m` — es una **reducción de tamaño**, útil sólo si `τ ≥ m^{1−o(1)}`.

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

## 6. Plan

1. **Lema A2** con constantes (autocontenido, sin tecnología nueva).
2. **Lema B1** para `G(m,1/2)` primero (donde las filas son dispersas por construcción):
   verificar que la inducción cierra en el caso donde ya sabemos la respuesta (KSW).
3. Cuantificar el umbral de la dicotomía (§4).
4. Ensamblar.
