# 72 · La reducción bifase del paper A con el teorema de Howe como endgame

24/12/2026. Un agente, sin gate. Sesión cortada dos veces por límite de uso y retomada.

**Resultado.** La ruta cae por los dos lados. (1) Howe como endgame no mejora ninguna tasa: la bifase lo aplica a un
grafo más chico. (2) El paso uniforme, hipótesis (i) de `thm:reduction`, es **falso para todo par `(ρ,θ)` fijo**: hay
grafos de spread 2 en los que ningún subgrafo inducido de orden `≥ ρm` tiene spread `≤ 1`.

Notación: `spr(G) = Δ − δ`; `G` admite un paso `(ρ,θ)` si hay `H` inducido con `|H| ≥ ρ|G|` y `spr(H) ≤ θ·spr(G)`;
`p = log(1/θ)/log(1/ρ)`.

## Qué queda probado

### 1. Howe no sirve de endgame útil — PROBADO

Sea `h` no decreciente con `F(G) ≥ h(|G|)` para **todo** grafo `G`. La bifase da `F(G) ≥ h(M)`, con `M` el orden del
subgrafo de spread `≤ 1`, y `M ≤ n`. Entonces `h(M) ≤ h(n)`, que ya se tenía sin la fase 1. Vale en particular para la
lectura candidata con `log₄` (informe 16): la fase 1 sólo puede empeorarla. Para ganar, el endgame tiene que ser mejor
en spread `≤ 1` que en general, y Howe no distingue spread.

Tampoco vale «retención `> ½` ⟹ `n^c`» con este endgame. El Corolario `cor:weak` da `h(ρn^{1−1/p})`, que con
`h = ω(log)` es otra vez `ω(log n)`. Para `n^c` hace falta (Q) polinomial, y Howe no la da.

### 2. Lema 1 — PROBADO, con un insumo externo (McKay–Wormald 1990)

> Para todo `ρ ∈ (0,1)` y todos los enteros `0 ≤ w < s` existe `m₀ = m₀(ρ,s,w)` tal que para todo `m ≥ m₀` hay un
> grafo `G` de orden `m` con `spr(G) = s` en el que todo `S ⊆ V(G)` con `|S| ≥ ρm` cumple `spr(G[S]) > w`.

**Corolario (hipótesis (i) refutada).** Dado `(ρ,θ) ∈ (0,1)²`, se toma `s = 2`, `w = 1`: `spr(H) ≤ 2θ < 2` obliga a
`spr(H) ≤ 1`, y el Lema 1 lo impide. No hay ningún par admisible, ni siquiera con `p ≤ 1`. Subir el umbral de parada
de 1 a otra constante `s₀` no lo arregla: se toma `s > s₀` entero y `w = ⌊θs⌋ < s`.

**Insumo.** McKay–Wormald 1990, con el enunciado que transcribe `documentos/vara_8b_cita_2026-08-26.md` §1 (no volví a
abrir el artículo). Sea `X` uniforme en los grafos de `k` vértices (`= G(k,½)`) y `κ = √(2/π)`. Para cada constante
`B` hay `C_B ≥ 1` tal que, si `|e_v − k/2| ≤ B` para todo `v`,
`P(deg_X = e) ≤ C_B(κ/√k)^k`, y si además `Σe_v` es par, `P(deg_X = e) ≥ C_B^{-1}(κ/√k)^k`.
Deducción: acá `λ = ½ + O(1/k)`, así que `(2λ^λ(1−λ)^{1−λ})^{C(k,2)} = e^{O(1)}`; cada factor `C(k−1,e_v)2^{−(k−1)}`
es `κk^{−1/2}(1+O(1/k))`, y la exponencial de `γ₂` es `O(1)`.

