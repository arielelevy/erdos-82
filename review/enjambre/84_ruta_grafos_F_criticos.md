# Encargo 84 · Grafos `F`-críticos

24/12/2026 · Claude Opus 5.6, una sesión retomada dos veces, sin subagentes. **Sin gate.**
Notación: `f(n) = min F(G)` sobre `|V(G)| = n`; «máximo» es un regular inducido de orden `F(G)`; `ν` es el mayor
número de máximos disjuntos dos a dos y `τ` el menor conjunto de vértices que los corta a todos.

## 0. Respuesta corta

| Cláusula del núcleo | Resultado | Etiqueta |
|---|---|---|
| Todo vértice queda fuera de algún máximo | Vale en todo contraejemplo mínimo, para todo `c ≤ 1` | PROBADO (Lema 1) |
| Los máximos forman una familia intersecante | **Falsa** en todo contraejemplo mínimo si `c ≤ 1/2`: hay más de `n^{1−2c}/2` máximos disjuntos | REFUTADO (Teorema 2) |
| La rigidez contradice `F(G) < n^c` | Sin objeto. Probar «es intersecante» equivale exactamente a probar `f(n) ≥ αn^c` | PROBADO (Corolario 3) |

La variante que sobrevive es la opuesta, un **empaquetamiento** `S(A)` (§3). También equivale a una cota potencia, así que
es una reformulación y no un escalón más fácil.

## 1. Primer lema: enunciado y prueba

**Contraejemplo mínimo.** Dados `0 < α ≤ 1` y `0 < c ≤ 1`, es un grafo `G` con `n` vértices y `F(G) = f(n) = k`, donde `n` es el
menor entero con `f(n) < αn^c`. El núcleo toma `α = 1`; con `α` chico se fuerza a que `n` sea grande.

**Lema 1 · PROBADO.** `F(G−v) = k` para todo `v`. Es decir, todo vértice queda fuera de algún máximo.

*Prueba.* `f` es no decreciente, porque un inducido de un inducido es inducido. Por minimalidad,
`α(n−1)^c ≤ f(n−1) ≤ f(n) < αn^c`. Como `αn^c − α(n−1)^c ≤ α ≤ 1`, ese intervalo semiabierto contiene a lo sumo un entero:
`f(n−1) = f(n) = k`. Entonces `k = f(n−1) ≤ F(G−v) ≤ F(G) = k`. ∎

**Teorema 2 · PROBADO.** Sea `0 < c ≤ 1/2`, `0 < α ≤ 1` y `G` un contraejemplo mínimo. Sea
`s₀ = min{ n/2, n^{1−c}/(2cα) }`. Entonces:
1. `F(G−S) = k` para todo `S` con `|S| ≤ s₀`; luego `τ(G) > s₀`.
2. Todo máximo tiene otro disjunto de él. La familia nunca es intersecante.
3. `ν(G) > s₀/k > min{ n^{1−c}/(2α), n^{1−2c}/(2cα²) } ≥ n^{1−2c}/2`.

*Prueba.* (1) Sea `1 ≤ s = |S| ≤ s₀`. Por el valor medio, `n^c − (n−s)^c ≤ c·s·(n−s)^{c−1} ≤ c·s·(n/2)^{c−1} < 2c·s·n^{c−1}`,
porque `2^{1−c} < 2`. Luego `α(n^c − (n−s)^c) < 1`. Por minimalidad,
`F(G−S) ≥ f(n−s) ≥ α(n−s)^c > αn^c − 1 > k − 1`. Es entero y `≤ k`: vale `k`.
(2) Se toma `S = R`, un máximo. Hace falta `k ≤ s₀`:
- `k < αn^c ≤ √n ≤ n/2` si `n ≥ 4`. Los `n ≤ 3` no son contraejemplos, porque `f(1), f(2), f(3) = 1, 2, 2` superan a `√n`.
- `k < αn^c ≤ n^{1−c}/(2cα)` porque `2cα² ≤ 1` y `n^{2c} ≤ n`.

