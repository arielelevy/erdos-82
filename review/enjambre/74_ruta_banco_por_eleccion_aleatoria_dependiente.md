# Encargo 74 · Un banco por elección aleatoria dependiente (DRC)

24/12/2026 · frente 74 del enjambre (objetivo `17442acd`). Autor: una sesión de Claude Opus 5.6, sola, sin
subagentes. **Sin gate.** Papel más un control de segundos (§6). La sesión se cortó una vez y se retomó.

`log₂` es base 2; `N(T)` son los vecinos comunes de `T`; `H ∨ H'` es la unión completa. `F(G) = F(Ḡ)`.

## 0. Resumen

El núcleo tiene dos mitades. La primera es cierta, incluso sin hipótesis; la segunda es falsa.

| # | Enunciado | Etiqueta |
|---|---|---|
| A | **Existencia.** Todo grafo de `n` vértices, o su complemento, tiene `S` de orden `≍ √n` tal que todo `T ⊆ S` con `|T| ≤ r ≍ ¼ log₂ n` tiene `≥ √n/2` vecinos comunes fuera de `S`. No usa `hom < n^c` | PROBADO (§2) |
| A′ | El orden `r = Θ(log n)` no se mejora: en `G(n,½)` falla para todo `S` si `r ≥ 2 log₂ n + 2` | PROBADO (§2) |
| B | **«Eso alcanza para corregir grados».** Hay hosts con `hom` chico y un `S` con la propiedad de A para **todo** `T ⊆ S`, donde ningún conjunto de vértices de afuera cambia una sola diferencia de grados en `S` | **REFUTADO** (§3) |
| B′ | Si la implicación valiera con salida `m` vértices en `S`, daría `F(H) ≥ m` para todo `H` de orden `|S|`: el banco DRC no aporta nada | PROBADO (§3) |
| C | **Variante con signo** (toda traza sobre `≤ 3` vértices de `S` realizada fuera). Falsa bajo `hom < n^c`, para todo `c > 0`, aun con un solo realizador y `|S|` mayor que una constante `k(c)` | **REFUTADO** (§4) |
| D | Aunque la variante con signo valga hasta `r = Θ(log n)`, corregir un `X` prefijado de orden `k` puede exigir `Ω(k log t/log n)` emisores | PROBADO (§5) |
| — | Qué reemplazo del banco sobrevive | ABIERTO (§7) |

## 1. Antecedentes en el repo

- `historia/DOCUMENTO_MAESTRO_2026-07-25.md` l. 134–149 y `documentos/nota_structural_intractability_draft_v0.md`
  §3.1 descartan DRC porque «requiere densidad alta». El informe 42 §1.10 lo lista entre las 16 herramientas
  enterradas.
- **Ese motivo no aplica acá:** `F(G) = F(Ḡ)`, y uno de los dos tiene densidad `≥ ½`. Por eso no marco `CORTADO`.
  El motivo que sí entierra la ruta es otro: B, C y D.
- El informe 17 §4.1 ya tiene, para `G(n,½)`, `k = O(tL/log t)` cuando `X` se elige sin mirar al pool de emisores
  (lo sé por el resumen del informe 41 §3; de 17 leí sólo §0–§2). D es la misma cuenta, escrita para el banco de este encargo; no es novedad.

## 2. Primer lema: existencia. PROBADO

**Lema A.** Existe `n₀` tal que, para todo `n ≥ n₀` y todo grafo `G` de `n` vértices, alguno de `G, Ḡ` (llamarlo `G'`)
tiene `S` con `|S| = ⌊√n/2⌋` y tal que todo `T ⊆ S` no vacío con `|T| ≤ r := ⌊½⌊½ log₂ n⌋⌋` cumple
`|N_{G'}(T) ∖ S| ≥ √n/2`.

