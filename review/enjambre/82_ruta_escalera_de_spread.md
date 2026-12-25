# 82 · La escalera de spread

24/12/2026. Sin gate. `spr(H) = Δ(H) − δ(H)`; `g_s(G)` es el mayor orden de un inducido de `G` con spread `≤ s`, y
`g_s(n)` su mínimo sobre los grafos de `n` vértices. La sesión anterior sólo había dejado un esqueleto.

## Resumen

| # | Enunciado | Etiqueta |
|---|---|---|
| T1 | Hay `C` absoluta tal que para todo `n` existe `G` de orden `n` con `g_s(G) ≤ C√(n(s+1))` para todo `0 ≤ s ≤ n` a la vez | PROBADO (sin gate) |
| C1 | El dato de partida «`g_{√n}(n) = Ω(n)`» del encargo: `g_{√n}(n) ≤ C' n^{3/4}` | REFUTADO, por T1 |
| T2 | La interpolación, para algún par `c, c' > 0`, equivale a `g_1(n) ≥ n^{c₀}` para algún `c₀ > 0` | PROBADO |
| T3 | Para todo `K` hay `s₀(K), κ(K) > 0` con `g_s(n) ≥ K s` si `s₀ ≤ s ≤ κn` | PROBADO, usando AKS Teor. 1.2 |
| E1 | `g_1(n) ≥ n^{c₀}` | ABIERTO |

La interpolación misma no queda ni probada ni refutada. T1 le fija el techo y T2 dice que toda está en `s = 1`.

## 1. T1: el techo `√(n(s+1))`

**Construcción.** `β_1,…,β_n` equiespaciados en `[−1,1]`, y aristas independientes con
`p_ij = σ(β_i+β_j)`, `σ(x) = e^x/(1+e^x)`. Es el β-modelo. No reclamo novedad de la construcción: el informe 13 ya la
relaciona con Dyson–McKay, y con `s = 0` T1 da su orden `C√n`. No cotejé si ellos enuncian el caso `s > 0`.

**Prueba.** `C, c > 0` son constantes absolutas que cambian de línea en línea. Sea `S` con `|S| = m ≥ 3`, `b` la media
de `β` en `S`, `δ_i = β_i − b` (`Σδ_i = 0`), y `φ(x) = log(1+e^x)`.

*Paso 1, comparación.* Sea `d` una sucesión de grados en `S` con `d_i = d_0 + e_i`, `0 ≤ e_i ≤ s`. Todos los grafos con
grados `d` tienen la misma probabilidad en cada β-modelo, así que, con `P_b` el modelo de `β ≡ b` en `S`,

    P_β(d)/P_b(d) = exp( Σ δ_i d_i − Σ_{i<j} [φ(2b+δ_i+δ_j) − φ(2b)] ).

`Σδ_i d_i = Σδ_i(e_i − s/2) ≤ (s/2)Σ|δ_i|`, porque `Σδ_i = 0`. Los argumentos de `φ` están en `[−2,2]`, donde
`φ'' ≥ σ(2)σ(−2) > 0,104`; entonces `φ(2b+t) − φ(2b) ≥ φ'(2b)t + 0,052t²`. El término lineal suma
`φ'(2b)(m−1)Σδ_i = 0`, y `Σ_{i<j}(δ_i+δ_j)² = (m−2)Σδ_i²`. Con `(s/2)|δ| ≤ 0,026(m−2)δ² + Cs²/m` en cada `i`:

    P_β(d) ≤ P_b(d) · exp( C s² − c m D_S ),   D_S = Σ_{i∈S}(β_i − b)².        (1)

*Paso 2, dos cotas de la suma sobre `d`.*
(a) `Σ_d P_b(d) ≤ m` (para cada uno de los `m` valores de `d_0` la suma es a lo sumo 1).
(b) `P_b(d) ≤ C^m m^{−m/2}`: se exponen los vértices en orden; dadas las aristas a los anteriores, el grado del
`i`-ésimo pide un valor exacto de una binomial de `m−i` ensayos con `p ∈ [σ(−2),σ(2)]`, de probabilidad
`≤ C/√(m−i+1)`; el producto es `≤ C^m/√(m!)`. Hay a lo sumo `m(s+1)^m` sucesiones `d`.

