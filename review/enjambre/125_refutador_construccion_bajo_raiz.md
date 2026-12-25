# Encargo 125 · Refutador: `F = o(√n)` en modelos con simetría

24/12/2026. Autor: un agente (Opus 5.6), sin subagentes, en dos sesiones (la primera se cortó por límite de uso).
**Sin gate.** `~/howe82` existe y no se usó: el encargo no toca la prueba formal.

Leído en el repo: los informes 07, 13 (salvo el final de su script), 36 (gate de 07) y los puntos 1 a 3 del 18. No abrí
ninguna fuente externa. KSW (arXiv:0808.2023, Teor. 1.1) y Burness–Guralnick se usan como los cita el informe 36.

## 0. Respuesta corta

Leído como «existe **algún** modelo con dependencia», el núcleo **no se mata con un argumento de simetría**: equivale a
`liminf f(n)/√n = 0`, que está abierto (§5). Lo que sí se mata es buena parte de los candidatos naturales:

| Candidato | Resultado | Etiqueta |
|---|---|---|
| Cayley, transitivos, regulares aleatorios, *lifts* de regulares | `F = n` | PROBADO (trivial: son regulares) |
| Grafo con partición equitativa de `t` celdas (p. ej. `t` órbitas) | `F ≥ n/t` | PROBADO (T1) |
| Transitivo de orden `m` menos un conjunto `W` | `F ≥ #O` para toda órbita `O` de un subgrupo con `#O·#W < m` | PROBADO (T2) |
| Geométrico de radio fijo en `ℝ^d`, **cualquier** conjunto de puntos | `F ≥ n/(2·9^d(⌊log₂n⌋+1))` | PROBADO (G1) |
| Geométrico uniforme en `[0,1]^d`, `d` fijo, cualquier radio `r(n)` | `F ≥ c_d·n` a.a.s. | PROBADO (G2) |
| Intersección de bolas de radios arbitrarios en `ℝ^d` | `F ≥ √(n/5^d)` | PROBADO (G3) |
| Tensorial `G₁×G₂`, factores arbitrarios | `F ≥` el mayor de los dos órdenes, `≥ √N` | PROBADO (P1) |
| Cartesiano de `t ≥ 2` factores arbitrarios de igual orden | `F ≥ N^{1−1/t} ≥ √N` | PROBADO (P2) |
| Fuerte, lexicográfico y cartesiano desbalanceado | hay ejemplo con `o(√N)` si y sólo si `liminf f(n)/√n = 0` | PROBADO la equivalencia (P3) |
| Circulante primo aleatorio menos un vértice; suma de Cayley aleatoria en `ℤ_p` | `F ≥ p^{1/3−o(1)}` a.a.s. | PROBADO dado KSW (C1); `√p` **ABIERTO** |
| Geométrico blando (probabilidad según la distancia), `D ≥ 2` | sólo `n^{2/(D+3)}` (B2 del informe 13) | `√n` **ABIERTO** |

## 1. Simetría exacta o casi exacta

**T1. PROBADO.** Para todo grafo `G` de `n` vértices y toda partición equitativa de `V(G)` en `t` celdas (cada vértice de
la celda `i` tiene el mismo número de vecinos en la celda `j`), `F(G) ≥ n/t`. *Prueba.* Cada celda induce un regular (caso
`i = j`) y alguna tiene `≥ n/t` vértices. ∎ Las órbitas de cualquier `K ≤ Aut(G)` son una partición equitativa.

*Consecuencia.* Si `F(G) = o(√n)`, todas las órbitas de `Aut(G)` tienen tamaño `o(√n)`, hay `ω(√n)` órbitas, y el
refinamiento de colores termina con `ω(√n)` clases. Una construcción bajo `√n` tiene que tener muy poca simetría exacta.

**T2. PROBADO.** Sean `R` transitivo en vértices de orden `m`, `W ⊂ V(R)` y `O` una órbita de un subgrupo `K ≤ Aut(R)`.
Si `|O|·|W| < m`, entonces `F(R − W) ≥ |O|`.
*Prueba.* Con `g` uniforme en `Aut(R)`, `g(x)` es uniforme en `V` para cada `x`, y `E|gO ∩ W| = |O||W|/m < 1`. Algún `gO`
evita `W`; es una órbita de `gKg⁻¹`, luego induce un regular. ∎ Es el principio O de 07, que es el caso `|W| = 1`.