*Prueba.* Sea `G'` el que tiene grado medio `≥ (n−1)/2`, y `t = ⌊½ log₂ n⌋`. Se sortean `z₁,…,z_t` uniformes,
independientes y con repetición; `A = N({z_i})`. Por convexidad,
`E|A| = Σ_v (d(v)/n)^t ≥ n((n−1)/2n)^t ≥ n 2^{−t}(1 − t/n) ≥ √n (1−o(1))`.
Un `T` de orden `r` con `|N(T)| < √n` cae dentro de `A` sólo si todos los `z_i ∈ N(T)`: probabilidad `< n^{−t/2}`.
La esperanza del número de `r`-conjuntos malos en `A` es `≤ C(n,r) n^{−t/2} ≤ n^{r − t/2}/r! ≤ 1`, pues `r ≤ t/2`.
Hay un sorteo con `|A| − #malos ≥ √n(1−o(1)) − 1 ≥ √n/2`. Se borra un vértice por cada `T` malo y se recorta a
`⌊√n/2⌋` vértices. Todo `T` de orden `r` que queda tiene `≥ √n` vecinos comunes, de los que a lo sumo `√n/2` están en
`S`. Los `T` más chicos se completan hasta orden `r`. ∎

*Exponentes.* Con `t = ⌊a log₂ n⌋` y umbral `n^b` (`a, b ∈ (0,1)` fijos), la misma cuenta da
`|S| ≥ ½ min(n^{1−a}, n^b)`, `≥ n^b/2` vecinos comunes fuera y `r = ⌊(1−b)t⌋`. El exponente que daría para `F`, si
la segunda mitad fuera cierta, sería cualquiera menor que 1. **Es una alarma:** contradice `F(n) = O(√n)`, así que la
segunda mitad no puede valer con pérdida `n^{o(1)}`.

**A′.** En `G(n,½)`, con `a = ⌈2 log₂ n⌉ + 1`, la esperanza de pares disjuntos `(P,Q)` completos entre sí con
`|P| = |Q| = a` es `≤ n^{2a}2^{−a²} ≤ 2^{−a} → 0`; igual en el complemento. Entonces, a.a.s., ningún `T` con
`|T| ≥ a` tiene `a` vecinos comunes. El control de DRC llega a `O(log n)` coordenadas de `S`, no a `n^{c'''}`. ∎

## 3. Segunda mitad: «eso alcanza». REFUTADO

**Proposición B.** Sean `H, H'` grafos cualesquiera y `G = H ∨ H'`, `S = V(H)`. Entonces
1. todo `T ⊆ S`, **de cualquier orden**, tiene `≥ |H'|` vecinos comunes fuera de `S`;
2. si `G[U]` es regular, `H[U ∩ S]` es regular; luego `|U ∩ S| ≤ F(H)` y `F(G) ≤ F(H) + F(H')`;
3. `hom(G) ≤ hom(H) + hom(H')`.

*Prueba.* (1) Todo `H'` es vecino de todo `S`. (2) Para `x ∈ U∩S`, `deg_U(x) = deg_{U∩S}(x) + |U ∖ S|`, y el último
sumando no depende de `x`; lo mismo en `H'`. (3) Un independiente vive en un lado; un clique es unión de dos. ∎

**Consecuencias.**
- Con `H, H'` copias de `G(n/2,½)`, `hom(G) = O(log n)` y `S` cumple una propiedad más fuerte que la del Lema A.
  Si `X ⊆ S` no es regular, **ningún** `Y` fuera de `S` hace regular a `X ∪ Y`: las diferencias
  `deg(x) − deg(x')` son las mismas antes y después. «Casi regular + vecindarios comunes ⟹ corregible» es falso.
- **B′ (equivalencia).** Si de la propiedad (aun para todo `T ⊆ S`) se siguiera un regular con `≥ m` vértices en `S`,
  aplicada a `H ∨ H` daría `F(H) ≥ m` para todo `H` con `|H| = |S|`. O sea, la implicación contiene al problema.
- Por qué falla: un vecino común de `T` tiene traza libre en `S ∖ T`. La prueba de Howe usa trazas **exactas** sobre
  todo `X` (`Ready.xedge`, Part000:581: fija la adyacencia de cada vértice del banco con cada `x`); DRC da sólo cotas inferiores («contiene a `T`»).