*Paso 3, suma sobre `S`.* Para todo `a > 0` fijo y `1 ≤ m ≤ n`,

    Σ_{|S|=m} exp(−a m D_S) ≤ (C_a n / m^{3/2})^m.                             (2)

En efecto, se redondea `b` a `b'` en una red de paso `m^{−1/2}`: `Σ(β_i−b')² ≤ D_S + 1`, que cuesta `e^{am}`. Para `b'`
fijo la suma es `≤ (1/m!)(Σ_{i≤n} exp(−am(β_i−b')²))^m ≤ (1/m!)(C_a n/√m)^m`, comparando con la integral gaussiana (el
`+1` se absorbe porque `n/√m ≥ 1`). La red tiene `O(√m)` puntos.

*Paso 4, caso `s ≤ √m`.* `Cs² ≤ Cm`. De (1), (2b) y (2), la esperanza del número de `S` de orden `m` con spread `≤ s` es

    ≤ m (s+1)^m · C^m m^{−m/2} · (Cn/m^{3/2})^m ≤ (C₁ n(s+1)/m²)^m ≤ 16^{−m}   si m ≥ 4√(C₁ n(s+1)).

*Paso 5, caso `s > √m`.* Sea `m ≥ K√(n(s+1))`. Entonces `m ≥ K√n·m^{1/4}`, o sea `m ≥ K^{4/3} n^{2/3}`. Los `β_i` son
distintos y separados por `≥ 2/n`, así que `D_S ≥ c m³/n²`. Parto en dos el exponente de (1). Una mitad da
`Cs² − (c/2)mD_S ≤ Cs² − c''m⁴/n² ≤ Cs² − c''K⁴s² ≤ 0` para `K` grande. La otra mitad, con (2a) y (2), da
`m(Cn/m^{3/2})^m ≤ m(C/K²)^m ≤ 16^{−m}` para `K` grande.

*Paso 6.* `m ≥ K√n`. Sumando `16^{−m}` sobre los pares `(m,s)` con `0 ≤ s < n` y `m ≥ K√(n(s+1))`, el total es
`≤ 2n·16^{−K√n} < 1` para todo `n ≥ 1` si `K` es grande. Algún `G` no tiene ninguno de esos `S`. ∎

**C1.** Con `s = ⌊√n⌋`: `g_{√n}(n) ≤ C'n^{3/4}`. Lo que sí es lineal es `s = ηn` con `η` fijo (AKS), y T1 dice que
`g_s = Ω(n)` obliga a `s = Ω(n)`. En `G(n,½)` el enunciado `g_{C√(n log n)} = n` es cierto; vale para ese grafo, no para
el mínimo.

**Restricción sobre los exponentes.** Si `g_s(n) ≥ a·n^c s^{c'}` para `1 ≤ s ≤ n`, entonces `c + σc' ≤ (1+σ)/2` para
todo `σ ∈ [0,1]`, o sea `c ≤ ½` y `c + c' ≤ 1`. El mejor caso compatible es `c = c' = ½`. La recta que pedía el
encargo (`c + c'/2 = 1`, para llegar a `Ω(n)` en `s = √n`) no es posible.

## 2. T2: la escalera se reduce a su último peldaño

**Enunciado.** Son equivalentes: (i) existen `a, c, c' > 0` con `g_s(n) ≥ a n^c s^{c'}` para todo `n` y `1 ≤ s ≤ n`;
(ii) existen `a₀, c₀ > 0` con `g_1(n) ≥ a₀ n^{c₀}` para todo `n`.

*Prueba.* (i)⇒(ii): `s = 1`. (ii)⇒(i): `g_s ≥ g_1`, y `g_s(n) ≥ min(n, s+1) ≥ s` porque cualquier conjunto de `s+1`
vértices tiene spread `≤ s`. La media geométrica da `g_s(n) ≥ √a₀·n^{c₀/2}s^{1/2}`. ∎

Los peldaños `s ≥ n^τ` son gratis y no aportan a `s = 1`. Además (ii) no da `F ≥ n^c`: falta pasar de spread 1 a
regular, que es el endgame Q del repo (`documentos/factory_2026-11-13/P/INFORME.md`, P5), también abierto. La
dirección trivial es `g_1 ≥ F`: si `F(n) ≥ n^c`, vale (ii).