- Si `m = p^a` y `1 ≤ |W| < m`, por el Lema 2.1 de 07 hay órbitas de todo tamaño `p^i ≤ m`, y `F(R − W) ≥ m/(p|W|)`. En
  un Cayley de `ℤ_2^{2k}`, `F(R − W) ≥ √m` para todo `|W| < √m`.
- Cayley sobre un grupo de orden compuesto, menos un vértice: `√m` (07, 2.4; gate 36, dado Burness–Guralnick).

**C0, dónde deja de valer. PROBADO.** Todo grafo `G` de `n ≥ 2` vértices es inducido de un circulante de orden `O(n²)`.
*Prueba.* Sea `q ≥ 3` primo con `n ≤ q ≤ 2n`, y `S = {2qa + (a² mod q) : 0 ≤ a < q} ⊂ [0, 2q²)`. Si dos sumas de dos
elementos de `S` coinciden, como los restos suman `< 2q` se obtiene `a+b = c+d` y `a²+b² ≡ c²+d² (mod q)`; con `q` impar,
`ab ≡ cd`, y `{a,b} = {c,d}`. Así `S` es de Sidon en `ℤ`, y también módulo todo `M > 4q²`: las sumas viven en `[0,4q²)` y
las diferencias en `(−2q²,2q²)`. Se pone `V(G) ⊂ S` y se toman como conexión las diferencias `±(x−y)` de las aristas; no
coinciden con las de las no-aristas. ∎ (Es la construcción de Erdős–Turán; la prueba está completa acá.)

Por eso «inducido de un Cayley» no restringe nada a densidad `≈ m^{−1/2}`, y T2 sirve cuando se borra poco. En el medio,
por ejemplo una mitad aleatoria de un Cayley: **ABIERTO**.

## 2. Geométricos

Para `X ⊂ ℝ^d` finito, `G(X,r)` une dos puntos a distancia euclídea `≤ r`.

**G1. PROBADO.** Para todo `d ≥ 1`, todo `r > 0` y todo `X` de `n` puntos de `ℝ^d` (con o sin repetición),
`F(G(X,r)) ≥ n/(2·9^d(⌊log₂n⌋+1))`.
*Prueba.*
1. Por escala, `r = 1`. Sea `P ⊂ X` maximal con distancias mutuas `> 1/2`. Se asigna cada punto a un centro de `P` a
   distancia `≤ 1/2`. Cada grupo es una clique.
2. Si dos grupos tienen puntos adyacentes, sus centros distan `≤ 2`. A distancia `≤ 2` de un centro hay a lo sumo `9^d`
   centros, contándolo: las bolas abiertas de radio `1/4` son disjuntas y caben en una de radio `9/4`.
3. El grafo de conflicto entre grupos se colorea con `9^d` colores. Algún color reúne `≥ n/9^d` puntos, en grupos sin
   aristas entre sí.
4. Dentro de ese color se clasifican los grupos por tamaño en `[2^j, 2^{j+1})`, `0 ≤ j ≤ ⌊log₂n⌋`. Alguna clase reúne
   `≥ n/(9^d(⌊log₂n⌋+1))` puntos. Se toman `2^j` de cada grupo, más de la mitad. Queda una unión de `K_{2^j}` sin aristas
   cruzadas, que es `(2^j−1)`-regular. ∎

- No usa ninguna ley de los puntos: cubre procesos agrupados, adversariales o dependientes de `n`.
- Da `F ≥ √n` si `9^d ≤ √n/(2(⌊log₂n⌋+1))`, hasta `d ≈ log n/(2 log 9)`; con `d = o(log n)`, `F ≥ n^{1−o(1)}`.
- **El factor `log n` no se puede quitar en general** (PROBADO, ya en `d = 1`). Sea una unión disjunta de cliques de
  tamaños `⌊s/i⌋`, `1 ≤ i ≤ s`: tiene `N = Θ(s log s)` vértices. Un inducido regular toma `k` vértices en cada clique que
  toca, y hay a lo sumo `s/k` cliques de tamaño `≥ k`. Luego `F = s = Θ(N/log N)`.