- B refuta la implicación para un `S` que sólo se sabe que tiene la propiedad. No excluye que en ese mismo host haya
  otro `S` mejor. La variante que pide más de `S` es la de §4.

## 4. Variante mínima: trazas con signo. REFUTADA desde orden 3

**Variante V(r).** Existen `c, c' > 0` tales que todo grafo grande con `hom < n^c` tiene `S`, `|S| ≥ n^{c'}`, con:
para todos `A, B ⊆ S` disjuntos, `|A ∪ B| ≤ r`, algún `x ∉ A ∪ B` es adyacente a todo `A` y a nada de `B`.
(Es lo mínimo para subir un vértice sin tocar otro. Se pide un solo realizador, en cualquier parte.)

**Proposición C.** `V(3)` es falsa. Más: para todo `c > 0` hay `k = k(c)` e infinitos `n` con un grafo de `n` vértices,
`hom < n^c`, donde **ningún** `S` con `|S| > k` tiene realizadas todas las trazas de sus ternas.

*Prueba.* Sea `Q` un grafo de `k` vértices con `hom(Q) ≤ 2 log₂ k` (Erdős 1947) y `G = Q^{[d]}` la potencia
lexicográfica, `n = k^d`. `α` y `ω` son multiplicativas, así que `hom(G) ≤ (2 log₂ k)^d = n^{log(2 log₂ k)/log k}`; el
exponente tiende a 0 con `k`, y se elige `k` para que sea `< c`.
Sea `|S| > k`, y `M` el menor bloque de la jerarquía que contiene a `S`. `M` tiene `k` sub-bloques, cada uno módulo de
`G`. Por palomar hay `u ≠ v` de `S` en un mismo sub-bloque `C`; por minimalidad hay `w ∈ S ∖ C`. Sea `ε` la
adyacencia de `w` con `u` (la misma que con todo `C`). Si `x` distingue a `u` de `v`, entonces `x ∈ C`, porque `C` es
módulo; luego `x` tiene adyacencia `ε` con `w`. La traza `(u,v,w) = (1,0,1−ε)` no la realiza nadie. ∎

`Q^{[d]}` es una familia de `hom` chico, **no** de `F` chico: no sé acotar `F(Q^{[d]})` por arriba. Con la hipótesis
`F < n^c` y `c ≤ ½` no hay testigos conocidos (06 §1.7), así que `V(3)` bajo `F < n^c` queda ABIERTA. El encargo
pide `hom < n^c`, y ahí está refutada.

## 5. Aun con signo, orden `log n` no alcanza para corregir. PROBADO

**Proposición D.** Sea `H` un grafo fijo sobre `S`, `X ⊆ S` fijo, `|X| = k`, y `W` un conjunto de `w` vértices nuevos,
`n = |S| + w`, cuyas aristas a `S` son monedas justas independientes (lo demás, arbitrario pero independiente de
ellas). La probabilidad de que exista `Y ⊆ W`, `|Y| = t ≥ 1`, tal que todos los `x ∈ X` tengan el mismo grado en
`X ∪ Y` es `≤ n·w^t·(2/(πt))^{k/2}`. En particular, tiende a 0 si `k ≥ 2(t+2) ln n / ln(πt/2)` y `t ≥ 2`.

*Prueba.* Fijados `Y` y el grado común `d` (`≤ n` valores), cada `x` necesita exactamente `d − deg_X(x)` vecinos en `Y`:
probabilidad `≤ max_j C(t,j)2^{−t} ≤ √(2/(πt))`, independientes entre los `x`. Unión sobre `d` e `Y`. Con esa `k` la cota
es `≤ n^{1+t−(t+2)} = 1/n`. ∎