## 3. T3: lo que da AKS en el medio

**Enunciado.** Para todo `K ≥ 1` hay `s₀, κ > 0` tales que `g_s(n) ≥ Ks` si `s₀ ≤ s ≤ κn`.

*Prueba.* Tomo `ε = 1/(4K)`, achicado si hace falta para AKS Teor. 1.2 (enunciado citado del informe P, no releído en el
PDF). `G` o su complemento tiene densidad `≥ ½`, y complementar no cambia el spread. Sale `Y` con `|Y| ≥ κ₁(ε)n` y
spread `≤ ε|Y|`. Un subconjunto al azar de `m = ⌈Ks⌉ ≤ |Y|` vértices tiene, por Hoeffding y unión sobre sus `m`
vértices, spread `≤ εm + C√(m log m) ≤ 2εm ≤ s` con probabilidad positiva, para `m` grande según `K`. ∎

Contra T1, para `s = n^σ` con `σ < 1` queda la brecha entre `ω(1)·n^σ` y `n^{(1+σ)/2}`.

## 4. El primer lema

> **E1(c₀)** (ABIERTO). Existe `a₀ > 0` tal que todo grafo de `n` vértices tiene un inducido de orden `≥ a₀n^{c₀}` con
> spread `≤ 1`.

Daría la interpolación con exponentes `(c₀/2, ½)`. Por T1, `c₀ ≤ ½`.

**Primer paso que falla.** La bajada por mitades: de spread `s` a `s/2` conservando una fracción `ρ` deja
`m·s^{log₂ρ}` vértices. Desde `m = n^{1−o(1)}` y `s = εm` eso es polinomial sólo si `ρ > ½` fijo, y ese paso universal está
refutado (`H_r`, P1 del informe P). No repito ese entierro. La variante mínima que lo esquiva es empezar más abajo:

> **Sublema S82** (ABIERTO). Existen `τ, θ > 0` y `n₀` tales que todo `G` de orden `n ≥ n₀` tiene un inducido `H` con
> `|H| ≥ n^τ` y `spr(H) ≤ |H|^{1−θ}`.

T3 da `spr(H) ≤ ε|H|` con `ε` constante; S82 pide ganar una potencia. No alcanza para E1, pero es necesario: E1(c₀)
implica S82 con cualquier `τ < c₀` y `θ < 1`. T1 no lo contradice, porque con `s = m^{1−θ}` sólo pide
`m ≤ (C²n)^{1/(1+θ)}`, salvo constantes. Tampoco sé probar S82: el incremento de densidad de AKS paga
`(ε/6)^{(144/ε²)ln 2}`, que con `ε = n^{−θτ}` es vacío.

## 5. Testigos

| Testigo | Qué pasa con E1 y T1 |
|---|---|
| `G(n,½)` | No contradice E1: el informe 13 cita `F` de orden `n^{2/3}` (KSW, no releído), y `g_1 ≥ F` |
| `G ⊔ Ḡ` | Contiene a `G` con la mitad de los vértices: `g_s(G ⊔ Ḡ) ≥ g_s(G)`. Sobrevive, exponente intacto |
| `Q_t[G]`, `Q_t` regular de orden `t` | Con `S` óptimo en cada copia el grado es `deg_S + r|S|`: `g_s(Q_t[G]) ≥ t·g_s(G)`. Sobrevive |
| Paley y circulantes primos | Son regulares: `g_0 = n`. Sin un vértice tienen spread `≤ 1`, así que `g_1 ≥ n−1`. No prueban nada sobre E1 |
| Host «código-ventana» | Según `documentos/COLAe_sintesis_2026-09-02.md` §1, `G[W]` es `G(m/2,½)` con `|W| = m/2`. Entonces `g_s(H) ≥ g_s(G(m/2,½))`: no es más duro que `G(n,½)` para la escalera. Sus sesgos de orden alto viven en los cruces `W × (V∖W)`, que la escalera no necesita usar. Sobrevive |
| β-modelo de T1 | Testigo nuevo y el más exigente de la lista: `g_s ≤ C√(n(s+1))` en todas las escalas |

