# 85 · Refutador: grafos primos lejos de toda estructura modular · 24/12/2026

**Resumen.** El núcleo es verdadero tal como está, pero por vacuidad: para `n` grande ningún grafo cumple la
hipótesis. La reparación con módulos lineales es equivalente a sacar la hipótesis de lejanía, así que tampoco
aporta. Queda viva una versión con distancia relativa (R3), que no refuto ni pruebo. Sin gate.

## 1. El núcleo con cuantificadores

**(N)** Para todo `δ > 0` y todo `0 < ε < 1` existe `c = c(δ,ε) > 0` tal que, para todo `n ≥ 2` y todo grafo primo
`G` de `n` vértices: si `|E(G) Δ E(G')| ≥ δn²` para todo `G'` sobre `V(G)` con un módulo de tamaño en
`[n^ε, n − n^ε]`, entonces `F(G) ≥ n^c`.

**Costo.** Para `M ⊂ V`, volver módulo a `M` cuesta exactamente
`cost(M) = Σ_{v∉M} min(d_M(v), |M| − d_M(v)) ≤ |M|(n − |M|)/2`. La hipótesis de (N) es `cost(M) ≥ δn²` para todo
`M` con tamaño en la ventana.

**Proposición 1. PROBADO: (N) vale por vacuidad.** Si `n ≥ 4^{1/(1−ε)}`, el conjunto `M` de tamaño `⌈n^ε⌉` cae en la
ventana, porque `2n^ε ≤ n/2`. Además `cost(M) ≤ ⌈n^ε⌉·n/2 ≤ n^{1+ε}`. Si también `n > δ^{−1/(1−ε)}`, eso es menor que
`δn²` y **ningún** grafo, primo o no, cumple la hipótesis. Para los `n ≤ n₀ = max(4, 1/δ)^{1/(1−ε)}` restantes
alcanza `F ≥ 2`, con `c = min(1, log 2/log n₀)`. ∎

El defecto es de escala: tocar un conjunto de `n^ε` vértices cuesta `o(n²)`. (N) no dice nada de ningún grafo grande y
no puede dar una potencia. No hay contraejemplo que buscar: `G(n,½)`, Paley, etc. tampoco cumplen la hipótesis.

## 2. Primera reparación: módulos de tamaño lineal

**(R2)(η,δ)**: existe `c > 0` tal que todo primo `H` de `N ≥ 2` vértices con `cost(M) ≥ δN²` para todo `M` con
`ηN ≤ |M| ≤ (1−η)N` tiene `F(H) ≥ N^c`.

**(P-pot)**: existe `c > 0` tal que todo primo `G` tiene `F(G) ≥ |G|^c`.

**Teorema 2. PROBADO (sin gate).** Para todo `0 < η ≤ ½` y `0 < δ ≤ η/10`, (R2)(η,δ) ⟺ (P-pot). La lejanía no
aporta nada: es gratis.

(⇐) es inmediata. Para (⇒), sea `G` primo de `s ≥ max(4, 8/η)` vértices. Sea `Q` el grafo de Paley de orden primo
`t ≡ 1 (mód 4)`, el menor con `t ≥ 64/η²`; `t` depende sólo de `η`. Sea `K = Q[G]`, con copias `G_1,…,G_t`, y sea `H`
el resultado de agregar a cada copia un vértice `a_i` adyacente **sólo** a un vértice `b_i ∈ G_i`. `N = t(s+1)`.

**(a) `F(H) ≤ 2t(F(G)+1)`.** Sea `H[U]` regular.
- Si `U` contiene algún `a_i`, el grado es ≤ 1 y `|U| ≤ 2α(H) ≤ 2(tα(G) + t)`.
- Si no, `U ⊂ K`. Los vértices de `U ∩ G_i` tienen el mismo grado hacia afuera de `G_i`, así que `G[U ∩ G_i]` es
  regular y `|U| ≤ tF(G)`.

**(b) `H` es primo.** Sea `M` un módulo con `2 ≤ |M| < N`.
- *`b_i ∈ M`, `a_i ∉ M`*: `a_i` debería ser adyacente a todo `M`, y sólo lo es a `b_i`. Imposible.
- *`a_i ∈ M`, `b_i ∉ M`*: ningún vértice fuera de `M` salvo `b_i` tiene vecinos en `M`, y todo `M` es adyacente a
  `b_i`. `M' = M∖{a_i}` es no vacío y está en `K`, porque el único pendiente vecino de `b_i` es `a_i`. En `K − b_i`,
  `M'` no tiene vecinos afuera. `K − b_i` es conexo (`Q` lo es y todas las partes siguen no vacías), luego
  `M' = K − b_i` y `b_i` domina a `G_i`: contradice que `G` es primo.