En ese mismo host, si `w ≥ |S| = n^{Ω(1)}`, la variante con signo vale a.a.s. para todo `r ≤ ε log₂ n`, con
`≥ ½ w 2^{−r}` realizadores (`ε` chico según el exponente de `w`): Chernoff da fallo `≤ exp(−w2^{−r}/8)` por traza, y
hay `≤ (2n)^{r+1}` trazas.
Entonces la propiedad local, aun completa y con signo hasta orden `ε log₂ n`, no da una corrección con `t = n^{o(1)}`
emisores para un `X` prefijado de orden polinomial. No dice nada si `X` se elige mirando a `W`, ni para `t ≳ k`.

## 6. Testigos y control

- **`G(n,½)`.** A vale y A′ dice que hasta orden `Θ(log n)`. La corrección de `X` prefijado cae por D.
- **`G ⊔ Ḡ`.** A vale (vale siempre). En su complemento, `Ḡ ∨ G`, tomar `S` como un lado es el testigo de B.
- **`Q_t[G]`.** A vale. Iterada, es el testigo de C.
- **Paley, circulantes primos.** A vale. No los usé para B–D y no afirmo que la corrección falle ahí; `F = q` trivialmente.
- **Host código-ventana** (construcción leída en `documentos/COLAe_A1_segundo_momento_2026-09-02.md` §4). A vale, por
  ser universal. `G[W]` es `G(m/2,½)`, así que D se aplica a `X ⊆ W` prefijado con emisores en el resto de `W`. Con
  emisores en `V ∖ W` las filas son palabras de un código, no monedas independientes: D no se aplica y no lo analicé.

**Controles** (menos de 2 s, un núcleo, local; no prueban nada asintótico).

| Qué | Resultado |
|---|---|
| B: 20 pares `(H,H')` al azar de orden 6, todos los `U ⊆ H ∨ H'` | 7539 regulares; en ninguno `U ∩ S` deja de ser regular; `F(G) ≤ F(H)+F(H')` en los 20 |
| C, con `Q` = Paley 29, `G = Q[Q]` (841 vértices), las 352.380 ternas que contienen al 0 | completas: 378/378 dentro de un bloque, 317.898/317.898 en tres bloques, **0/34.104** con dos en un bloque y una en otro. Son justo las de la prueba |
| C, con `Q = C₅` (25 vértices) | 0 de 2300 ternas completas: saturado, no distingue nada; por eso se hizo el de Paley |
| A: un `G(1024,½)`, `t = 5`, `r = 2`, umbral 32, 20 sorteos | orden del conjunto menos pares malos: media 34,9, máximo 72; el lema pide 16 |
| D: `C(t,⌊t/2⌋)2^{−t} ≤ √(2/(πt))` | cumple en todo `t < 1000` |

Script 1 (B, C con `C₅`, A, D):