## 6. Control (hecho; segundos, un núcleo)

Son controles a tamaño chico: no prueban órdenes ni asintótica. Se corrió dos veces, con la misma semilla y la misma
salida.

1. **Paso 1 de T1.** Enumeración exhaustiva de los `2^15` grafos con `m = 6`, en 4 vectores `β` al azar en `[−1,1]`,
   27.776 pares (β, sucesión de grados). La identidad de comparación tiene error `1,0e−14`. La cota de (1) en su forma
   explícita, `log(P_β/P_b) ≤ (s/2)Σ|δ_i| − 0,052(m−2)D_S`, se cumple en todas: el máximo de `razón − cota` es `−0,151`.
2. **Suma (2).** Con `n = 20` y `a = 0,026`, la suma exacta sobre `S` contra `(n/m^{3/2})^m` da una `C_a` efectiva de
   3,24, 4,07, 4,58 y 4,87 para `m = 4, 6, 8, 10`. Crece porque la gaussiana `e^{−am(β−b)²}` es más ancha que `[−1,1]` a
   este tamaño: la `C_a` asintótica es del orden de `√(π/a) ≈ 11`.
3. **`g_s` exacto a `n = 16`.** Recorre todos los subconjuntos. Tres muestras de cada modelo, `g_0` a `g_5`:
   - β-modelo: `[7,8,10,11,12,12]`, `[6,8,9,11,12,13]`, `[6,8,9,11,11,12]`.
   - `G(n,½)`: `[6,10,11,13,14,15]`, `[7,10,12,13,14,15]`, `[8,10,12,13,14,15]`.

   El β-modelo queda por debajo en cada `s ≥ 1`, con `F = g_0` parecido en los dos. Es la dirección que predice T1;
   a este `n` no dice nada sobre los exponentes.

Salida de la corrida:

```
sucesiones 27776 error identidad 1.021405182655144e-14 max(razon-cota) -0.1507735289578772
n=20 m 4 C efectiva en (2) 3.24
n=20 m 6 C efectiva en (2) 4.069
n=20 m 8 C efectiva en (2) 4.584
n=20 m 10 C efectiva en (2) 4.866
beta g_0..g_5 [7, 8, 10, 11, 12, 12]
beta g_0..g_5 [6, 8, 9, 11, 12, 13]
beta g_0..g_5 [6, 8, 9, 11, 11, 12]
unif g_0..g_5 [6, 10, 11, 13, 14, 15]
unif g_0..g_5 [7, 10, 12, 13, 14, 15]
unif g_0..g_5 [8, 10, 12, 13, 14, 15]
```

Script:

