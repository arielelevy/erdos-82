# 95 · Refutador: un potencial nuevo para el pelado de grados

Procedencia: enjambre del 24/12/2026, objetivo `17442acd`, Claude Opus 5.6, un agente, **sin gate**.
El informe 81 (la ruta) no estaba en esta carpeta: no fue leído.

## 0. Veredicto

- **El núcleo literal no se refuta, pero tampoco es una ruta.** Que exista tal `Φ` equivale a `F(n) ≥ c'·n^c`,
  con el mismo exponente (Prop. A). Refutarlo sería probar que `F(n)` no es polinomial.
- **Refutado en la clase natural:** ningún `Φ` que, a orden fijo, sea función no decreciente de `Σ|d−d̄|^p`
  (`p ≥ 1` fijo) y del spread da exponente positivo (Prop. B). Con `p = 2`, tampoco si se borran bloques de hasta
  `c√(m/log m)` vértices (Prop. C).
- Un `Φ` útil tiene que ver algo más que el tamaño de la irregularidad.

## 1. El núcleo con cuantificadores

Notación: `m = |G|`; `Φ` es una función real de grafos finitos; `a > b ≥ 0`, `C ≥ 1` y `m₀ > a` son constantes que no
dependen de `G`.

> **N(a,b).** (i) `Φ(G) ≥ 1` para todo `G` irregular; (ii) `Φ(G) ≤ C·m^b` para todo `G` de orden `m ≥ 1`;
> (iii) para todo `G` irregular de orden `m ≥ m₀` existe `v` con `Φ(G−v) ≤ (1−a/m)·Φ(G)`.

(i) y (ii) son necesarias para que el enunciado diga algo. Sin ellas, `Φ(G) = ∏_{j≤m}(1−a/j)^{-1}` (función sólo del
orden) cumple (iii) para todo `v`, y no se concluye nada: la caída sola es **vacua**. Lo que importa es que caiga
más rápido (`a`) que lo que mide al empezar (`b`).

## 2. Qué queda probado

### Prop. A — el núcleo equivale a la cota polinomial. PROBADO
Para todo `a > b ≥ 0`: existe `Φ` con N(a,b) ⟺ existe `c' > 0` con `F(n) ≥ c'·n^{1−b/a}` para todo `n ≥ 1`.

**(⇒)** Se borra desde un `G` de orden `n` según (iii) hasta llegar a un grafo regular o al orden `m₀−1`. Si a
orden `t ≥ m₀` el grafo sigue irregular, `1 ≤ C n^b ∏_{j=t+1}^{n}(1−a/j) ≤ C n^b ((t+1)/(n+1))^a`, porque
`∏(1−a/j) ≤ exp(−aΣ1/j)` y `Σ_{j=t+1}^n 1/j ≥ log((n+1)/(t+1))`. Entonces `t+1 ≥ C^{−1/a} n^{1−b/a}`. El
primer grafo regular tiene, pues, orden al menos `C^{−1/a} n^{1−b/a} − 2`. Si nunca aparece antes de `m₀`, `n` está
acotado por una constante. Los `n` acotados se absorben en `c'`, que depende de `a, b, C, m₀`.

**(⇐)** Sea `m₀ = ⌈2a⌉+1` y
`Φ(G) = ∏ {(1−a/j)^{-1} : F(G) < j ≤ m, j ≥ m₀}`. Es `≥ 1`. Como `−log(1−a/j) ≤ a/j + a²/j²` para `j ≥ 2a`,
`Φ(G) ≤ C_a (m/F(G))^a ≤ C_a c'^{−a} m^b`. Si `G` es irregular, `F(G) < m`: sea `U` inducido regular máximo y
`v ∉ U`. Entonces `F(G−v) = F(G)` y, si `m ≥ m₀`, el producto pierde exactamente el factor de `j = m`:
`Φ(G−v) = (1−a/m)Φ(G)`. ∎