- **Dónde deja de valer** (PROBADO). En `ℝ^n` todo grafo de `n ≥ 2` vértices es geométrico: con `ε = 1/n`, `I + εA` es
  definida positiva por diagonal dominante, y es la matriz de Gram de vectores con distancia² `2−2ε` en las aristas y `2`
  en las no-aristas. Entre `d ≈ c·log n` y `d = n` no tengo barrera: **ABIERTO**.

**G2. PROBADO.** Sea `X` de `n` puntos iid uniformes en `[0,1]^d`, `d` fijo. Hay `c_d, C_d > 0` tales que para **todo**
`n` y todo `r > 0`, `P(F(G(X,r)) ≥ c_d n) ≥ 1 − C_d/n`.
*Prueba.*
1. Sea `s = min(r/√d, 1)`. Se ponen `M = (⌊(1−s)/(s(2+√d))⌋+1)^d` cubos de lado `s` en una grilla de paso `s(2+√d)`.
   Cada cubo induce una clique. Si `M > 1`, entonces `s√d = r`, y dos cubos distintos distan `≥ s(1+√d) > r`.
2. `M^{1/d}s ≥ max(s, (1−s)/(2+√d)) ≥ 1/(3+√d)`. Con `μ = ns^d`, `Mμ ≥ n(3+√d)^{−d}`.
3. Sean `N_i ~ Bin(n, s^d)` las ocupaciones, `k = ⌈μ/2⌉`, `Z = #{i : N_i ≥ k}` y `π = P(N_i ≥ k)`. Dos indicadores
   tienen covarianza `≤ 0`: dado `N_1 = a`, `N_2` es binomial de `n−a` ensayos, estocásticamente decreciente en `a`, y
   se aplica la desigualdad de asociación de Chebyshev. Luego `P(Z < Mπ/2) ≤ 4(1−π)/(Mπ)`.
4. *Si `μ ≥ 1`:* Paley–Zygmund da `π ≥ μ²/(4(μ²+μ)) ≥ 1/8`, y Chebyshev da `1−π ≤ 4/μ`. Con probabilidad
   `≥ 1 − 128/(Mμ)` hay `≥ M/16` cubos con `≥ k` puntos; tomando `k` de cada uno, `F ≥ Mμ/32`.
   *Si `μ < 1`:* `k = 1` y `π ≥ 1−e^{−μ} ≥ μ/2`. Con probabilidad `≥ 1 − 8/(Mμ)` hay `≥ Mμ/4` cubos ocupados; un punto
   de cada uno da un independiente. ∎

**G3. PROBADO.** Para bolas cerradas `B_1,…,B_n` de `ℝ^d` con centros y radios **arbitrarios** y `G` su grafo de
intersección, `α(G)·ω(G) ≥ n/5^d`; luego `F(G) ≥ √(n/5^d)`.
*Prueba.* Sea `B(x,ρ)` la de radio mínimo. Si `B(y,ρ')` la corta, contiene una bola de radio `ρ` que también la corta, con
centro `z ∈ B(x,2ρ)`. Un conjunto maximal `T ⊂ B(x,2ρ)` con distancias mutuas `> ρ` tiene `≤ 5^d` puntos (bolas de radio
`ρ/2` en una de radio `5ρ/2`), y alguno dista `≤ ρ` de `z`, así que está en `B(y,ρ')`. Entonces `B(x,ρ)` y sus vecinas se
cubren con `≤ 5^d` cliques. Se guarda `B(x,ρ)`, se la borra con sus vecinas y se repite. Las guardadas son un
independiente, hay `≤ α` pasos, y `n ≤ α·5^d·ω`. ∎ Si el exponente `½` mejora con radios arbitrarios: **ABIERTO**.

**G\*, la forma abstracta de G1. PROBADO** (pasos 3 y 4 de G1). Si `V(G)` se parte en cliques y cada una tiene aristas
hacia a lo sumo `Δ` de las otras, `F(G) ≥ n/(2(Δ+1)(⌊log₂n⌋+1))`. Por complemento vale con independientes y «par no
completo». En consecuencia, `F(G) = o(√n)` obliga a `Δ = ω(√n/log n)` en toda partición de ese tipo.

**Geométrico blando.** Si `P(uv) = φ(|x_u−x_v|)` con `φ` Lipschitz y valores en `[p₀,1−p₀]`, nada de lo anterior se aplica.
El informe 13 da `√n` para `D = 1` y `n^{2/(D+3)}` para `D ≥ 2`, módulo N″. El piso `√n` para `D ≥ 2` está **ABIERTO**.