- *`a_i, b_i ∈ M`*: todo vértice de afuera es no adyacente a `a_i`, luego no adyacente a `b_i`; así `N(b_i) ⊂ M`. Eso
  incluye `G_j` entero para `j ~ i`, en particular `b_j`; por el primer caso `a_j ∈ M`. Por conexión de `Q`, `M` es todo.
- *Ningún `a_i` ni `b_i` en `M`*: `M ∩ G_i` es módulo de `G_i` y no es todo, luego tiene a lo sumo un vértice. Hay
  `x ∈ M ∩ G_i` e `y ∈ M ∩ G_j` con `i ≠ j`. Todo `z ∈ G_i ∖ {x}` ve a `y` según `ij`, igual para todo `z`; así `x` es
  adyacente a todo o a nada de `G_i`. Imposible en un primo de orden ≥ 4.

**(c) `H` está lejos.** Sea `ηN ≤ |M_H| ≤ (1−η)N`, `M = M_H ∩ K`, `x_i = |M ∩ G_i|/s` y `X = Σx_i`. Sea `S` la matriz ±1
de `Q` con diagonal nula: `S_{ij} = 1` si `ij ∈ E(Q)` y `−1` si no; `‖S‖ = √t`. Para `v ∈ G_j ∖ M`,
`| 2d_M(v) − |M| | ≤ s(|(Sx)_j| + x_j)`. Sumando sobre los `(1−x_j)s` vértices de cada parte,

`cost(M) ≥ (s²/2)[(t−X)X − t/4 − ‖Sx‖₁]`, con `‖Sx‖₁ ≤ √t·√t·√X ≤ t^{3/2}`.

Los pendientes corren `X/t` a lo sumo `1/s` fuera de `[η, 1−η]`. Entonces
`cost ≥ ((st)²/2)[η(1−η) − 1/s − 1/t − t^{−1/2}] ≥ ((st)²/2)·η(½ − ⅛ − 1/128 − ⅛) ≥ 0,12·η(st)²`.
Como `N² ≤ (17/16)²(st)²`, `cost ≥ ηN²/10`.

**(d) Conclusión.** (R2) aplicada a `H` da `F(G) ≥ N^c/(2t) − 1`, así que `F(G) ≥ s^c/(4t)` (si `N^c ≥ 4t`, por
`N^c/(2t) − 1 ≥ N^c/(4t)`; si no, el lado derecho es < 1). Con `t = t(η)` fijo, `F(G) ≥ s^{c/2}` si
`s^{c/2} ≥ 4t`. Los `s` que quedan son finitos y se cubren con `F ≥ 2` achicando `c`. ∎

**Corolario 3. PROBADO.** Sin la palabra «primo», (R2)(η,δ) equivale a que exista `c > 0` con `F(n) ≥ n^c` para todo
`n ≥ 2`: el mismo argumento con `H = Q[G]`, sin pendientes, y `G` arbitrario.

⟹ Con módulos lineales la ruta es circular: probar (R2) es probar la cota de potencia en todos los primos. Tampoco se
puede refutar (R2) sin refutar (P-pot).

## 3. Segunda reparación: distancia relativa

**(R3)(ε,δ)**: existe `c > 0` tal que todo primo `G` de `n` vértices con `cost(M) ≥ δ|M|(n−|M|)` para todo `M` con
`n^ε ≤ |M| ≤ n − n^ε` tiene `F(G) ≥ n^c`. **ABIERTO.** El filtro de §2 no la alcanza: en `Q[G]` con `|G| ≥ N^ε` cada
copia es un módulo de la ventana con costo ≤ 1. Si `|G| < N^ε`, el que tiene que tener `F` chico es `Q`.

**Proposición 4. PROBADO (sin gate): el ruido da la hipótesis.** Sean `0 < δ ≤ ½`, `0 < ε < 1`, `G` cualquier grafo de
`n` vértices y `G_δ` el que resulta de cambiar cada par con probabilidad `δ`, independientes. Con probabilidad `1 − o(1)`,
uniforme en `G`, `G_δ` es primo y `cost(M) ≥ (δ/4)|M|(n−|M|)` en toda la ventana.