Consecuencias:
1. El `Φ` de (⇐) es `(m/F)^a` disfrazado. «Existe un potencial» no aporta información: es **circular** mientras no se
   exija que `Φ` se pueda acotar sin conocer `F`.
2. «De a un vértice» tampoco restringe: a todo inducido regular se llega borrando de a uno.
3. Con el techo `F(n) = O(√n)` (AGENTS.md, «El problema»; dado por bueno, no releído), todo N(a,b) válido tiene
   `b ≥ a/2`. Quien proponga `b < a/2` tiene un error.

### Prop. B — el potencial no puede medir sólo irregularidad. PROBADO
Sea `S_p(G) = Σ_v |d(v) − d̄|^p`. Fijados `p₁,…,p_r ≥ 1`, sea `Φ(G) = g(m, S_{p₁}(G),…,S_{p_r}(G), spread(G))`, con
`g(m,·)` no decreciente en cada una de las demás variables para cada `m` (la dependencia en `m` es arbitraria).
Entonces `Φ` no cumple N(a,b) para ningún `a > b ≥ 0`.

**Prueba.** Sea `R_m` el circulante de conexiones `±1,…,±⌊m/4⌋`: es `d`-regular con `d = 2⌊m/4⌋ ∈ [m/2−3/2, m/2]`.
Sea `G_m = R_m − e`. Dos vértices tienen grado `d−1` y el resto `d`; el spread es 1 y
`S_p(G_m) = 2(1−2/m)^p + (m−2)(2/m)^p ≤ 4`.
Sea `v` cualquiera. En `G_m − v`, descartados los dos extremos de `e`, quedan al menos `d−3 ≥ m/2−9/2` vértices de
grado `d−1` (vecinos de `v`) y al menos `m−3−d ≥ m/2−3` de grado `d`. Por convexidad
`|x|^p + |1−x|^p ≥ 2^{1−p}`, así que `S_p(G_m−v) ≥ (m/2−9/2)·2^{1−p} ≥ 4` si `m ≥ 9 + 2^{p+2}`. El spread es `≥ 1`.
Con `P = max p_i` y `m ≥ M = max(m₀, 10 + 2^{P+2})`, **toda** borrada deja las variables de `G_m − v` al menos tan
grandes como las de `G_{m−1}`. Por monotonía y (iii),
`Φ(G_{m−1}) ≤ min_v Φ(G_m−v) ≤ (1−a/m)Φ(G_m)`. Encadenando y usando (i) en `G_M`,
`Φ(G_m) ≥ ∏_{j=M+1}^m (1−a/j)^{-1} ≥ c·m^a`. Contradice (ii) para `m` grande, porque `b < a`. ∎

Lectura: a una arista de ser regular, borrar **cualquier** vértice multiplica `S₂` por un orden `m`. El contraejemplo no
dice que `F(G_m)` sea chico; dice que este tipo de `Φ` no puede certificarlo. Cubre `Σ(d−d̄)²`, sus potencias,
`S₂/m^s`, `log(1+S₂)`, spread y combinaciones monótonas.
No cubre `max|d−d̄|` (baja de ≈1 a ≈½ en `G_m`), `p` creciente con `2^p ≳ m`, ni funciones no monótonas.

### Prop. C — borrar en bloques no lo salva, hasta `√(m/log m)`. PROBADO
Existe `c > 0` absoluta tal que la Prop. B vale para `Φ = g(m, S₂(G))` aun si (iii) se debilita a: existe `W` con
`1 ≤ |W| ≤ max(1, c√(m/log m))` y `Φ(G−W) ≤ ∏_{j=m−|W|+1}^{m}(1−a/j)·Φ(G)`.