```python
import math,random,itertools
random.seed(82)
f=lambda x:math.log1p(math.exp(x))
sg=lambda x:1/(1+math.exp(-x))
# (1) identidad de comparacion y cota del Paso 1, exhaustivo m=6
m=6; E=list(itertools.combinations(range(m),2))
worst=-9;err=0;tests=0
for rep in range(4):
    B=[random.uniform(-1,1) for _ in range(m)]; b=sum(B)/m; D=sum((x-b)**2 for x in B)
    P={};Q={}
    lp=[(math.log(sg(B[i]+B[j])),math.log(1-sg(B[i]+B[j]))) for i,j in E]
    q=(math.log(sg(2*b)),math.log(1-sg(2*b)))
    for g in range(1<<len(E)):
        d=[0]*m;a=c=0
        for k,(i,j) in enumerate(E):
            if g>>k&1: d[i]+=1;d[j]+=1;a+=lp[k][0];c+=q[0]
            else: a+=lp[k][1];c+=q[1]
        d=tuple(d);P[d]=P.get(d,0)+math.exp(a);Q[d]=Q.get(d,0)+math.exp(c)
    for d in P:
        r=math.log(P[d]/Q[d]); s=max(d)-min(d)
        ex=sum((B[i]-b)*d[i] for i in range(m))-sum(f(B[i]+B[j])-f(2*b) for i,j in E)
        err=max(err,abs(r-ex))
        bd=s/2*sum(abs(x-b) for x in B)-0.052*(m-2)*D
        worst=max(worst,r-bd);tests+=1
print("sucesiones",tests,"error identidad",err,"max(razon-cota)",worst)
# (2): suma exacta sobre S contra (n/m^1.5)^m, n=20, a=0.026
n=20;be=[-1+2*i/(n-1) for i in range(n)]
for m in (4,6,8,10):
    t=0
    for S in itertools.combinations(be,m):
        b=sum(S)/m;t+=math.exp(-0.026*m*sum((x-b)**2 for x in S))
    print("n=20 m",m,"C efectiva en (2)",round(t**(1/m)/(n/m**1.5),3))
# g_s exacto, n=16, beta-modelo vs G(n,1/2)
def gs(A,n):
    best=[0]*n
    for X in range(1,1<<n):
        k=X.bit_count(); lo=99;hi=0;Y=X
        if k<=best[0]: continue
        while Y:
            v=(Y&-Y).bit_length()-1;Y&=Y-1
            e=(A[v]&X).bit_count()
            if e<lo:lo=e
            if e>hi:hi=e
        for s in range(hi-lo,n):
            if best[s]<k:best[s]=k
            else:break
    return best[:6]
n=16;be=[-1+2*i/(n-1) for i in range(n)]
for name in("beta","unif"):
    for r in range(3):
        A=[0]*n
        for i in range(n):
            for j in range(i):
                if random.random()<(sg(be[i]+be[j]) if name=="beta" else .5):A[i]|=1<<j;A[j]|=1<<i
        print(name,"g_0..g_5",gs(A,n))
```

## Qué queda probado

- T1 (PROBADO, sin gate): existe `C` absoluta y, para cada `n`, un grafo con `g_s ≤ C√(n(s+1))` en todo `s` a la vez.
  Lo único que se usa es `φ'' ≥ 0,104` en `[−2,2]` y cuentas de binomiales.
- C1 (REFUTADO): el dato de partida `g_{√n}(n) = Ω(n)` es falso, porque `g_{√n}(n) = O(n^{3/4})`. La interpolación con
  `c + c'/2 = 1` es imposible; si vale alguna, sus exponentes cumplen `c ≤ ½` y `c + c' ≤ 1`.
- T2 (PROBADO): la escalera entera equivale a su peldaño `s = 1` en forma polinomial.
- T3 (PROBADO, con AKS Teor. 1.2 citado del informe P y no releído en el PDF): `g_s ≥ K s` en `s₀(K) ≤ s ≤ κ(K) n`.

## Qué no

- E1 (`g_1 ≥ n^{c₀}`) y S82 (spread `|H|^{1−θ}` en un `H` de orden `n^τ`) siguen ABIERTOS.
- Aun con E1, falta pasar de spread 1 a regular (Q). La ruta no llega por sí sola a `F ≥ n^c`.
- No cotejé si Dyson–McKay enuncian T1 con `s > 0`.

## Primer paso que falla o falta

La bajada por mitades necesita retención `ρ > ½` por paso, y eso está refutado (`H_r`, P1 de
`documentos/factory_2026-11-13/P/INFORME.md`). La variante que lo esquiva arranca de un `H` con spread sublineal en una
potencia, y ahí el primer hueco es S82: ganar `|H|^{−θ}` sobre el `ε` constante de AKS. El incremento de densidad de AKS
lo hace vacío con `ε = n^{−θτ}`.

## Siguiente paso concreto

1. Atacar S82 en el β-modelo y en sus mezclas. Es el testigo más duro conocido para la escalera y, en él, `g_s` sale de
   escoger una ventana de `β` de ancho `≈ s/m`. Hay que ver si toda la dificultad de S82 es de ese tipo («grado esperado
   casi lineal en un parámetro oculto»). Si lo es, hay que buscar un lema de regularidad que encuentre la ventana.
2. Confrontar T1 con el informe 96 (refutador de esta misma ruta), si llega.

ESTADO: PARCIAL — `g_{√n} = Ω(n)` queda refutado y el techo `g_s ≤ C√(n(s+1))` probado; la interpolación equivale a `g_1 ≥ n^{c₀}`, que sigue abierto, y el sublema que falta es S82.
