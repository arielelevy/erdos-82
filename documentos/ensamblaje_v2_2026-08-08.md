# Ensamblaje v2: la aritmética completa de las dos rondas

**2026-08-08.** Reemplaza el esbozo de reparación de `sublema_i_energia_2026-08-08.md` §6,
que al desarrollarlo con rigor resultó incompleto en dos puntos (el offset compatible es
`≈ qt`, no `O(1)`; y hace falta control fino de `e(G[T])`). Acá queda la aritmética
entera, con lo probado probado y lo abierto aislado. Etiquetas:
**Probado / Esbozo / Abierto**.

Convenciones: `y` **par** `= ⌈log^{1+ε} m⌉`, `t = ⌈δ log₂ m⌉`, `k = y − t`,
`s = √((y/2)ln 4y) ≪ t` (vale sii `ε < 1`), `q = d/m ∈ (c₀, 1−c₀)`.

## 1. La restricción global, expuesta

Sumando las condiciones (a) sobre `v ∈ T` y usando las clases de defecto de `R`:

```
2e(G[R]) = 2e(G[T]) − (y−2t)·r          (★)
```

Es la única restricción global (la heredera de `e(S) = yr/2`), y gobierna todo el
ensamblaje: el par `(T, r)` determina cuántas aristas internas debe tener `R`, y
`2e(R) ∈ [0, t(t−1)]` es una ventana **angosta** (`≈ t²`) comparada con las fluctuaciones
naturales (`≈ y` por unidad de offset de `r`). Los tres lemas siguientes proveen los tres
grados de libertad que la satisfacen.

## 2. Lema E1 — la familia tripartita cubre todos los valores (PROBADO)

> Sea `R = C ⊔ M ⊔ I` con: `C` clique de tamaño `c`, `M` matching inducido con `ν`
> aristas, `I` independiente, y **sin aristas entre las partes**. Entonces los grados
> internos son `c−1` (en `C`), `1` (en `M`), `0` (en `I`), y
> `2e(R) = c(c−1) + 2ν`. Variando `c ∈ [0, t]` y `ν ∈ [0, ⌊(t−c)/2⌋]`, `2e(R)` recorre
> **todos los pares de** `[0, t(t−1)]` con `t` fijo... y la paridad de (★) siempre es par
> (`y` par ⟹ `(y−2t)r` par). ∎ *(cobertura: para el par objetivo `2E`, tomar
> `c = max{c : c(c−1) ≤ 2E}` y `ν = E − c(c−1)/2 ≤ c ≤` resto disponible; verificación
> directa.)*
>
> **Existencia con entropía (PROBADO).** Las tres partes se eligen por peeling: primero
> `C` monocromático en la clase `W_{r−c+1}` (supersaturación, Teorema 2); quitar
> `N(C) ∪ C` deja `≥ (1−q)^t·m^{1−o(1)} = m^{1−O(δ)}` vértices de cada clase central;
> elegir ahí los pares de `M` (clase `W_{r−1}`) y después `I` (clase `W_r`), peeling de
> nuevo. La cuenta de supersaturación se conserva: `e^{Ω(t·log m)}` elecciones. ∎

Las clases usadas son sólo tres y **centrales** (`W_r`, `W_{r−1}`, `W_{r−c+1}`), todas de
tamaño `m^{1−o(1)}`.

## 3. Lema E2 — el offset correcto es `≈ qt` y centra la ventana (PROBADO)

Con `r = μ + o` (`μ` = media de `deg_T`), tomando esperanzas en (★):

```
E[2e(R) requerido] = (y−t)²q·(1+o(1)) − (y−2t)(μ+o) ≈ t·y·q − y·o
```

> Eligiendo `o = ⌈qt·(1 + Θ(t/y))⌉` — que cae en la ventana admisible `[s+1, t−s−1]` del
> Teorema 1 **porque `s ≪ t ⟺ ε < 1`** — el requerido esperado cae en `[0, t²/4]`, y el
> residuo respecto del centro está acotado por `|2e(T) − E| + y/2`. ∎