**Prueba.** Sea `c = ⌊(m−1)/2⌋`. Se eligen grados `d_v ∈ {c, c+1, …, c+s}`, con cada valor tomado por
`m/(s+1) + O(1)` vértices y suma par (si es impar se sube en uno el grado de un vértice de grado `c`). Sea `X ~ G(m,½)` y `D` el
evento `deg_X = d`. Hay que ver que `P(∃S malo | D) → 0`, donde `S` es malo si `|S| ≥ ρm` y `spr(X[S]) ≤ w`.
Se escribe `T = V∖S`, `t = |T|`, `k = m − t ≥ ρm`. Por el insumo, `P(D) ≥ C^{-1}(κ/√m)^m`.

*Caso A, `t ≤ T₀` (constante a fijar en B).* Se fijan `T` y el mínimo `a` de los grados de `X[S]`. Para `v ∈ S` sea
`b_v = |N(v) ∩ T|`; las `b_v` son `Bin(t,½)` independientes entre sí y de `X[S]`. En `D` y `S` malo,
`deg_S(v) = d_v − b_v ∈ {a,…,a+w}`. Condicionando en las `b_v`, la probabilidad de que `X[S]` tenga exactamente los
grados `d_v − b_v`, que distan `O(T₀+s)` de `k/2`, es `≤ C(κ/√k)^k`. Luego

    P(D, S malo con mínimo a) ≤ C(κ/√k)^k · Π_{v∈S} P(b_v ∈ d_v − {a,…,a+w}).

Para la clase `d_v = c+j` ese factor es `q_j = P(b ∈ {c+j−a−w, …, c+j−a})`. Al variar `j` en `0..s` cada valor de `b`
cae en a lo sumo `w+1` ventanas, así que `Σ_j q_j ≤ w+1`, y por la desigualdad de las medias
`Π_j q_j ≤ ((w+1)/(s+1))^{s+1}`. Cada clase conserva `≥ m/(s+1) − O(T₀+1)` vértices en `S`; el producto es
`≤ C'·((w+1)/(s+1))^m`. Además `(κ/√k)^k/(κ/√m)^m = κ^{−t}m^{t/2}(m/k)^{k/2} ≤ C''m^{T₀/2}`. Sumando sobre los
`≤ m` valores de `a` y los `≤ (T₀+1)m^{T₀}` conjuntos `T`, la probabilidad condicionada es
`≤ C'''·m^{3T₀/2+1}·((w+1)/(s+1))^m → 0`, porque `w < s`.

*Caso B, `T₀ < t ≤ (1−ρ)m`.* Se usa `C(j,⌊j/2⌋)2^{−j} ≤ 1/√(j+1)`. Se fija `T`. Los tres grupos de aristas son
independientes y se exponen en este orden:

- Dentro de `S`, vértice por vértice: dado lo anterior, el grado de `v_i` depende de `k−i` aristas nuevas y tiene que
  caer en `w+1` valores. Da `≤ k·(w+1)^k/√(k!) ≤ k(w+1)^k(e/k)^{k/2}` (el factor `k` es por `a`).
- Entre `T` y `S`: `b_v` queda determinado para cada `v ∈ S`. Da `≤ t^{−k/2}`.
- Dentro de `T`: los grados quedan determinados; de igual modo, `≤ (e/t)^{t/2}`.

Dividiendo por `P(D)`, con `≤ 2^m` conjuntos `T` y `m^{m/2}k^{−k/2}t^{−t/2} ≤ 2^{m/2}`:

    P(∃T de este tipo | D) ≤ C·m·K^m·max_t t^{−k/2} ≤ C·m·K^m·T₀^{−ρm/2},   K = 2(w+1)√(2e)/κ.

Con `T₀ = (2K)^{2/ρ}`, que depende sólo de `ρ` y `w`, queda `≤ C·m·2^{−m} → 0`. ∎

**Alcance.** El testigo es aleatorio (existencia, no construcción) y el `m₀` que da la prueba es enorme (el control B sugiere que
el efecto aparece a `m` de cientos): no contradice las mediciones del
paper a `m ≤ 44`, pero sí impide leerlas como asintótica. No refuta #82 ni (Q).