*Prueba.* Cada par es arista con probabilidad en `[δ, 1−δ]`. Con `m = |M|` y `v ∉ M`, Chernoff da
`min(d_M(v), m − d_M(v)) ≥ δm/2` salvo probabilidad `≤ 2e^{−δm/8}`, independiente entre los `v`. Que falle más de la mitad
de los `r = n − m` tiene probabilidad `≤ 2^r(2e^{−δm/8})^{r/2}`. Hay a lo sumo `n^{min(m,r)}` conjuntos y
`mr ≥ min(m,r)·n/2`; como `m, r ≥ n^ε`, la suma tiende a 0. Primalidad: `M` es módulo con probabilidad
`≤ (2(1−δ)^m)^r`; además, para `m` chico, cada `v` deja de separar un par fijo de `M` con probabilidad
`≤ 1 − 2δ(1−δ)`, lo que da `≤ (1 − 2δ(1−δ))^r`. La suma sobre `2 ≤ m ≤ n−1` tiende a 0. ∎

**Consecuencia necesaria.** (R3)(ε, δ/4) implica **(Ruido)**: para todo `G`, `F(G_δ) ≥ n^c` con probabilidad `1 − o(1)`.
**ABIERTO.** Es el lugar natural para seguir atacando (R3): si (Ruido) falla, (R3) es falsa.

## 4. Candidatos del encargo

| Candidato | Qué pasa |
|---|---|
| `G(n,½)` | no cumple (N) para `n` grande; cumple (R3) (Prop. 4 con `δ = ½`). `F ≥ c√n` a.a.s. según la nota N (gate de un agente, no revisado acá). No refuta |
| `G ⊔ Ḡ` | tiene un módulo de tamaño `n/2`: a distancia 0. No entra en ninguna versión |
| `Q_t[G]` | es el entierro de §2 para módulos lineales; queda fuera de (R3) |
| Paley, circulantes primos | son regulares: `F = n`. No refutan |
| Incidencia (bipartitos) | `F ≥ α ≥ n/2`. No refutan |
| «Código-ventana» | **no probado**: no calculé su `F` ni su distancia relativa |

## 5. Entierros previos del repo
- **`review/2026-12-14/caminos/RAMA_E.md`, «Probado · E₀ equivale a #82, incluso con h = 0»** (leído). Es el entierro
  más cercano: con módulos de tamaño `√ln n`, muestra que la distancia mínima a la clase es `O(n ln n)` para **todo**
  grafo. La Prop. 1 es el mismo defecto con módulos de tamaño `n^ε`: distancia `O(n^{1+ε})`.
- **`MAPA.md`, «Filtro desarrollado en B §11»** (leído): usa `H = Q_t[G]` con `F(H) ≤ 2tF(G)` para mostrar que una
  mejora LP uniforme ya implica #82. El Teorema 2 usa la misma sustitución; acá se agregan los pendientes, que
  devuelven la primalidad, y la cota de distancia.
- **`review/enjambre/06_potencia_estructura_bajo_F_chico.md` §3.1** (leído; ese informe no tiene gate): con `F < n^c`
  la cota de ancho modular sólo fuerza un cociente primo de orden constante en `n`. Por eso (P-pot) no da sola la meta.
- **`historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` §2** (leído): ninguna de las 4 obstrucciones es sobre lejanía
  modular (incremento de densidad, cancelación de signos, pivotes + increment, quitar (H1)), y tampoco lo son las
  herramientas que nombra la lista. No hay ahí un entierro directo de este núcleo.

## 6. La forma más débil que todavía daría `n^c`

- Para **todos** los grafos: (R2) sin «primo», con un solo par `(η, δ)`, `δ ≤ η/10`. Por el Corolario 3 es equivalente a
  la meta. No es un escalón.
- Para **primos**: (R2) con un solo par, equivalente a (P-pot). Que (P-pot) dé `F(n) ≥ n^c` en todos los grafos queda
  **ABIERTO** acá: la reducción a primos de `MAPA.md` (tanda 2) trabaja con `F ≤ K log n`, no con `F < n^c`.
- (R3) es la única no filtrada, pero sola **no** da la meta: falta tratar los grafos con un `M` de costo relativo chico.

## 7. Controles (segundos, un núcleo; no prueban asintótica)