**Prueba.** Para cada `m` grande sea `R_m` un circulante con conexiones simétricas elegidas con moneda ½ por par
`{x,−x}`. La codegree de `0` y `t ≠ 0` es suma de `m` productos de dos indicadoras, con media `m/4+O(1)`, y
cambiar una moneda la altera en `O(1)`. Por McDiarmid y unión sobre `t`, con probabilidad positiva todas las
codegrees son `m/4 + O(η)` y `d = m/2 + O(η)`, con `η = √(m log m)`. Se fija un `R_m` así, con al menos una arista
`e`, y `G_m = R_m − e`; otra vez `S₂(G_m) ≤ 4`.
Sea `|W| = k` e `Y_u = |N_R(u) ∩ W|`. Sobre todos los `u`, `ΣY_u = kd` y `ΣY_u² = kd + k(k−1)(m/4+O(η))`, luego la suma de
cuadrados centrada es `V = kd + k(k−1)m/4 − k²d²/m + O(k²η) = km/4 + O(k²η)`.
Restringir a `u ∉ W` quita a lo sumo `k·k²` (el centro óptimo está en `[0,k]`), y quitar `e` mueve el vector de grados a
lo sumo `√2` en norma. Entonces `S₂(G_m−W) ≥ (√(km/4 − O(k²η) − k³) − √2)²`. Si `k ≤ c√(m/log m)`, `k²η ≤ c·km` y
`k³ ≤ c²·km`; con `c` chica y `m` grande queda `≥ km/16 ≥ 4 ≥ S₂(G_{m−k})`. La cadena de B se repite saltando de
`m` a `m−k`: los factores se componen de forma telescópica hasta un orden acotado, donde (i) da `Φ ≥ 1`. ∎

## 3. El entierro en el repo

- **HG4** está en `documentos/huecos_medidos_2026-08-16.md` §3. Es una **medición** del pelado de DIC-B5 (borrar lo que
  está fuera de ventana, iterando), a `m = 1024, 2048`, contra el presupuesto de T2 en (RAM): excede 3–47 veces. No es un
  teorema sobre pelados ni sobre potenciales. **No entierra el núcleo**, y «el repo dice que el pelado no alcanza» vale
  sólo en ese contexto. Las Props. B y C son la obstrucción que faltaba escribir.