### 3. Lema 2, independiente de McKay–Wormald — PROBADO

> Si todo grafo de spread `> 1` admite un paso `(ρ,θ)` de pendiente `p`, entonces `p ≤ 3/2`. Para `θ = ½`: `ρ ≤ 2^{−2/3} < 0,63`.

**Prueba.** W.h.p. `spr(G(n,½)) ≤ 4√(n log n)`. Iterando el paso se llega a un inducido de spread `≤ 1` y orden
`≥ ρ·n·(4√(n log n))^{−1/p} = n^{1−1/(2p)−o(1)}`. Por la exposición del caso B, la esperanza del número de `S` de orden
`k` con spread `≤ 1` en `G(n,½)` es `≤ (en/k)^k·k·2^k(e/k)^{k/2}`, que sumada sobre `k ≥ An^{2/3}` tiende a 0 para `A` constante
grande. Luego `1 − 1/(2p) ≤ 2/3`. ∎

El Lema 1 da más, pero este sólo usa descendientes de `G(n,½)` y mejora el techo `0,841` de `thm:ceiling` sin suponer
nada de `γ`. El `0,70`–`0,775` medido a `m ≤ 44` queda por encima de `0,63`: no puede ser el valor uniforme
asintótico (el Lema 1 ya excluye cualquier constante).

### 4. Consecuencia para el paper A — PROBADO

`thm:reduction`, `cor:weak` y `thm:ceiling` son implicaciones correctas con **antecedente falso**: vacías como están
enunciadas. El Problema (P) (`ρ > ½`, `θ = ½`, todo grafo de spread `> 1`) tiene respuesta **no**. `thm:band` y las
cuentas de la sección 3 del paper no se tocan. `paper/unificado/` repite `thm:reduction` y el problema (P).

## Relación con lo que ya estaba en el repo

- El caso `θ = ½`, `ρ > ½` **ya salía** del lema `H_r` (`documentos/factory_2026-11-11/CIERRE.md`, l. 18: todo halving
  de `H_r(G)` retiene `≤ ½ + 1/(2r)`): basta `r` grande. Ahí se usó para la equivalencia de `P_L` con #82; no encontré
  que se hubiera pasado a (P) ni al paper, y la búsqueda fue por `grep`, no exhaustiva. El mismo cierre registra que
  toda pareja fija de `P_L` equivale a #82.
- Lo que agrega el Lema 1: todos los pares a la vez, ya en spread 2, y sin sustituciones. TC-2 (spread 2 → `≤ 1`)
  sin la cláusula de `F` chico es falso para toda retención constante.

## Los testigos

| Testigo | Qué le hace a la ruta |
|---|---|
| `G(n,½)` | Obliga `p ≤ 3/2` (Lema 2) |
| `G ⊔ Ḡ` | Con `m` impar y `G` como en el Lema 1 pero con grados centrados `c−1, c, c+1`, `c = (m−1)/2` (la prueba es la misma), `Ḡ` tiene los mismos tres grados y `spr(G ⊔ Ḡ) = 2`; si `S` tiene densidad `≥ ρ`, una mitad la tiene, y ahí el spread es `≥ 2`. La refutación persiste |
| `Q_t[G]`, `Q_t` regular | Igual: spread 2, y algún bloque tiene densidad `≥ ρ`; lo de afuera suma lo mismo a todo el bloque. Persiste |
| Paley y circulantes primos | Spread 0: el paso no se aplica. No dicen nada de (i); son casos de (Q) |
| Código-ventana | **No lo analicé.** No hace falta para refutar; sí haría falta para la variante de abajo |

## Control chico

**A. Exhaustivo.** Todos los subconjuntos, 8 grafos por orden, con grados `c−1, c, c+1` en tercios (`c = ⌊(m−1)/2⌋`; el
muestreo es por intercambios, no uniforme exacto). «R₁»: mayor inducido de spread `≤ 1`; «F»: mayor inducido regular.

