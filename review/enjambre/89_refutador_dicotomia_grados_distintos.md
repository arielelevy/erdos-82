# Encargo 89 · Refutador: «muchos grados distintos o un regular grande»

24/12/2026 · frente 89 del enjambre (objetivo `17442acd`). Autor: una sesión de Claude Opus, sola, sin subagentes.
**Sin gate.** El informe 75 (la ruta) no estaba en mi carpeta: no lo leí. `~/howe82` no se usó.

`D(H)` = cantidad de grados distintos de `H`; `f(n)` = mínimo de `F` en `n` vértices.

## 0. Resumen

| # | Enunciado | Etiqueta |
|---|---|---|
| 1 | Sin cota inferior para `m`, la primera rama vale siempre (`m = 1`) | PROBADO: vacuo |
| 2 | `hom` chico no da `m^{1−ε}` grados distintos si `ε < 1/3`: en `G(n,½)`, a.a.s. todo inducido de orden `m ≥ 4` tiene `D ≤ 8 m^{2/3}(ln n)^{1/3}` | PROBADO (§2) |
| 3 | Para `ε < 1/3` y `c > 2/3` la dicotomía misma es falsa (testigo `G(n,½)`) | REFUTADO, dado KSW (§2) |
| 4 | Para `ε > 1/3` la dicotomía es cierta, incluso con «homogéneo» en vez de «regular» | PROBADO, dado Long–Ploscaru II, Teor. 1.2 (§3) |
| 5 | Para `ε > 1/3`, «la primera rama lleva a un regular `n^{c}`» **equivale** a `f(n) ≥ n^{c'}` | PROBADO, dado lo mismo (§3) |
| 6 | La primera rama no da nada por sí sola vía `hom`, y no da más que `2/3`: hay `H` de orden `m` con `D ≥ c₁m`, `hom ≤ C ln m` y `F ≤ 13 m^{2/3}(ln m)^{1/3}` | PROBADO (§4) |
| 6′ | «Primera rama ⇒ `F ≥ m^c`» es falsa para todo `ε` si `c > ½` | REFUTADO, dado AKS 1.4 (§4.2) |
| 7 | El lema estructural de la segunda rama (JKLY, Lema 8) es vacío para `ε < ½` | PROBADO, dado el enunciado (§5) |
| 8 | Dicotomía con `ε < 1/3` y algún `c > 0` | ABIERTO; las fuentes no la dan |

**Veredicto.** No sobrevive como ruta. Con `ε < 1/3` las pruebas citadas no dan la primera rama. Con `ε > 1/3` la
dicotomía es un teorema, y toda la dificultad de `n^c` queda, sin reducir, en la segunda implicación.
**Lo que no se refuta:** el enunciado con `c` existencial. Es equivalente a `f(n) ≥ n^{c'}` (§1), así que
refutarlo sería refutar la cota polinomial.

## 1. El núcleo con cuantificadores

Para `ε, δ, c ∈ (0,1)` y `n` grande:

- **A(ε,δ)** de `G`: hay un inducido `H` de orden `m ≥ n^δ` con `D(H) ≥ m^{1−ε}`.
- **Dic(ε,δ,c):** todo `G` de `n` vértices cumple A(ε,δ) o `F(G) ≥ n^c`.
- **Sub(ε,c):** todo `H` de orden `m` (grande) con `D(H) ≥ m^{1−ε}` cumple `F(H) ≥ m^c`.

El núcleo es «existen `δ, c` con Dic y Sub». La condición `m ≥ n^δ` no está en el encargo y hace falta: sin ella
`m = 1` cumple A.

**PROBADO (lógica).** Para cada `ε`, el núcleo equivale a que exista `c' > 0` con `f(n) ≥ n^{c'}` para `n` grande.
(⇒) `f(n) ≥ min(n^c, n^{δc})`. (⇐) Con `f(n) ≥ n^{c'}`, Dic y Sub valen por la conclusión, sin usar A.
Lo que importa es, entonces, si alguna de las dos mitades es **más fácil** que el objetivo.

## 2. `ε < 1/3`: las pruebas citadas no dan la primera rama

**Lema 2.1 · PROBADO.** En `G(n,½)`, a.a.s., para todo `U` con `|U| = m ≥ 4`: `D(G[U]) ≤ 8 m^{2/3}(ln n)^{1/3}`.