(3) Se eligen máximos disjuntos de a uno. Mientras la unión de `j` de ellos tenga `jk ≤ s₀` vértices, (1) da otro afuera. Al
detenerse, `jk > s₀`, y `k < αn^c` da la cota. Para la última desigualdad, `α ≤ 1`, `2c ≤ 1` y `n^{1−c} ≥ n^{1−2c}`. ∎

**Corolario 3 · PROBADO.** Fijos `c ∈ (0, 1/2]` y `α ∈ (0, 1]`, son equivalentes:
- (a) todo contraejemplo mínimo tiene su familia de máximos intersecante;
- (b) no hay contraejemplo, es decir, `f(n) ≥ αn^c` para todo `n`.

(b) ⇒ (a) es vacía; (a) ⇒ (b) es el Teorema 2(2). La cláusula intermedia no puede probarse antes que la conclusión.

**Alcance de «REFUTADO».** Para `c ≤ 1/2` la refutación es bajo la propia hipótesis del núcleo: *si* hay contraejemplo mínimo,
la cláusula es falsa en él. No afirmo que lo haya; con `α = 1` y `c < 1/2` sería un grafo con `F < n^c`, desconocido.

**Testigo sin condiciones, `1/2 < c ≤ log₃ 2 ≈ 0,631` · PROBADO.** Con `α = 1`, el mínimo es `n = 4`: `f(1), f(2), f(3) = 1, 2, 2`
cumplen `≥ n^c` y `f(4) = 2 < 4^c`. `P₄` es extremal, sus máximos son los seis pares de vértices, y hay pares disjuntos. Dado AKS
Teor. 1.4 (citado en el repo, no releído), en ese rango hay infinitos `n` con `f(n) < n^c`: la hipótesis del núcleo vale y la
cláusula es falsa. Para `log₃ 2 < c ≤ 1` el mínimo es `n = 3`; ahí sí es intersecante (§5), sin interés asintótico.

**Defecto de la formulación.** Para un `c` fijo «el menor tal `n`» es un solo grafo finito, y la hipótesis «para infinitos `n`» no
se usa. Por eso `α` es necesario para cualquier argumento con `n` grande.

## 2. Lo que sí queda de estructura

- **PROBADO (herencia).** Todo inducido propio `H` cumple `F(H) ≥ α|H|^c`: es la minimalidad.
- **PROBADO (no es un producto), sólo con `α = 1`.** `G` no es `Q[H]` con `|Q|, |H| ≥ 2`: `F(Q[H]) ≥ F(Q)F(H) ≥ |Q|^c|H|^c = n^c`.
  Con `α < 1` queda `α²n^c` y no hay contradicción. Con hijos distintos tampoco (06, §5.2).
- **PROBADO (dispersión).** Para todo peso `w ≥ 0` de suma 1 hay un máximo `R` con `w(R) ≤ k/⌊s₀⌋`: se borran los `⌊s₀⌋` vértices más
  pesados y cada uno de los restantes pesa `≤ 1/⌊s₀⌋`. Es lo contrario de una familia concentrada.

## 3. Variante mínima y sublema que falta

**`S(A)` · ABIERTO.** Para un `A > 0` existe `k₀` tal que, para todo `k ≥ k₀` y todo `d`: si `V(H)` se parte en al menos `k^A`
conjuntos de orden `k`, cada uno con `H[R_i]` `d`-regular, entonces `F(H) > k`.

**Proposición 4 · PROBADO.** `S(A)` para algún `A` ⟺ existe `c > 0` con `f(n) ≥ n^c` para todo `n` grande. En detalle:
- `S(A)` ⇒ existe `α > 0` con `f(n) ≥ α·n^{1/(A+3)}` para todo `n ≥ 1`; `α` depende de `A` y de `k₀`.
- `f(n) ≥ n^c` para todo `n` grande ⇒ `S(A)` para todo `A > 1/c − 1`.