```python
import itertools, random, math
random.seed(74)
def reg(adj,U):
    m=0
    for u in U: m|=1<<u
    return len({bin(adj[u]&m).count('1') for u in U})<=1
def rnd(n):
    a=[0]*n
    for i in range(n):
        for j in range(i):
            if random.random()<.5: a[i]|=1<<j; a[j]|=1<<i
    return a
def F(a):
    n=len(a); return max(k for k in range(1,n+1) if any(reg(a,U) for U in itertools.combinations(range(n),k)))
# B: H v H'
bad=0;tot=0
for _ in range(20):
    h=6;H=rnd(h);K=rnd(h);full=(1<<h)-1
    a=[x|(full<<h) for x in H]+[(x<<h)|full for x in K]
    for M in range(1,1<<(2*h)):
        U=[i for i in range(2*h) if M>>i&1]
        if reg(a,U):
            tot+=1
            s=[u for u in U if u<h]
            if s and not reg(H,s): bad+=1
    assert F(a)<=F(H)+F(K)
print("B: regulares",tot,"violaciones",bad)
# C: C5[C5]; S con todas las trazas de sus ternas
c5=lambda x,y:(x-y)%5 in(1,4)
n=25
adj=[[ (c5(u//5,v//5) if u//5!=v//5 else c5(u%5,v%5)) for v in range(n)] for u in range(n)]
def good(T): return len({tuple(adj[x][v] for v in T) for x in range(n) if x not in T})==8
G3={T for T in itertools.combinations(range(n),3) if good(T)}
best=0
def ext(S,c):
    global best
    best=max(best,len(S))
    for i,x in enumerate(c):
        if all((p+(x,)) in G3 for p in itertools.combinations(S,2)): ext(S+(x,),c[i+1:])
ext((),list(range(n)))
print("C: ternas completas",len(G3),"de",math.comb(n,3),"; mayor S (>=3 si hay terna)",best,"<= k=5")
# A: DRC con n=1024, t=5, r=2, umbral 32
n=1024;a=rnd(n);t=5;res=[]
for _ in range(20):
    A=(1<<n)-1
    for _ in range(t): A&=a[random.randrange(n)]
    V=[i for i in range(n) if A>>i&1]
    b=sum(bin(a[u]&a[v]).count('1')<32 for u,v in itertools.combinations(V,2)); res.append(len(V)-b)
print("A: G(1024,1/2) |A|-malos: media",sum(res)/20,"max",max(res),"pedido 16")
# D: cota vs exacto max_j C(t,j)/2^t
assert all(math.comb(t,t//2)/2**t<=math.sqrt(2/(math.pi*t)) for t in range(1,1000)); print("D: anticoncentracion ok t<1000")
```

Script 2 (C con Paley 29):

```python
# C con Q = Paley 29: G=Q[Q], 841 vertices, transitivo; ternas {0,v,w}, traza realizada fuera de la terna
k=29; R={x*x%k for x in range(1,k)}
adj=lambda x,y: ((x-y)%k in R)
n=k*k
a=[sum(1<<v for v in range(n) if (adj(u//k,v//k) if u//k!=v//k else adj(u%k,v%k))) for u in range(n)]
full=(1<<n)-1
cnt={}
for v in range(1,n):
    for w in range(v+1,n):
        out=full&~(1|1<<v|1<<w); ok=True
        for m in range(8):
            z=out
            for i,x in enumerate((0,v,w)): z&= a[x] if m>>i&1 else ~a[x]
            if not z: ok=False;break
        t=len({0,v//k,w//k}); c=cnt.setdefault(t,[0,0]); c[0]+=1; c[1]+=ok
for t in sorted(cnt): print("bloques tocados",t,"ternas",cnt[t][0],"completas",cnt[t][1])
```

## 7. Informe

**Qué queda probado** (sin gate): A, A′, B, B′, C y D.

**Qué no.** Ninguna cota para `F(n)`. No se refuta que exista **algún** banco polinomial, sólo que DRC, o su variante
con signo de orden acotado, lo provea.

**Primer paso que falla.** Pasar de «`T` tiene muchos vecinos comunes» a «puedo sumar 1 a los grados de `T` sin tocar
`S ∖ T`» (§3).

**Siguiente paso concreto.** No seguir con DRC. Lo que falta es un enunciado sobre las `k` coordenadas a la vez:
hallar `X`, `|X| = n^{c}`, elegido junto con `Y`, y un `Y` con `Σ_{y∈Y} 1[y~x] = d − deg_X(x)` para todo `x ∈ X`. Es el
sublema D(a) del informe 42 y el S1 del 41; DRC no lo acerca.

**Leído y dado por bueno.** Leí 42 entero, partes de 41, 06, 13 y 17, y el campo `xedge` en `Part000.lean:581`. Dados por buenos sin releer la fuente: Erdős 1947
(`hom ≤ 2 log₂ k`), y la cota `F(n) = O(√n)`. El argumento de DRC es el estándar de
Fox–Sudakov, escrito acá completo.

ESTADO: REFUTADO — la existencia del conjunto DRC es cierta en todo grafo (Lema A), pero no alcanza para corregir grados: en `H ∨ H'` el banco no cambia ninguna diferencia, y la variante con signo ya falla en ternas bajo `hom < n^c`.