- `MAPA.md` l. 108 (`P_L` de pareja fija equivale a #82) y l. 396 (F-DENS para todo `K` equivale a #82) son el mismo
  género que la Prop. A: un escalón que resulta ser el problema entero.
- En `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md` no encontré, por palabras clave, un entierro de potenciales sobre grados.

## 4. Controles (segundos, local, 4 núcleos como máximo; no prueban nada asintótico)

Salida de `controles.py` (13 s):

```
B p 1 ordenes que fallan: None umbral de la prueba 18
B p 2 ordenes que fallan: None umbral de la prueba 26
B p 3 ordenes que fallan: None umbral de la prueba 42
B p 4 ordenes que fallan: (9, 22) umbral de la prueba 74
B p 6 ordenes que fallan: (9, 80) umbral de la prueba 266
n 1 min P 1 min F 1 paso de A True
n 2 min P 2 min F 2 paso de A True
n 3 min P 2 min F 2 paso de A True
n 4 min P 2 min F 2 paso de A True
n 5 min P 3 min F 3 paso de A True
n 6 min P 3 min F - paso de A -
n 7 min P 4 min F - paso de A -
C m 400 k 1 cociente min 1.0 max 1.04
C m 400 k 2 cociente min 0.85 max 1.15
C m 400 k 4 cociente min 0.84 max 1.11
C m 400 k 8 cociente min 0.81 max 1.26
C m 400 k 16 cociente min 0.87 max 1.47
C m 1600 k 1 cociente min 1.0 max 1.01
C m 1600 k 2 cociente min 0.98 max 1.03
C m 1600 k 4 cociente min 0.93 max 1.07
C m 1600 k 8 cociente min 0.95 max 1.11
C m 1600 k 16 cociente min 0.86 max 1.08
```

Lectura:
- **B:** para `m ∈ [9,80] ∪ {272,400}`, toda borrada de `G_m` deja `S_p ≥ S_p(G_{m−1})` y un grafo irregular. Las
  fallas de `p = 4, 6` caen todas por debajo del umbral `10 + 2^{p+2}` que usa la prueba. Son coherentes con ella,
  no la contradicen.
- **A:** en todos los grafos etiquetados de orden `≤ 5` con `F < n` hay un `v` con `F(G−v) = F(G)`. Es el paso de (⇐).
- **Juego P:** `P(D)` es lo mejor que garantiza borrar de a un vértice cuando quien borra ve sólo la secuencia de
  grados ordenada (mínimo sobre los grafos con esa secuencia). Cota inferior para cualquier `Φ` que dependa sólo de
  la secuencia de grados, monótona o no. Valores: `1,2,2,2,3,3,4` para `n = 1..7`. A esos órdenes no se separa de
  `F`. **No dice nada asintótico.**
- **C:** `S₂(G_m − W) ≈ km/4`, con `W` intervalo o al azar, `k ≤ 16`, `m = 400, 1600`. Es la estimación de la
  Prop. C, con un solo circulante al azar por `m`.

Script (`/tmp/f95/controles.py`, copiado acá):

```python
import random
from itertools import combinations
from fractions import Fraction as Fr
random.seed(1)
def S(d,p):
    b=Fr(sum(d),len(d)); return sum(abs(x-b)**p for x in d)
# 1. Prop. B: S_p(G_m - v) >= S_p(G_{m-1}) para todo v
def Rme(m):
    A=[set((i+s*j)%m for j in range(1,m//4+1) for s in(1,-1)) for i in range(m)]
    A[0].discard(1);A[1].discard(0);return A
for p in(1,2,3,4,6):
    bad=[]
    for m in list(range(9,81))+[272,400]:
        A=Rme(m);t=S([len(x) for x in Rme(m-1)],p)
        sec=[[len(A[u])-(v in A[u]) for u in range(m) if u!=v] for v in range(m)]
        if min(S(d,p) for d in sec)<t or any(len(set(d))==1 for d in sec): bad.append(m)
    print("B p",p,"ordenes que fallan:",(bad[0],bad[-1]) if bad else None,"umbral de la prueba",10+2**(p+2),flush=True)
# 2. Juego P (el adversario conoce solo grados) y F, exhaustivo sobre grafos etiquetados
P={}
for n in range(1,8):
    E=list(combinations(range(n),2));best={};mF=n;okA=True
    for g in range(1<<len(E)):
        A=[0]*n
        for i,(a,b) in enumerate(E):
            if g>>i&1:A[a]|=1<<b;A[b]|=1<<a
        dg=[bin(x).count("1") for x in A];D=tuple(sorted(dg))
        if n<=5:
            def F(X):
                r=0
                for U in range(1,1<<n):
                    if U&~X:continue
                    k=bin(U).count("1")
                    if k>r and len({bin(A[u]&U).count("1") for u in range(n) if U>>u&1})==1:r=k
                return r
            f=F((1<<n)-1);mF=min(mF,f)
            if f<n and max(F((1<<n)-1-(1<<v)) for v in range(n))!=f:okA=False
        if D[0]==D[-1]: best[D]=n;continue
        w=0;cur=best.get(D,n)
        for v in range(n):
            w=max(w,P[tuple(sorted(dg[u]-(A[v]>>u&1) for u in range(n) if u!=v))])
            if w>=cur:break
        if w<cur:best[D]=w
    P.update(best);print("n",n,"min P",min(best.values()),"min F",mF if n<=5 else "-","paso de A",okA if n<=5 else "-",flush=True)
# 3. Prop. C: S_2(G_m - W)/(k m/4), circulante al azar, W intervalo o al azar
for m in(400,1600):
    C=set()
    for x in range(1,m//2+1):
        if random.random()<.5:C|={x,m-x}
    x0=min(C)
    adj=lambda u,w:((u-w)%m in C) and {u,w}!={0,x0}
    for k in(1,2,4,8,16):
        r=[]
        for t in range(12):
            W=set(range(t,t+k)) if t<4 else set(random.sample(range(m),k))
            D=[len(C)-(u in(0,x0))-sum(adj(u,w) for w in W) for u in range(m) if u not in W]
            r.append(float(S(D,2)/Fr(k*m,4)))
        print("C m",m,"k",k,"cociente min",round(min(r),2),"max",round(max(r),2),flush=True)
```

## 5. La forma más débil que todavía daría `n^c`

Por la Prop. A, toda versión del núcleo con (i) y (ii) da `n^c` y además equivale a ese enunciado: debilitar la forma
de la caída (bloques, caída promedio, subidas ocasionales con saldo `−a·log`) no cambia la equivalencia. La versión
que sí tiene contenido es la **restringida**: `Φ` tiene que ser función de algo más chico que `G`. Una vara natural es
la secuencia de grados:

- **(D-mon)** `Φ = g(m, S_p, spread)`, monótona: **REFUTADA** (Prop. B; con bloques chicos y `p = 2`, Prop. C).
- **(D-gen)** `Φ` es cualquier función de `m` y de la secuencia de grados ordenada: **ABIERTA**. Que exista un
  tal `Φ` con N(a,b) equivale a `min_n P ≥ c·n^{1−b/a}` en el juego P de §4. La prueba de B no alcanza: el
  argumento usa monotonía para comparar `G_m − v` con `G_{m−1}`, que tienen secuencias distintas. Medido sólo hasta
  `n = 7`.
- **Bloques de tamaño `≥ m^{1/2+ε}`:** no los cubre la Prop. C. Borrar `m − F(G)` vértices de golpe es encontrar
  directamente el inducido regular: con bloques grandes el «pelado» deja de serlo.

## Qué queda probado

- **A:** existe `Φ` con N(a,b) ⟺ `F(n) ≥ c'n^{1−b/a}`. El núcleo, tal como está, no es una ruta: es el problema
  reformulado, con el potencial `(m/F)^a` como testigo trivial. Sin (i)–(ii) es vacuo.
- **B:** ningún potencial monótono en `(S_{p₁},…,S_{p_r}, spread)`, con `p_i ≥ 1` fijos, cumple N(a,b) con `a > b`.
  Testigo: `R_m − e`, circulante de grado ≈ `m/2` menos una arista.
- **C:** lo mismo para `g(m,S₂)` con bloques de hasta `c√(m/log m)` vértices. Testigo: circulante al azar menos una arista.
- **Techo:** con `F(n) = O(√n)` (dado por bueno), todo N(a,b) cumple `b ≥ a/2`.

## Qué no

- No refuté el núcleo literal: hacerlo sería probar `F(n) = n^{o(1)}`.
- No probé nada sobre potenciales no monótonos, sobre `p` que crece con `m` (por ejemplo `max|d−d̄|`), ni sobre
  potenciales que usan codegrees o estructura de aristas.
- HG4 no es un teorema y no entierra el núcleo: es una medición de un pelado concreto contra un presupuesto de (RAM).
- No leí el informe 81: no estaba en la carpeta.

## Primer paso que falla o falta

Para la ruta del 81: el primer paso que falla es que **un `Φ` monótono en la irregularidad de grados crece por un
orden `m` en `R_m − e` con cualquier borrada** (Prop. B). Si el 81 propone un `Φ` de ese tipo, falla ahí. Si propone
otro, tiene que exhibir una cota (ii) `Φ ≤ Cm^b` que no use `F`: si no, por la Prop. A, es circular.

## Siguiente paso concreto

Decidir (D-gen): ¿`min_n P(n)` crece polinómicamente? Hay dos ataques. Uno es extender la prueba de B a funciones
no monótonas, buscando una familia de secuencias de grados donde toda borrada lleve a una secuencia «peor» en
algún orden total. El otro es calcular `P` hasta `n ≈ 10` sobre secuencias gráficas, enumerando realizaciones por
secuencia en lugar de grafos, en la VM.

ESTADO: PARCIAL — el núcleo literal equivale a F(n) ≥ c'n^c y no se puede refutar sin refutar eso; quedan refutados todos los potenciales monótonos en la irregularidad de grados (B, y C con bloques), y sigue abierta la versión con cualquier función de la secuencia de grados.