*Prueba.* (⇒) Sea `c = 1/(A+3) < 1/3`. Como `f → ∞` (Ramsey), hay `N` con `f(n) ≥ k₀` si `n > N`. Se toma
`α ≤ min(2^{−1/A}, 1)` con `αN^c < 1`. Si hubiera contraejemplo, el mínimo tiene `n > N`, luego `k ≥ k₀`. El Teorema 2 da más de
`n^{1−2c}/2` máximos disjuntos, con a lo sumo `k < n^c` grados posibles: más de `n^{1−3c}/2` comparten un grado `d`. Como
`1 − 3c = cA`, son más de `n^{cA}/2 ≥ α^A n^{cA} > k^A`. `S(A)` en su unión da `F(G) > k`, absurdo.
(⇐) `H` tiene `n ≥ k^{A+1}` vértices, así que `F(H) ≥ n^c ≥ k^{c(A+1)} > k` si `k ≥ 2` es grande. ∎

**Primer paso que no cierra.** Dado el empaquetamiento, hallar un regular de orden mayor que `k`. Lo inmediato es una subfamilia `I`
con cruces equilibrados: `Σ_{j∈I, j≠i} e(x, R_j)` constante en `x ∈ R_i` y en `i ∈ I`. No tengo ningún argumento que la produzca:
la hipótesis fija los grados dentro de cada `R_i` y no dice nada de los cruces. Es la misma dificultad de sumas constantes que
E₁ y B₂ salvan sólo con pocas entradas de conflicto, y acá no hay tal cota.
**Costo.** `S(A)` equivale a la meta; el grado común y la partición no la abaratan más que en el exponente (`1/(A+1)` pasa a
`1/(A+3)` al ir y volver).

## 4. Testigos

El Teorema 2 habla de contraejemplos mínimos, y ninguno de estos grafos lo es de forma conocida para `c ≤ 1/2`. Se revisa
(i) si el testigo tiene máximos disjuntos y (ii) si amenaza a `S(A)`. Para (ii) basta esto: si `F(H) ≥ β|H|^γ` con `β, γ` fijos en una
familia, esa familia no refuta `S(A)` con `A > 1/γ − 1`. Vale para el grafo del testigo, no para todos sus inducidos.

| Testigo | (i) | (ii) |
|---|---|---|
| `G(n,½)` | No decidido. `F = Θ(n^{2/3})` a.a.s. (KSW, dado por bueno), así que `k² ≫ n` y el conteo de abajo no sirve | Sobrevive con `A > 1/2` |
| `G ⊔ Ḡ` | Si `F(G ⊔ Ḡ) = F(G)`, sí: `R` en `G` y su copia en `Ḡ`. Si es mayor, no decidido | `F(G) ≤ F(G ⊔ Ḡ) ≤ 2F(G)`: conserva el exponente; no crea ni quita obstrucción |
| `Q_t[G]` (orden `2t` por el de `G`, altos `K_t[G]`) | No decidido en general | `F ≥ t·F(G)`: el exponente no baja. Con `α = 1`, §2 lo excluye como contraejemplo mínimo si `G` tiene al menos 2 vértices |
| Paley y circulantes | El grafo entero es regular: hay un único máximo, `V`, y **no** es crítico. Falla el Lema 1, sin contradicción porque `F = n` | `F = n`: sobrevive |
| Código-ventana | No decidido | `G[W]` es `G(m/2, ½)`: `F ≥ Ω(m^{2/3})` a.a.s.; sobrevive con `A > 1/2` |

**Lema 5 · PROBADO.** Si `H` es inducido regular de orden `k` en un grafo transitivo en vértices de orden `N` y `k² < N`, hay un
automorfismo `g` con `V(H) ∩ gV(H) = ∅`. *Prueba.* El promedio de `|V(H) ∩ gV(H)|` sobre el grupo es `k²/N < 1`. ∎
El umbral `k < √N` es el mismo `c = 1/2` del Teorema 2. No se aplica al propio grafo transitivo con `H` máximo si es regular
(`k = N`), sino a regulares chicos.

## 5. Control hecho

**(a) Exhaustivo, grafos etiquetados con `F = f(n)`** (script A, segundos):

| `n` | `f(n)` | extremales | críticos | intersecantes |
|---|---|---|---|---|
| 2 | 2 | 2 | 0 | 2 |
| 3 | 2 | 6 | 6 | 6 |
| 4 | 2 | 12 | 12 | **0** |
| 5 | 3 | 500 | 200 | 500 |
| 6 | 3 | 3480 | 3480 | **0** |