*Prueba.* Sea `D = D(G[U])` y supongamos `D > 8 m^{2/3}(ln n)^{1/3}` (luego `D > 8`). Tomo un vértice por cada
grado. A distancia `< D/8` de `(m−1)/2` hay a lo sumo `D/4 + 1` enteros; quedan `≥ D/2` vértices, y
`≥ D/4` del mismo lado. Sea `A` un conjunto de ésos con `a = ⌈D/4⌉`. Entonces `Σ_{v∈A} deg_U(v) = 2e(A) + e(A, U∖A)` se aparta
de su media en `≥ aD/8`. Es una suma de Bernoullis independientes con pesos `≤ 2` y suma de cuadrados
`≤ 4C(a,2) + a(m−a) ≤ 2am`. Por Hoeffding, para `U`, `A` y lado fijos, la probabilidad es
`≤ exp(−2(aD/8)²/(2am)) = exp(−aD²/(64m)) ≤ exp(−D³/(256m)) ≤ exp(−2m ln n)`.
Hay `≤ 2·C(n,m)·2^m ≤ 2n^m` elecciones para `m ≥ 4`; la suma en `m` de `2n^{−m}` tiende a 0. ∎

**Corolario 2.2 · PROBADO.** Si `ε < 1/3`, en `G(n,½)` a.a.s. todo inducido con `D ≥ m^{1−ε}` tiene
`m ≤ max(3, (512 ln n)^{1/(1−3ε)})`. Así A(ε,δ) falla para todo `δ > 0`, con `hom ≤ 2 log₂ n`.

Por eso la implicación «`hom` chico ⇒ inducido con `m^{1−ε}` grados distintos» es **falsa** para `ε < 1/3` y todo `m`
polinomial, no sólo para `m = n`. El `2/3` de las fuentes es el tope verdadero, y no sube pasando a un `m` menor.

**Consecuencia para Dic.** `F(G(n,½)) = Θ(n^{2/3})` (Krivelevich–Sudakov–Wormald, dado por bueno): `G(n,½)` cae
en la segunda rama. Dic(ε,δ,c) es falsa si `ε < 1/3` y `c > 2/3`; para `c < 2/3` este testigo no la refuta. Para `c ≤ ½`,
refutarla exige un grafo con `F < n^{1/2}`, mejor que lo conocido (06 §1.7).

## 3. `ε > 1/3`: la dicotomía es un teorema, y Sub es el problema entero

Insumo (**leído por el informe 10, no por mí**): Long–Ploscaru, arXiv:2409.14134, Teor. 1.2: si `hom(G) ≤ √n`, hay
un inducido con `≥ (n²/hom(G))^{1/3} e^{−C(ln n)^{2/3}}` grados distintos.

**Proposición 3.1 · PROBADO, dado el insumo.** Sean `ε > 1/3` y `0 < c₀ < min(½, 3ε−1)`. Para `n` grande, todo `G` cumple
`hom(G) ≥ n^{c₀}`, o tiene un inducido `H` de orden `m ≥ n^{(2−c₀)/3−o(1)}` con `D(H) ≥ m^{1−ε}`.
*Prueba.* Si `hom < n^{c₀}`, el insumo da `D(H) ≥ n^{(2−c₀)/3−o(1)}`. Como `(2−c₀)/3 > 1−ε`, eso supera a
`n^{1−ε} ≥ m^{1−ε}`; y `m ≥ D(H)`. ∎

**Corolario 3.2 · PROBADO, dado el insumo.** Con `ε` y `c₀` como arriba, Sub(ε,c) implica
`f(n) ≥ min(n^{c₀}, n^{c(2−c₀)/3−o(1)})`. Al revés, `f(n) ≥ n^c` implica Sub(ε,c). Luego «existe `c > 0` con Sub(ε,c)»
equivale a «existe `c' > 0` con `f(n) ≥ n^{c'}`».

La hipótesis «muchos grados distintos» sale gratis en todo grafo con `hom < n^{c₀}`: no recorta el problema. Es el
mismo tipo de entierro que P9 del informe 42 §1 (Q_lin, Q_mult, P4): una equivalencia, no un escalón.