- Primalidad de `H`: 300 casos al azar, 0 fallas.
- `F(H) ≤ 2t(F(G)+1)` por fuerza bruta: 12 casos, 0 fallas.
- Costo en `Paley_t[G]`: 6 uniones de copias enteras al azar por orden, `t = 101, 401, 1601`; el costo supera la cota por `0,0426`,
  `0,0198` y `0,0096` (en unidades de `n²`).

```python
# H = Q[G] + un pendiente a_i en b_i de cada copia. Controla primalidad, F(H) <= 2t(F(G)+1) y costo modular.
import random
def path(n): return [[abs(i-j)==1 for j in range(n)] for i in range(n)]
def cyc(n): return [[(i-j)%n in (1,n-1) for j in range(n)] for i in range(n)]
def paley(p):
    R={x*x%p for x in range(1,p)}; return [[(i-j)%p in R for j in range(p)] for i in range(p)]
def build(Q,G,b=0):
    t,s=len(Q),len(G); n=t*s+t; A=[[False]*n for _ in range(n)]
    for i in range(t):
        for j in range(t):
            for x in range(s):
                for y in range(s): A[i*s+x][j*s+y]= G[x][y] if i==j else Q[i][j]
        A[t*s+i][i*s+b]=A[i*s+b][t*s+i]=True
    return A
def prime(A):
    n=len(A)
    for u in range(n):
        for v in range(u):
            M={u,v}; ch=True
            while ch:
                ch=False
                for w in range(n):
                    if w not in M and len({A[w][m] for m in M})>1: M.add(w); ch=True
            if len(M)<n: return False
    return True
def F(A):
    n=len(A); N=[sum(1<<j for j in range(n) if A[i][j]) for i in range(n)]; best=0
    for U in range(1,1<<n):
        k=bin(U).count('1')
        if k>best and len({bin(N[i]&U).count('1') for i in range(n) if U>>i&1})==1: best=k
    return best
def rnd(n):
    A=[[False]*n for _ in range(n)]
    for i in range(n):
        for j in range(i): A[i][j]=A[j][i]=random.random()<.5
    return A
def rprime(ns):
    while True:
        G=rnd(random.choice(ns))
        if prime(G): return G
random.seed(85); bad=0
for _ in range(300):
    G=rprime([4,5,6,7]); Q=random.choice([path(2),path(3),cyc(3),cyc(4),cyc(5),paley(13)])
    bad+= not prime(build(Q,G,random.randrange(len(G))))
print('primalidad: 300 casos, fallas',bad)
r=[]
for _ in range(12):
    G=rprime([4,5,6]); Q=path(2) if len(G)>4 else random.choice([path(2),path(3),cyc(3)])
    r.append((F(build(Q,G,random.randrange(len(G)))),2*len(Q)*(F(G)+1)))
print('(F(H), cota)',r,'fallas',sum(f>b for f,b in r))
for t in (101,401,1601):   # M = union de copias enteras; costo/n^2 menos la cota de 2(c)
    P=paley(t); mn=9
    for _ in range(6):
        X=random.uniform(.25,.75); x=[random.random()<X for _ in range(t)]; S=sum(x)
        c=sum(min(d,S-d) for j in range(t) if not x[j] for d in [sum(x[i] for i in range(t) if P[j][i])])
        mn=min(mn,c/t/t-(S/t*(1-S/t)-1/t-t**-.5)/2)
    print('t',t,'min(costo - cota) =',round(mn,4))
```

## Qué queda probado
Prop. 1 (vacuidad), Teorema 2, Corolario 3 y Prop. 4. En papel, de un solo agente, **sin gate**.

## Qué no
(R3), (Ruido), (P-pot) y el paso de (P-pot) a todos los grafos. No leí el informe 71: no estaba en mi carpeta, así que no hay cotejo con el frente que intenta la prueba.

## Primer paso que falla o falta
En (N), la escala: `δn²` contra un costo máximo `n^{1+ε}`. En (R2), la hipótesis se obtiene gratis con `Q[G]` y pendientes.

## Siguiente paso concreto
Descartar (N) y (R2) como rutas. Si se insiste, atacar (Ruido): decidir si `F(G_δ) ≥ n^c` para todo `G`.

ESTADO: CORTADO. El núcleo literal es verdadero sólo por vacuidad, su reparación lineal equivale a la cota de potencia para todos los primos, y la versión de distancia relativa (R3) queda abierta.