Cuando `f(n) = f(n−1)` (`n = 3, 4, 6`) todos los extremales son críticos, como dice el Lema 1. Con `n = 5`, `f(5) > f(4)` y la
criticidad falla en 300 de 500: hace falta la minimalidad, no alcanza con ser extremal. El caso `n = 7` no terminó
(sesión cortada) y no se usa.

**(b) Aritmética del Teorema 2(2)** (script B): 996 ternas `(c, α, n)` compatibles, 0 fallas, margen mínimo 0,507.

No prueban nada asintótico; las pruebas son las de §1 y §3.

```c
// Script A
#include <stdio.h>
int main(){for(int n=2;n<=6;n++){int E=n*(n-1)/2,S=1<<n;long tot[9]={0},crit[9]={0},inter[9]={0},ci[9]={0};
for(long g=0;g<(1L<<E);g++){int a[8]={0},e=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++,e++)if(g>>e&1){a[i]|=1<<j;a[j]|=1<<i;}
int best=0,m=0;static int L[128];
for(int s=1;s<S;s++){int p=__builtin_popcount(s);if(p<best)continue;int d=-1,ok=1;
for(int i=0;i<n;i++)if(s>>i&1){int x=__builtin_popcount(a[i]&s);if(d<0)d=x;else if(d!=x){ok=0;break;}}
if(!ok)continue;if(p>best){best=p;m=0;}L[m++]=s;}
int in=S-1,I=1;for(int i=0;i<m;i++){in&=L[i];for(int j=0;j<i;j++)if(!(L[i]&L[j]))I=0;}
tot[best]++;crit[best]+=!in;inter[best]+=I;ci[best]+=(I&&!in);}
int f=1;while(!tot[f])f++;printf("n=%d f=%d %ld %ld %ld %ld\n",n,f,tot[f],crit[f],inter[f],ci[f]);}}
```

```python
# Script B: si a(n-1)^c <= k < a n^c, entonces a(n-k)^c > k-1
from math import ceil
bad=N=0; mn=9
for ci in range(1,51):
    c=ci/100
    for a in (1,.5,.1):
        for n in list(range(4,3000))+[10**5,10**6,10**7]:
            k=ceil(a*n**c-1e-9)-1
            if k<1 or k<a*(n-1)**c-1e-12: continue
            N+=1; g=a*(n-k)**c-(k-1); mn=min(mn,g); bad+=g<=0
print("ternas",N,"fallas",bad,"margen min",mn)
```

## 6. Antecedentes en el repo

Busqué «contraejemplo mínimo», «crítico», «intersecante», «empaquetamiento» y «regulares disjuntos» en `MAPA.md`, `historia/`,
`documentos/` y `review/`. No apareció esta ruta; sólo «vértices críticos» de primalidad (`F3_primos_F_chico.md`), que es otra
noción. No es un entierro repetido. Leí 06 §§1–5 y 35 §§1–4; no leí enteros 07 ni 13, y no hice búsqueda bibliográfica externa.

## 7. Cierre

**Qué queda probado.** Lema 1, Teorema 2, Corolario 3, Proposición 4, Lema 5 y el testigo `P₄`, sin gate.
**Qué no.** Ninguna cota nueva para `f(n)`: el exponente que da esta ruta hoy es ninguno. `S(A)` está abierto para todo `A`.
**Primer paso que falla.** «Los máximos forman una familia intersecante»: en un contraejemplo mínimo con `c ≤ 1/2`, `ν > n^{1−2c}/2`.
**Siguiente paso concreto.** No seguir con familias intersecantes. Si se retoma, atacar `S(A)` en el caso `d = 0`: `H` partido en
`k^A` independientes de orden `k`, buscar un regular de orden mayor que `k`. Antes, decidir si ese caso ya equivale a la meta, como
pasa con el enunciado completo; si equivale, cortar la ruta.

ESTADO: REFUTADO — el primer lema (todo vértice evitado) vale, pero la familia de máximos de un contraejemplo mínimo nunca es intersecante si `c ≤ 1/2`, y pedirlo equivale a la meta.