**Extensión 3.3 a `1/5 < ε ≤ 1/3` · PROBADO, dado el insumo.** Si vale Sub(ε,c) con `c > (1−3ε)/(1−ε)`, también
`f(n) ≥ n^{c'}` para algún `c' > 0`.
*Prueba.* `D(Q[H]) = D(Q)·D(H)`, porque el grado en `Q[H]` es `|H|·d_Q + d_H` con `d_H < |H|`. Sea `H` el inducido de 3.1,
con `D(H) ≥ n^θ`, donde `θ = (2−c₀)/3 − o(1)` se acerca a `2/3` si `c₀ → 0`. Sea `Q` un grafo de orden `r = ⌈n^η⌉` con
`D(Q) ≥ r/2` (un grafo umbral). Con `η > (1−ε−θ)/ε` se cumple `D(Q[H]) ≥ r n^θ/2 ≥ (rn)^{1−ε} ≥ |Q[H]|^{1−ε}`. Sub da
`r·F(H) ≥ F(Q[H]) ≥ (r n^θ)^c`, o sea `F(G) ≥ F(H) ≥ n^{c(η+θ)−η−o(1)}`. El exponente es positivo si `c > η/(η+θ)`, que
tiende a `(1−3ε)/(1−ε)`. ∎ El rango `ε > 1/5` es donde ese umbral queda por debajo de `½`.

## 4. La primera rama sola: qué no puede dar

**Lema 4.1 · PROBADO.** Sea `H` el grafo aleatorio en `[m]` con `P(ij) = 1/4 + (i+j)/(4m)` (entre 1/4 y 3/4), aristas
independientes. Con probabilidad acotada lejos de 0 (de hecho `≥ ½`, eligiendo `c₁`), para `m` grande:
(a) `D(H) ≥ c₁m`, (b) `hom(H) ≤ C ln m`, (c) `F(H) ≤ 13 m^{2/3}(ln m)^{1/3}`; `c₁` y `C` son absolutas.

*(a)* Para `i ≠ j`, `d_i − d_j` no depende de la arista `ij`; es suma de `2(m−2)` variables independientes de varianza
`≥ 3/16`, con media `(i−j)(m−2)/(4m)`. Partiéndola en dos mitades (una se aparta de su media en al menos la
mitad del desvío; la otra tiene átomos `≤ C/√m`), `P(d_i = d_j) ≤ (C/√m)·e^{−c(i−j)²/m}`. El número esperado de pares con igual
grado es `O(m)`. Por Markov y Cauchy–Schwarz, `D ≥ m²/(m + 2·#pares) ≥ c₁m` con probabilidad `≥ 3/4`.
*(b)* Primer momento: un `k`-conjunto es homogéneo con probabilidad `≤ 2(3/4)^{C(k,2)}`.
*(c)* Sea `S` regular inducido, `l = ⌊|S|/2⌋`, `L` y `U` sus `l` índices menores y mayores. Las aristas entre `L` y `U` se
cancelan en `Σ_L d = Σ_U d`, y queda `|e(U) − e(L)| ≤ l/2` (el término es del vértice mediano; 0 si `|S|` es par). Pero
`E[e(U) − e(L)] = ((l−1)/(4m))·(Σ_U i − Σ_L i) ≥ (l−1)l²/(4m) =: μ`. Si `l(l−1) ≥ 4m`, entonces `μ ≥ l` y hace falta un
desvío `≥ μ/2` en una suma de `l(l−1)` Bernoullis: probabilidad `≤ exp(−(l−1)l³/(32m²))`. Hay `≤ m^{2l}` pares `(L,U)`. Con
`l ≥ 6m^{2/3}(ln m)^{1/3}` el exponente supera `4l ln m` y la suma tiende a 0. ∎

**4.2 · PROBADO, dado AKS Teor. 1.4.** Sub(ε,c) es falsa para todo `ε` si `c > ½`. El grafo de AKS tiene aristas
independientes con probabilidad `p_i p_j`, `p_i = 1/4 + i/(2m)` (modelo según `historia/mapa_archivo_2026-08-15.md`), y
`F = O(√m log^{3/4} m)` a.a.s. La prueba de (a) vale igual: las probabilidades están en `[1/16, 9/16]`, las varianzas quedan
acotadas por abajo, y la media de `d_i − d_j` es `(p_i − p_j) Σ_{k≠i,j} p_k`, de orden `i − j`. Luego `D ≥ c₁m`.