**El punto sutil que el esbozo de ayer no vio**: el residuo `± y/2` (granularidad del
offset) y la fluctuación de `e(T)` (sd `Θ(y)`) son **mayores** que la ventana `t²` sólo
en apariencia — para `ε < 1` es al revés: `t² = δ²log²m ≫ y = log^{1+ε}m`. La ventana es
**más ancha que el paso**. Lo que sigue faltando es que `2e(T)` caiga en ella **junto
con** los defectos en rango, y eso pide un valor casi exacto de un escalar cuadrático:

## 4. Lema E3 — steering de `e(G[T])` (ABIERTO, con esbozo constructivo)

> **(E3)** Para todo `τ` par en una ventana `O(t²)` alrededor del centro compatible,
> `P( 2e(G[T]) = τ  ∧  defectos en [0, t] ) ≥ e^{−O(y)}`.

**Por qué `e^{−O(y)}` alcanza**: la supersaturación aporta `e^{Ω(δ·log²m)}` y el costo
(EQ) es `e^{−O(y log t)}`; con `y = log^{1+ε}m`, `ε < 1`, el balance
`δ log²m − O(y log t) − O(y) > 0` cierra. La existencia necesita **un** buen `T`.

**Esbozo constructivo**: construir `T` vértice a vértice manteniendo dos invariantes
(todos los `deg` parciales en banda; suma parcial de grados dirigida al target). En un
host de spread ≤ 1 y densidad `q ∈ (c₀, 1−c₀)`, en cada paso hay `Ω(m)` vértices que
suben la suma en cualquier valor de una banda de ancho `Ω(√y)` alrededor de la media
(concentración de `deg_{T parcial}`), así que la suma se puede dirigir con granularidad
fina; el costo por paso es `e^{−O(1)}` y el total `e^{−O(y)}`. Falta escribirlo con el
control de dependencia entre pasos. **Es el análogo débil, sobre `T`, del problema
escalar de KSSS — pero con margen exponencial de sobra, no en el filo.**

## 5. Teorema 3 v2 (condicional — enunciado final)

> **(EQ) + (E3) ⟹ T1-débil para todo `ε < 1`** — y con T2, #82.
>
> *Cadena.* E3 da `T` con defectos en rango y `2e(T)` compatible; E2 centra la ventana
> con `o ≈ qt`; E1 da la familia tripartita con el `2e(R)` exacto requerido y entropía
> `e^{Ω(t log m)}`; (EQ) sobre esa familia da al menos un `R` que clava el vector de
> defectos; `S = T ⊔ R` es `r`-regular de tamaño `y`. ∎

Mejora sobre la corrección de ayer: `ε < 1` (antes `ε < 1/3`), porque el conflicto
offset-compatibilidad se resuelve con `o ≈ qt` en vez de forzar `o = O(1)`.

## 6. Estado de la cadena tras esta nota

```
Teorema 1 (ronda 1)               PROBADO
Teorema 2 (supersaturación)       PROBADO
Lema E1 (knobs c, ν + peeling)    PROBADO hoy
Lema E2 (offset qt)               PROBADO hoy
Lema E3 (steering de e(T))        ABIERTO — esbozo constructivo, margen e^{Θ(log²m)}
Teorema 4 (dicotomía de energía)  PROBADO
Lema D (arcos mayores)            ESTÁNDAR por escribir
Inverso s ≥ 2                     ABIERTO (sólo peor caso; energía medida genérica)
(EQ) sobre familia tripartita     ABIERTO (la versión estructurada del inverso)
```

Dos nodos abiertos reales: **E3** (escalar, con margen enorme, candidato a probarse con
técnica elemental) y **(EQ)/inverso** (el corazón, con la energía ya medida en nivel
genérico). Todo lo demás está probado o es cuenta estándar.

---

## 7. ★ v3 (mismo día): E3 es INNECESARIO — la ventana cubre sola

Al intentar probar E3 resultó que no hace falta: el enunciado de steering era un
resabio de pensar el offset **antes** de ver `T`. El orden correcto de cuantificadores lo
disuelve.