| m | R₁ | F |
|---|---|---|
| 9 | 7 8 8 8 7 8 7 8 | 5 5 6 6 5 5 6 5 |
| 12 | 9 11 10 11 9 10 10 10 | 6 8 6 6 7 7 8 7 |
| 15 | 12 12 12 12 12 12 14 12 | 8 10 10 9 9 8 9 8 |
| 18 | 14 13 14 14 15 15 14 15 | 10 10 10 11 9 12 10 10 |
| 21 | 17 18 16 17 18 16 16 18 | 12 10 10 10 12 12 10 10 |
| 24 | 19 19 21 17 19 18 19 20 | 12 12 12 12 13 13 14 14 |

A estos órdenes `R₁/m ≈ 0,8` y **no se ve caer**: el control no confirma el Lema 1 ni lo contradice.

**B. Dónde se vería (heurística, no prueba).** Mayor `k` con primer momento `≥ 1`, tomando `|N(v) ∩ T|` hipergeométrica
e independiente entre vértices:

| m | 12 | 24 | 48 | 96 | 192 | 384 | 768 | 1536 |
|---|---|---|---|---|---|---|---|---|
| k | 9 | 19 | 33 | 54 | 87 | 139 | 221 | 352 |
| k/m | 0,75 | 0,79 | 0,69 | 0,56 | 0,45 | 0,36 | 0,29 | 0,23 |
| k/m^(2/3) | 1,72 | 2,28 | 2,50 | 2,58 | 2,61 | 2,63 | 2,64 | 2,64 |

En `m = 24` predice 19 y la mediana medida es 19. Predice que la retención cruza `½` entre `m = 96` y `m = 192`, y que
`R₁` crece como `m^(2/3)`. Eso explicaría la meseta `0,70`–`0,775` del paper a `m ≤ 44`: el rango quedaba corto.

Script de A (C, `gcc -O3`, menos de 1 s, un núcleo):

```c
#include <stdio.h>
#include <stdlib.h>
#define P __builtin_popcount
static unsigned A[32];
static void gen(int m){            /* grados c-1,c,c+1 en tercios; Havel-Hakimi + 2-switches */
  int c=(m-1)/2,n=m/3,d[32],r[32],s=0;
  for(int i=0;i<m;i++){d[i]=i<n?c-1:i<m-n?c:c+1;s+=d[i];A[i]=0;}
  if(s%2)d[0]++;
  for(int i=0;i<m;i++)r[i]=d[i];
  for(;;){int b=0;for(int i=1;i<m;i++)if(r[i]>r[b])b=i;
    int k=r[b];if(!k)break;r[b]=0;unsigned u=1u<<b;
    while(k--){int j=-1;for(int i=0;i<m;i++)if(!(u>>i&1)&&(j<0||r[i]>r[j]))j=i;
      if(r[j]<=0)abort();r[j]--;u|=1u<<j;A[b]|=1u<<j;A[j]|=1u<<b;}}
  for(long q=0;q<400L*m*m;q++){int a=rand()%m,b=rand()%m,x=rand()%m,y=rand()%m;
    if(a==b||a==x||a==y||b==x||b==y||x==y)continue;
    if((A[a]>>b&1)&&(A[x]>>y&1)&&!(A[a]>>x&1)&&!(A[b]>>y&1)){
      A[a]^=1u<<b|1u<<x;A[b]^=1u<<a|1u<<y;A[x]^=1u<<y|1u<<a;A[y]^=1u<<x|1u<<b;}}
  for(int i=0;i<m;i++)if(P(A[i])!=d[i])abort();}
int main(void){srand(72);
  for(int m=9;m<=24;m+=3){int R1[8],R0[8];
    for(int t=0;t<8;t++){gen(m);int b1=0,b0=0;
      for(unsigned S=1;S<(1u<<m);S++){int k=P(S);if(k<=b0)continue;
        int lo=99,hi=-1;for(unsigned z=S;z;z&=z-1){int g=P(A[__builtin_ctz(z)]&S);
          if(g<lo)lo=g;if(g>hi)hi=g;if(hi-lo>1)break;}
        if(hi-lo<=1&&k>b1)b1=k;if(hi==lo&&k>b0)b0=k;}
      R1[t]=b1;R0[t]=b0;}
    printf("m=%d spr<=1:",m);for(int t=0;t<8;t++)printf(" %d",R1[t]);
    printf(" | F:");for(int t=0;t<8;t++)printf(" %d",R0[t]);puts("");fflush(stdout);}}
```