## 3. Productos

Los factores son arbitrarios, sin hipótesis sobre su `F`. `N` es el orden del producto.

**P1, tensorial. PROBADO.** `{a} × V(G₂)` es independiente, porque la adyacencia pediría `a ~ a`. Luego
`F(G₁×G₂) ≥ max(|G₁|,|G₂|) ≥ √N`. Con `t` factores de orden `s`, `F ≥ s^{t−1} = N^{1−1/t}`. ∎

**P2, cartesiano. PROBADO.** Con `t ≥ 2` factores de orden `s`, vértices numerados por `ℤ_s`, el conjunto
`{x : Σx_i = 0}` tiene `s^{t−1}` puntos y dos distintos difieren en `≥ 2` coordenadas: es independiente. ∎
Con dos factores de órdenes distintos, la diagonal da `F ≥ min(|G₁|,|G₂|)`, que puede quedar bajo `√N`; ese caso
va en P3.

**P3, fuerte, lexicográfico y cartesiano desbalanceado. PROBADO.** Son equivalentes: (i) `liminf f(n)/√n = 0`; (ii) hay productos lexicográficos de
dos factores de orden `≥ 2`, con `N → ∞` y `F = o(√N)`; (iii) lo mismo con el producto fuerte; (iv) lo mismo con el
cartesiano, sin pedir órdenes iguales.
*Prueba.*
- (i)⇒(ii): `K_2[G]` es el *join* de dos copias de `G`. En un inducido regular `U = U₁ ∪ U₂`, el grado de un vértice de
  `U₁` es su grado en `G[U₁]` más `|U₂|`, así que cada `U_i` es regular en `G` y `F(K_2[G]) ≤ 2F(G)`.
- (i)⇒(iii) y (iv): con `E_2` el grafo vacío de orden 2, `G⊠E_2 = G□E_2` son dos copias disjuntas de `G`, y `F ≤ 2F(G)`.
- (ii), (iii) o (iv)⇒(i): por el Lema P de 13, `F(G₁)F(G₂) ≤ F = o(√(|G₁||G₂|))`. En una subsucesión, algún factor cumple
  `F(G_i)/√|G_i| → 0`; como `F ≥ 1`, su orden tiende a infinito. ∎

## 4. El candidato que queda en Cayley: C1

**C1. PROBADO dado KSW Teor. 1.1.** Sea `p` primo y `C` uniforme entre los subconjuntos simétricos de `ℤ_p∖{0}`. Para
toda `h(p) → ∞`, a.a.s. `F(Cay(ℤ_p,C) − v) ≥ p^{1/3}/h(p)` para todo `v`. Lo mismo vale para el grafo suma de Cayley
(`x ~ y ⟺ x+y ∈ C`, `x ≠ y`) con `C ⊂ ℤ_p` uniforme, sin borrar ningún vértice.
*Prueba.* Se toma `S` de C0 con `q` impar primo y `√p/5 ≤ q < √p/2` (existe para `p` grande por el teorema de los números
primos), de modo que `4q² < p`. Las diferencias `±(x−y)`, y las sumas `x+y`, son distintas para pares distintos de `S`, así
que `G[S]` tiene la ley **exacta** de `G(q,½)`. KSW da a.a.s. un inducido regular de orden `k` para `k = o(q^{2/3})` con
`k ≡ 1 (mod 4)`. En el circulante, los traslados de `S` inducen el mismo grafo y alguno evita `v`. ∎

Esto sube el `2/9` de 07 a `1/3` y cierra el punto que el gate 36 dejó sin decidir. **No llega a `√p`.** Llegar pide un
conjunto de orden `≈ p^{3/4}`, donde cada diferencia se repite `≈ √p` veces y las aristas dejan de ser independientes.
*Heurística, no cota:* la entropía `log(p/k)` y el costo `½ log k` por vértice son los de `G(n,½)`, y sugieren `p^{2/3}`. Si
eso es correcto, tampoco es un buen candidato a `o(√p)`.

El grafo suma de Cayley no es transitivo: el lazo borrado en los `x` con `2x ∈ C` deja grados con spread 1. Es el mismo
problema que «regular menos un vértice». En un grupo abeliano `A`, con `A[2] = {x : 2x = 0}`, en cada
coclase `x + A[2]` el valor `2y` es constante, y por eso `F ≥ |A[2]|` (PROBADO; en `ℤ_p` es trivial).