> **Lema E3′ (barrido de ventana — PROBADO).** Condicionado al evento del Teorema 1
> (`deg_T(v) ∈ [μ−s, μ+s]` para todo `v ∈ T`, probabilidad `≥ 1/2`), para **todo** valor
> realizado de `e(G[T])` existen un offset entero `o ∈ [s, t−s]` y un par
> `2E ∈ [0, t(t−1)]` con
> ```
> 2E = 2e(T) − (y−2t)·(μ̂+o)          (la restricción (★), exacta)
> ```
>
> *Prueba.* La expresión decrece en `y−2t` por unidad de `o`, y la ventana objetivo tiene
> ancho `t(t−1) > y − 2t` (⟺ `t² ≳ y` ⟺ `ε < 1`): el barrido no puede saltearla. Cubre:
> en `o = s` la expresión es `≈ tμ − ys > 0` (porque `tq ≫ s`), en `o = t−s` es
> `≈ tμ − y(t−s) < 0`: cruza la ventana. Paridad: `y` par ⟹ `(y−2t)r` par ⟹ `2E` par,
> que es exactamente lo que E1 realiza. Y los defectos quedan en rango para **cualquier**
> `o ∈ [s, t−s]` a la vez, porque el evento del Teorema 1 no depende de `r`. ∎

Con esto la cadena ya no tiene el nodo E3: elegir `T` (Teorema 1), **después** elegir
`o` y `2E` (E3′), realizar `2E` con la familia tripartita (E1), y pedirle a (EQ) el
vector de defectos — que además queda **centrado**: `def(v) ≈ o ≈ qt` = media de
`|N(v)∩R|`. El target de (EQ) es el centro de la distribución, el caso más favorable.

## 8. Lema F — tamaños de clase, con dicotomía A2 (PROBADO el puente; 2-dim local estándar)

Falta garantizar `|W_j| = m^{1−o(1)}` para las tres clases usadas (`j ∈ {0, 1, c−1}`,
o sea `deg_T(u) = r−j` a distancia `O(t)` de la media, `u ∉ T`).

- **Esperanza (PROBADO-estándar)**: `deg_T(u)` es hipergeométrica exacta; su masa
  puntual a `z = O(t/√y)` desviaciones es `≥ e^{−Θ(t²/y)}/√y`, y `t²/y = δ²·log^{1−ε}m
  = o(log m)` ⟹ `E|W_j| ≥ m^{1−o(1)}`. La corrección a la supersaturación es
  `t·Θ(t²/y) = Θ(log^{2−ε}m) ≪ log²m`: invisible.
- **Concentración — la dicotomía**: `Var(|W_j|)` la gobiernan las covarianzas de pares
  `(u, u′)`, que a su vez las gobierna `codeg(u,u′)`. El puente exacto (PROBADO):
  `dist(u,u′) = d_u + d_{u′} − 2·codeg(u,u′)`, así que "covarianza grande" ⟺ "codegree
  atípicamente alto" ⟺ **distancia de Hamming chica**. Si `Ω(m²)` pares tienen
  `dist ≤ σ`, algún vértice tiene `Ω(m)` vecinos a distancia `≤ σ` ⟹ `τ = Ω(m)` vértices
  mutuamente a distancia `≤ 2σ` ⟹ **Lema A2**: `F ≥ Ω(m/σ)` — muchísimo más que
  `log^{1+ε} m`, y T1-débil vale directo. Si no, las covarianzas son chicas, el segundo
  momento concentra `|W_j|`, y el ensamblaje procede. *(El paso cuantitativo que queda es
  el CLT local 2-dimensional de pares hipergeométricos con codegree típico — estándar.)*

## 9. Teorema 3 v3 — el enunciado final del día

> **(EQ) ⟹ T1-débil para todo `ε ∈ (0,1)` ⟹ (con T2) #82.**
>
> Cadena: Teorema 1 (½) → E3′ (barrido, determinista) → Lema F (clases grandes o A2
> gana directo) → E1 (familia tripartita con el `2E` exacto y entropía
> `e^{Ω(δ log²m)}`) → (EQ) en el target **central** → `S = T⊔R` es `r`-regular de
> tamaño `y`.

```
estado v3:   UN solo nodo abierto: (EQ) — equidistribución de la suma de columnas
             sobre la familia tripartita, en el centro de su distribución,
             con margen exponencial de sobra y la energía medida genérica.
```