Script de B (Python sin paquetes, 4 s):

```python
from math import lgamma,log,exp
lc=lambda n,k: lgamma(n+1)-lgamma(k+1)-lgamma(n-k+1) if 0<=k<=n else -1e300
def kmax(m):
    c=(m-1)//2
    for k in range(m,0,-1):
        t=m-k; best=-1e300
        def p(d,b): return exp(lc(t,b)+lc(m-1-t,d-b)-lc(m-1,d)) if 0<=b<=t and d-b<=m-1-t else 0
        for a in range(max(0,c-1-t),c+2):       # ventana {a,a+1} de grados en S
            q=[p(d,d-a)+p(d,d-a-1) for d in (c-1,c,c+1)]
            if min(q)>0: best=max(best,k/3*sum(map(log,q)))
        if lc(m,k)+best>=0: return k
for m in (12,24,48,96,192,384,768,1536): 
    k=kmax(m); print(m,k,round(k/m,3),round(k/m**(2/3),2),flush=True)
```

## Qué no

- No hay cota nueva para `F(n)`, ni tasa, ni avance sobre `n^c`.
- No probé que el testigo del Lema 1 tenga `F` grande. Lo esperable es `m^{2/3+o(1)}`; el Teorema A del 13/11 da sólo
  el lado superior. Por eso el Lema 1 **no** refuta los enunciados restringidos a `F` chico.

## Primer paso que falla y variante mínima

Falla la **primera** hipótesis, en el último tramo: bajar de spread `O(1)` con pérdida `O(1)` de orden. La variante
mínima que esquiva el Lema 1 pone la alternativa «`F` ya es grande»:

> **(V)** Existen `a, c, γ > 0` y `(ρ,θ)` con `p > 1` tales que todo `G` con `spr(G) > 1` cumple `F(G) ≥ a|G|^c` o admite
> un paso `(ρ,θ)`; y todo `G` con `spr(G) ≤ 1` cumple `F(G) ≥ a|G|^γ`.

**PROBADO:** (V) ⟺ existe `c' > 0` con `F(n) ≥ Ω(n^{c'})`. (⇒) Se itera el paso hasta que `F` sea grande o el spread
`≤ 1`; en ambos casos el orden es `≥ ρn^{1−1/p}`, y sale `c' = (1−1/p)·min(c,γ)`. (⇐) La alternativa vale siempre, con
`c = γ = c'`. O sea: (V) es el problema `n^c` reescrito, no un escalón más fácil. Es la misma conclusión que la del
repo para `P_L`, ahora en el régimen polinomial.

**ABIERTO:** (V), sus dos mitades, y si el testigo del Lema 1 cumple `F ≥ m^c`.

## Siguiente paso concreto

1. Gate del Lema 1 por otro modelo; mirar sobre todo el uso de McKay–Wormald en el caso A, con `X[S]` de grados
   corridos en `O(T₀)`.
2. Si pasa, corregir (P), `tab:status`, el resumen y la sección de mediciones en los dos manuscritos, con decisión de Ariel.
3. No gastar más frentes en pares fijos. Lo que queda vivo es (Q) polinomial, o pareja variable con el término en `F`
   (Teorema U de `factory_2026-11-11/C`).

ESTADO: REFUTADO — el paso uniforme `(ρ,θ)` es falso para todo par fijo (Lema 1, spread 2, vía McKay–Wormald, sin gate), y Howe como endgame no mejora ninguna tasa.