## 5. Por qué no hay una barrera única

**PROBADO.** «Existe un modelo de grafos aleatorios con dependencia y `F = o(√n)` a.a.s. a lo largo de una sucesión de
órdenes» equivale a `liminf f(n)/√n = 0`. *Prueba.* (⇒) Si el evento tiene probabilidad positiva, hay un grafo que lo
cumple. (⇐) Se toma el grafo que realiza `f(n)` y se permutan sus vértices al azar: es un modelo intercambiable, con
aristas dependientes y el mismo `F`. ∎

Entonces la invariancia **en ley** no sirve como hipótesis de barrera; la que sirve es la de cada grafo sorteado (T1, T2).
Tampoco sirven solas «inducido de un Cayley» (C0), «geométrico» sin cota de dimensión (G1) ni «producto» lexicográfico,
fuerte o cartesiano desbalanceado (P3): cada una de esas clases contiene el problema entero.

## Qué queda probado
T1, T2, C0, G1, G2, G3, G\*, P1, P2, P3 y la equivalencia de §5, con prueba completa acá (T2 en orden `p^a` usa el Lema
2.1 de 07). C1, dado KSW. No reclamo novedad: no busqué antecedentes.

## Qué no
- Que no exista ninguna construcción con `F = o(√n)`: es `f(n) = Ω(√n)`, abierto.
- El piso `√n` en: circulante primo aleatorio menos un vértice, suma de Cayley en `ℤ_p`, geométrico blando con `D ≥ 2`,
  geométrico duro con `d ≥ c·log n` y subconjuntos de densidad intermedia de un Cayley.

## Primer paso que falla o falta
Pasar de `p^{1/3}` a `√p` en C1: el segundo momento de KSW usa aristas independientes, y sobre un conjunto de orden
`p^{3/4}` de `ℤ_p` no lo son.

## Siguiente paso concreto
1. Segundo momento de los inducidos `(k−1)/2`-regulares de `Cay(ℤ_p,C)` restringido a conjuntos `U` con pocas diferencias
   repetidas, primero en `k = p^{1/3+ε}`.
2. Geométrico blando en el toro con `D = 2`: buscar inducidos regulares entre conjuntos repartidos en todo el toro, donde
   la invariancia por traslaciones balancea los grados medios, en lugar de bolas chicas como en B2.
3. Para quien busque la construcción (encargo 124): descartar de entrada todo lo de la tabla de §0 que ya da `√n`.

## Controles
`python3 -I ctl.py`, 0,5 s, un núcleo: G1 180 casos, G3 80, P1 y P2 200, P3 25 (lexicográfico y fuerte), Sidon 8 primos, T2 600; **0 fallas**.
Controlan las construcciones finitas, no la asintótica. G2 y C1 no tienen control numérico.