**Lectura.** Grados distintos en cantidad **lineal** conviven con `hom` logarítmico: la primera rama no llega al
regular por homogéneos. Y los grafos de la mejor cota superior conocida (AKS) ya están en la primera rama con todo `ε`: tener muchos
grados distintos es lo que baja `F` ahí. Con 4.1 solo, sin citar a AKS, Sub cae para `c > 2/3`.

## 5. La segunda rama: el lema estructural es vacío donde se lo necesita

JKLY, Lema 8 (enunciado según el informe 10): si ningún inducido tiene `k` grados distintos, hay una partición en `≤ 4k`
clases con `|N(u) △ N(u')| ≤ 2¹¹k²` dentro de cada una. Con `k = N^{1−ε}` en un inducido de orden `N`, el radio es
`2¹¹N^{2−2ε} ≥ N` siempre que `ε ≤ ½`: **la conclusión es trivial** (PROBADO, aritmética). Para `ε > ½` no hace falta,
porque 3.1 ya da un homogéneo. Tener pocos grados distintos en **todos** los inducidos no aporta, por este camino, un regular.

## 6. Los otros testigos

| Testigo | Qué pasa |
|---|---|
| `G ⊔ Ḡ` | A se hereda del inducido `G`; `F(G ⊔ Ḡ) ≤ 2F(G)`. No separa nada |
| `Q_t[G]` | `D` es multiplicativo (3.3) y `F(Q[G]) ≤ \|Q\|F(G)`; es lo que usa 3.3 |
| Paley, circulantes primos | Son regulares: `F = n`, segunda rama trivial |
| Incidencia, bipartitos | `hom ≥ n/2`: segunda rama trivial |
| «Código-ventana» (`documentos/COLAe_A1_segundo_momento_2026-09-02.md` §4) | `W` y `V∖W`, de `n/2` vértices, inducen `G(n/2,½)`. Luego `hom ≤ 4 log₂ n` a.a.s., 3.1 lo pone en la primera rama si `ε > 1/3`, y `F(G) ≥ F(G[W]) = Ω(n^{2/3})` (KSW) lo pone en la segunda. No refuta nada |

## 7. Entierros y antecedentes en el repo

- `historia/mapa_secciones_4bis_4septies.md`, «Rama 8 — La dualidad de los `n^{2/3}`: **sin cerrar**»: es esta misma
  dicotomía, con el cruce en `t^{2/3}`. El Lema 2.1 prueba el lado superior de ese cruce en `G(n,½)`, con un `(ln n)^{1/3}` de más.
- `historia/estado_2026-08-01_completo.md` §1: «que un inducido tenga muchos no dice nada sobre que otro tenga uno solo».
- `review/enjambre/42_potencia_ruta_nueva.md` §1, puntos 1, 7 y 9: rutas que heredan de `hom`, diversidad de
  Bukh–Sudakov y equivalencias que no son escalones.
- `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` §0: ninguna ruta que herede de Ramsey pasa de `2 log₂ n`. La primera rama sale
  de `hom` chico, y 4.1 muestra que por ahí no se vuelve a un regular grande. Su §2 ya anota que el extremal de AKS es
  heterogéneo en grados. Ninguna de las 16 herramientas ni de las 4 obstrucciones de §2 es esta dicotomía: el entierro es nuevo.
- En `MAPA.md` hice sólo búsquedas por palabra; no encontré esta ruta.

## 8. La forma más débil

La forma más débil que da `n^c` es Sub(ε,c) con `ε` apenas mayor que `1/3` y cualquier `c > 0`: «todo `H` de orden `m` con
`≥ m^{2/3−η}` grados distintos tiene `F(H) ≥ m^c`». **No la refuto**, y por 3.2 no se puede refutar para `c` chico sin
refutar `f(n) ≥ n^{c'}`. Tampoco es más fácil: es equivalente. Dic con `ε < 1/3` queda ABIERTA.

## 9. Control chico

Corrido desde este mismo bloque, en segundos. Cero fallas en las dos identidades (multiplicatividad de `D`, usada en 3.3, y
cancelación de 4.1(c)). `D` es el del grafo entero, no el máximo sobre inducidos. A estos tamaños la cota 2.1 supera a
`m`, así que es vacía y la tabla no la contrasta. No prueba órdenes.