```python
import random, itertools, math
R=random.Random(125)
def regular(U,adj): return len({sum(adj(u,v) for v in U if v!=u) for u in U})<=1
def maxhom(n,adj):            # clique maxima, exacta
    N=[{j for j in range(n) if j!=i and adj(i,j)} for i in range(n)]; best=0
    def bk(r,P,X):
        nonlocal best
        if not P and not X: best=max(best,r); return
        if r+len(P)<=best: return
        u=max(P|X,key=lambda w:len(N[w]&P))
        for v in list(P-N[u]): bk(r+1,P&N[v],X&N[v]); P=P-{v}; X=X|{v}
    bk(0,set(range(n)),set()); return best
bad=0                          # G1: puntos agrupados, r=1; construye el regular
for d in (1,2,3):
  for _ in range(60):
    n=R.choice([40,120,250]); c=[[R.uniform(0,6) for _ in range(d)] for _ in range(8)]; P=[]
    for _ in range(n):
        z=R.choice(c); s=R.choice([.01,.3,3]); P.append(tuple(x+R.gauss(0,s) for x in z))
    net=[]
    for p in P:
        if all(math.dist(p,q)>.5 for q in net): net.append(p)
    cl=[[] for _ in net]; col={}
    for i,p in enumerate(P): cl[min(range(len(net)),key=lambda j:math.dist(p,net[j]))].append(i)
    for i in range(len(net)):
        us={col[j] for j in col if math.dist(net[i],net[j])<=2}
        col[i]=next(k for k in itertools.count() if k not in us)
    best=max(([v for i in col if col[i]==k and 2**j<=len(cl[i])<2**(j+1) for v in cl[i][:2**j]]
              for k in set(col.values()) for j in range(n.bit_length())),key=len)
    bad+= max(col.values())+1>9**d or not regular(best,lambda u,v:math.dist(P[u],P[v])<=1) \
          or len(best)<n/(2*9**d*n.bit_length())
print('G1 180 casos, fallas',bad)
bad=0                          # G3: alpha*omega*5^d>=n con alpha y omega exactos
for d in (1,2):
  for _ in range(40):
    n=40; B=[(tuple(R.uniform(0,10) for _ in range(d)),math.exp(R.uniform(-3,1.5))) for _ in range(n)]
    adj=lambda u,v: math.dist(B[u][0],B[v][0])<=B[u][1]+B[v][1]
    bad+= maxhom(n,adj)*maxhom(n,lambda u,v:not adj(u,v))*5**d<n
print('G3 80 casos, fallas',bad)
bad=0                          # P1, P2
for _ in range(200):
    s=R.choice([3,4,5]); t=R.choice([2,3]); G=[]
    for _ in range(t):
        A=[[0]*s for _ in range(s)]
        for i in range(s):
            for j in range(i): A[i][j]=A[j][i]=int(R.random()<.5)
        G.append(A)
    V=list(itertools.product(range(s),repeat=t))
    cart=lambda x,y: sum(a!=b for a,b in zip(x,y))==1 and any(G[i][a][b] for i,(a,b) in enumerate(zip(x,y)))
    tens=lambda x,y: all(G[i][a][b] for i,(a,b) in enumerate(zip(x,y)))
    U=[x for x in V if sum(x)%s==0]; W=[x for x in V if x[0]==0]
    bad+= len(U)!=s**(t-1) or len(W)!=s**(t-1) or any(cart(x,y) for x,y in itertools.combinations(U,2)) \
          or any(tens(x,y) for x,y in itertools.combinations(W,2))
print('P1,P2 200 casos, fallas',bad)
def F(n,adj):
    M=[sum(1<<j for j in range(n) if j!=i and adj(i,j)) for i in range(n)]
    return max(bin(S).count('1') for S in range(1,1<<n)
               if len({bin(M[v]&S).count('1') for v in range(n) if S>>v&1})==1)
bad=0                          # P3: F(K2[G])<=2F(G), F(G x| E2)<=2F(G)
for _ in range(25):
    s=R.choice([4,5,6]); A=[[0]*s for _ in range(s)]
    for i in range(s):
        for j in range(i): A[i][j]=A[j][i]=int(R.random()<.5)
    f=F(s,lambda i,j:A[i][j])
    bad+= F(2*s,lambda i,j:(i//s!=j//s) or A[i%s][j%s])>2*f or F(2*s,lambda i,j:i//s==j//s and A[i%s][j%s])>2*f
print('P3 25 casos, fallas',bad)
bad=0                          # Sidon mod 4q^2+1, sumas y diferencias
for q in (3,5,7,11,13,17,23,31):
    S=[2*q*a+a*a%q for a in range(q)]; M=4*q*q+1
    df=[(x-y)%M for x in S for y in S if x!=y]; sm=[(x+y)%M for i,x in enumerate(S) for y in S[:i+1]]
    bad+= len(set(df))!=len(df) or len(set(sm))!=len(sm)
print('Sidon 8 primos, fallas',bad)
bad=0                          # T2 en Z_2^6 (orbita 8) y Z_81 (orbita 9)
for m,h,co in ((64,8,lambda g:[g^x for x in range(8)]),(81,9,lambda g:[(g+9*x)%81 for x in range(9)])):
    for _ in range(300):
        W=set(R.sample(range(m),(m-1)//h)); bad+= not any(W.isdisjoint(co(g)) for g in range(m))
print('T2 600 casos, fallas',bad)
```

ESTADO: PARCIAL — Cayley exacto, geométrico duro de dimensión fija y productos tensorial y cartesiano balanceado quedan descartados con prueba; el núcleo general equivale a `liminf f(n)/√n = 0` y sigue abierto.