```
D(Q[H])=D(Q)D(H): 2000 ok
200 4.1 D/m [0.29, 0.3, 0.315] AKS D/m [0.295, 0.3, 0.295] G(m,1/2) D [31, 30, 34] cota 2.1 477
400 4.1 D/m [0.275, 0.29, 0.292] AKS D/m [0.275, 0.287, 0.273] G(m,1/2) D [52, 55, 47] cota 2.1 789
800 4.1 D/m [0.274, 0.276, 0.273] AKS D/m [0.281, 0.268, 0.273] G(m,1/2) D [75, 75, 74] cota 2.1 1299
1600 4.1 D/m [0.27, 0.266, 0.273] AKS D/m [0.265, 0.266, 0.26] G(m,1/2) D [114, 110, 110] cota 2.1 2130
regulares revisados 4245
```
```python
import random, math, itertools
random.seed(89)
def g(m,p):
    a=[0]*m
    for i in range(m):
        for j in range(i):
            if random.random()<p(i+1,j+1): a[i]|=1<<j; a[j]|=1<<i
    return a
D=lambda a:len({x.bit_count() for x in a})
def lex(q,h):
    k=len(h);r=[]
    for i in range(len(q)):
        for u in range(k):
            x=h[u]<<(i*k)
            for j in range(len(q)):
                if q[i]>>j&1: x|=((1<<k)-1)<<(j*k)
            r.append(x)
    return r
half=lambda i,j:.5
for _ in range(2000):
    q=g(random.randint(1,7),half);h=g(random.randint(1,7),half)
    assert D(lex(q,h))==D(q)*D(h)
print("D(Q[H])=D(Q)D(H): 2000 ok")
for m in (200,400,800,1600):
    q=lambda i:.25+i/(2*m)
    T=[[D(g(m,f)) for _ in range(3)] for f in (lambda i,j:.25+(i+j)/(4*m), lambda i,j:q(i)*q(j), half)]
    print(m,"4.1 D/m",[round(x/m,3) for x in T[0]],"AKS D/m",[round(x/m,3) for x in T[1]],
          "G(m,1/2) D",T[2],"cota 2.1",round(8*m**(2/3)*math.log(m)**(1/3)))
def reg(a):  # cancelacion de 4.1(c), exhaustivo sobre inducidos regulares
    m=len(a);c=0
    for s in range(1,1<<m):
        v=[i for i in range(m) if s>>i&1]
        if len({(a[i]&s).bit_count() for i in v})==1:
            l=len(v)//2;L=v[:l];U=v[len(v)-l:]
            e=lambda T:sum(a[x]>>y&1 for x,y in itertools.combinations(T,2))
            assert abs(e(U)-e(L))<=(l/2 if len(v)%2 else 0);c+=1
    return c
print("regulares revisados",sum(reg(g(12,lambda i,j:.25+(i+j)/48)) for _ in range(20)))
```

## 10. Cierre

**Qué queda probado** (sin gate). 2.1, 2.2, 4.1 y las equivalencias de §1. Dado Long–Ploscaru II: 3.1 a 3.3. Dado AKS 1.4: 4.2.

**Qué no.** Que Dic con `ε < 1/3` y `c` chico sea falsa. Tampoco que Sub sea falsa para algún `c ≤ ½`.

**Primer paso que falla.** «`hom` chico ⇒ inducido con `m^{1−ε}` grados distintos» falla en `G(n,½)` para `ε < 1/3`. Si se
relaja a `ε > 1/3`, el que falta es Sub, que es el objetivo.

**Siguiente paso concreto.** No seguir por la cantidad de grados distintos. Si se insiste, el único enunciado que no es una
reformulación probada es Dic con `ε < 1/3`: qué estructura tiene un `G` donde todo inducido de orden `m ≥ n^δ` tiene `< m^{1−ε}`
grados distintos. Ahí `G(n,½)` tiene que salir por la segunda rama, y el Lema 8 de JKLY no sirve.

**Fuentes.** Leído: los pasajes del repo citados. Dado por bueno, sin leer la fuente: Long–Ploscaru II (Teor. 1.2), JKLY
(Lema 8), KSW, y AKS Teor. 1.4 con su modelo.

ESTADO: REFUTADO — como ruta: para `ε < 1/3` la primera rama es falsa en `G(n,½)` y para `ε > 1/3` el paso «primera rama ⇒ regular» equivale a `f(n) ≥ n^{c'}` (dado Long–Ploscaru); el enunciado con `c` existencial no se refuta.
