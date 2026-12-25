# Encargo 80 · Ruta hacia `n^c`: contar los grafos con `F` chico

24/12/2026 · frente 80 del enjambre (tandas 5 a 8, objetivo `17442acd`). Autor: Claude Opus 5.6, sin subagentes.
**Sin gate.** Papel, más un control exhaustivo de segundos (§7). No se usó `~/howe82`.

Notación. `N(n,k)` es la cantidad de grafos etiquetados en `[n]` con `F(G) < k`; `f(n) = min F`; `E_n = C(n,2)`.
`log` sin base es `log₂`, `ln` es natural.

## 0. Resumen

El núcleo tiene dos mitades: (I) el factor de conteo tiende a cero; (II) ese factor fuerza estructura explícita.

| # | Enunciado | Etiqueta |
|---|---|---|
| A | Hay un modelo de aristas independientes con `p_e ∈ [½−ε/2, ½+ε/2]` y `F < C₃√(n ln n/ε)` salvo probabilidad `≤ 2^{−√n}` | PROBADO (§2) |
| B | Para todo `½ < c < 1`: `log N(n,n^c) ≥ E_n − O_c(n^{4−4c} ln² n)` | PROBADO (§3) |
| C | Para todo `½ < c < 1` y toda familia `𝒫` con `log|𝒫_m| ≤ (1−η)C(m,2)`, `η > 0`, hay grafos con `F < n^c` sin ningún inducido en `𝒫` de orden `≥ 8 log n/η + 2`. **La mitad (II) es falsa en ese rango para toda familia de baja entropía** | PROBADO (§4) |
| D | La mitad (I) es falsa para `c > 2/3`: el factor tiende a 1 | PROBADO (§5) |
| D′ | Para `c < 2/3` el factor es `≤ 2^{−n^{2−3c−o(1)}}` | PROBADO, dada la cota inferior de KSW (sin leer la fuente) (§5) |
| L | Si `𝒫` cumple `F(P) ≥ |P|^γ` y `c′γ > c`, la mitad (II) con exponentes `(c, c′)` equivale a `f(n) ≥ n^c` para `n` grande | PROBADO (§6) |
| V | Si `f(n−b) < k`, entonces `N(n, k+b) ≥ 2^{C(b,2)}`: el conteo salta de 0 a muchos | PROBADO (§6) |
| — | La mitad (II) para algún `c ≤ ½` | ABIERTO; por L, no es un escalón sino el objetivo mismo |

## 1. Primer lema de la ruta y entierros previos

**Primer lema (L80).** Existen `η > 0`, `0 < c, c′ < 1` y una familia `𝒫` cerrada por isomorfismo, con
`log|𝒫_m| ≤ (1−η)C(m,2)` para `m` grande, tales que para `n ≥ n₀` todo grafo de `n` vértices con `F(G) < n^c`
contiene un inducido en `𝒫` de orden `≥ n^{c′}`.
Con `F(P) ≥ |P|^γ` en `𝒫` y `c′γ > c` daría `F(n) ≥ n^c`.

Leo «familia explícita donde `F` se calcula a mano» como familia de baja entropía. Es una lectura mía y está en la
hipótesis. Cubre cografos, ancho modular acotado, productos lexicográficos, transitivos y Cayley (tabla de
`42_potencia_ruta_nueva.md` §4) y toda propiedad hereditaria propia (Lema 4.2). No cubre familias genéricas, como
«todos los regulares»; con ésas L80 es la meta reescrita.

**Entierros que ya tocaban la ruta.** No la cortan del todo:
- `documentos/nota_structural_intractability_draft_v0.md` §3.2 y `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`
  l. 82: contenedores, porque `F ≥ k` no es una restricción local de cardinal acotado. Es un argumento sobre el
  método, no una refutación del enunciado; `documentos/equipo_2026-10-07/C2_renovacion.md` l. 24 lo deja
  «condicional», sin certificado de entierro.
- `42_…md` §4 (Lema E): ninguna familia de baja entropía aparece en `G(n,½)` más allá de `O(log n)`. No toca este
  núcleo, porque `F(G(n,½))` es del orden de `n^{2/3}` y L80 sólo habla de grafos con `F < n^c`.

Lo nuevo acá es llevar ese filtro **adentro** de `{F < n^c}` para todo `c > ½`.

## 2. El modelo tipado

`V = [n]`, `x_i = i/n`, `0 < ε ≤ ½`, aristas independientes con `p_ij = ½ + (ε/2)(x_i + x_j − 1)`. Entonces
`p_ij ∈ [½−ε/2, ½+ε/2] ⊆ [¼, ¾]`. Es la idea de AKS y Dyson–McKay (grados esperados dispersos), con dispersión `ε`
ajustable; no la presento como novedad.

**Lema 2.1 (grados prescritos) · PROBADO.** Hay `C₁` absoluta tal que, con aristas independientes de probabilidades
en `[¼,¾]` sobre `k` vértices, para toda sucesión `d`: `P(deg = d) ≤ (C₁/√k)^k`.
*Prueba.* (i) Una suma de `r` Bernoulli independientes con `p ∈ [¼,¾]` toma cada valor con probabilidad `≤ A/√r`:
`|1−p+pe^{it}|² = 1 − 2p(1−p)(1−cos t) ≤ 1 − (3/8)(2t²/π²)` en `|t| ≤ π`, luego el módulo de la función característica
es `≤ exp(−3rt²/(8π²))`, y se integra.
(ii) Sea `R` el conjunto actual, `|R| = r ≥ 2`, y `A′ ⊂ R` con `⌊r/2⌋` vértices. Se revelan las aristas internas de `A′`.
Cada `v ∈ A′` necesita entonces un número exacto de vecinos en `R∖A′`; esos eventos usan aristas disjuntas, así que
son independientes, cada uno de probabilidad `≤ A√(2/r)`. Reveladas también ésas, queda el mismo problema en
`R∖A′`, de orden `⌈r/2⌉`, con aristas sin revelar y otros grados prescritos.
(iii) Con `r₀ = k`, `r_{j+1} = ⌈r_j/2⌉`: `P ≤ Π_j (A√2/√r_j)^{⌊r_j/2⌋}`. Como `Σ_j ⌊r_j/2⌋ = k−1`, `r_j ≥ k2^{−j}` y
`Σ_j j⌊r_j/2⌋ = O(k)`, sale `ln P ≤ −½k ln k + O(k)`. ∎

**Lema 2.2 (un regular tiene casi todo su `x` en una ventana) · PROBADO.** Sea `n ≥ e⁸`. Salvo probabilidad
`≤ Σ_{k≥4} 2n^{−2k}`, para todo `S` con `|S| = k ≥ 4` y `G[S]` regular, quitando de `S` los `t = ⌈k/ln n⌉` vértices de
mayor `x` y los `t` de menor `x`, el resto cae en un intervalo de `x` de largo `≤ δ_k = 23 ln n/(ε√k)`.
*Prueba.* Para `T ⊆ S`, `|T| = t`, la suma `X_T = Σ_{v∈T} deg_S(v)` es una suma de `≤ tk` Bernoulli independientes con
coeficientes 1 o 2. Hoeffding: `P(|X_T − E X_T| ≥ λ) ≤ 2exp(−λ²/(2tk))`. Con `λ = k√(8t ln n)` es `≤ 2n^{−4k}`, y hay
`≤ n^k 2^k ≤ n^{2k}` pares `(S,T)`.
Además `E deg_S(v) = a_S + (ε/2)(k−2)x_v`, con `a_S` independiente de `v`. Sean `T` y `B` los `t` de arriba y los `t` de
abajo. Si `G[S]` es regular, `X_T = X_B`, luego `(ε/2)(k−2)t(x̄_T − x̄_B) ≤ 2λ`, y como `k ≤ 2(k−2)`:
`x̄_T − x̄_B ≤ 8√(8 ln n/t)/ε ≤ 8√8 ln n/(ε√k) ≤ δ_k`. Los vértices del medio tienen `x` entre `max_B x ≥ x̄_B` y
`min_T x ≤ x̄_T`. Si `2t ≥ k` no hay medio y no hay nada que probar. ∎

**Teorema A · PROBADO.** Hay `C₃` absoluta y `n₀` tales que, para `n ≥ n₀` y `0 < ε ≤ ½`,
`P(F(G) ≥ C₃√(n ln n/ε)) ≤ 2^{−√n}`.
*Prueba.* Sea `K = C₃√(n ln n/ε) ≥ √n`; se puede suponer `K ≤ n`. Fuera del evento malo de 2.2 (de probabilidad `≤ 3n^{−2K}` si
sólo se piden los `k ≥ K`), un regular de orden `k ≥ K` pertenece a la familia **determinista** de los `S` que
cumplen la conclusión de 2.2. Su cardinal es `≤ n^{2t} · n · C(M,j)`, con `j = k−2t` y `M ≤ δ_k n + 1 ≤ 2δ_k n`. Para `n` grande
`t ≤ 2k/ln n ≤ k/4`, luego `n^{2t} ≤ e^{4k}` y `j ≥ k/2`. Si `M < j` no hay ninguno; si no, `Y = 4eδ_k n/k ≥ eM/j ≥ e` y
`C(M,j) ≤ Y^j ≤ Y^k`. Con 2.1 y los `≤ k` grados posibles, el número esperado de regulares de orden `k` en la familia es

    ≤ k · n · e^{4k} · (4e·23·n ln n/(ε k^{3/2}))^k · (C₁/√k)^k ≤ n² · (C₂ n ln n/(ε k²))^k.

Con `C₃² = 8C₂` la base es `≤ 1/8` para `k ≥ K`, y la suma en `k ≥ K` es `≤ 2n²·8^{−K}`. ∎

Con `ε = ½` da `F = O(√(n ln n))`, algo peor que AKS (`√n·log^{3/4} n`) y que Dyson–McKay (`√n`). Alcanza para lo que sigue
y no depende de leer esas fuentes.

## 3. Cuántos grafos hay con `F < n^c`, `c > ½`

**Teorema B · PROBADO.** Para todo `½ < c < 1` hay `C(c)`, `n₀(c)` tales que para `n ≥ n₀`:
`log N(n, n^c) ≥ E_n − C(c)·n^{4−4c} ln² n`. En particular `log N(n,n^c) = (1−o(1))E_n`.
*Prueba.* Se toma `ε = 2C₃² n^{1−2c} ln n → 0`. El umbral de A es `n^c/√2 < n^c`. La entropía del modelo es
`H ≥ E_n(1−ε²)`, porque `1 − h(½+u) ≤ 4u²` y `|u| ≤ ε/2`. Si `𝒜 = {F < n^c}` y `q = P(𝒜ᶜ) ≤ 2^{−√n}`, entonces
`H ≤ 1 + log|𝒜| + qE_n`. Luego `log|𝒜| ≥ E_n − ε²E_n − 2`, y `ε²E_n = O_c(n^{4−4c} ln² n)`. ∎

**Consecuencia para contenedores.** Una cota de contenedores tiene la forma `log N ≤ (π+o(1))E_n`, y extrae estructura
cuando `π < 1`. Para todo `c > ½` se tiene `π = 1`: el conteo no distingue `{F < n^c}` de todos los grafos en el orden `n²`.

## 4. La mitad (II) es falsa para todo `c > ½`

**Teorema C · PROBADO.** Sean `½ < c < 1`, `0 < η ≤ 1`, `m₀ ≥ 1` y `𝒫` una familia cerrada por isomorfismo con
`log|𝒫_m| ≤ (1−η)C(m,2)` para `m ≥ m₀`. Para `n ≥ n₀(c,η,m₀)` hay un grafo de `n` vértices con `F(G) < n^c` y sin inducidos
en `𝒫` de orden `m ≥ 8 log n/η + 2`. Más: el modelo de §3 cumple las dos cosas con probabilidad `→ 1`.
*Prueba.* En el modelo de §3 cada grafo etiquetado sobre un `m`-conjunto tiene probabilidad `≤ ((1+ε)/2)^{C(m,2)}`. Entonces

    E #{S : |S| = m, G[S] ∈ 𝒫} ≤ n^m · 2^{(1−η)C(m,2)} · 2^{−C(m,2)} (1+ε)^{C(m,2)} = 2^{m[log n − (η − log(1+ε))(m−1)/2]}.

Como `ε → 0`, `log(1+ε) ≤ η/2` para `n` grande. Si `m − 1 ≥ 8 log n/η`, el corchete es `≤ −log n`; el término es `≤ n^{−m}` y la
suma tiende a 0. El umbral supera `m₀` para `n` grande. Se junta con el Teorema A. ∎

**Corolario 4.1 · PROBADO.** L80 es falso para todo `c ∈ (½,1)`, todo `c′ > 0`, todo `η > 0` y toda `𝒫` como ahí:
el inducido garantizado tiene orden `O_η(log n)`, no `n^{c′}`.

**Lema 4.2 · PROBADO.** Toda propiedad hereditaria `𝒫` que no contiene a todos los grafos cumple la hipótesis con algún
`η(𝒫) > 0`. *Prueba.* `𝒫` omite un `H` de `h ≥ 2` vértices. Un empaquetamiento codicioso da `≥ a_h m²` conjuntos de `h` vértices en `[m]` con
a lo sumo un vértice común de a dos (cada elegido bloquea `≤ C(h,2)C(m−2,h−2)` conjuntos), con `a_h > 0` y `m ≥ m₀(h)`. Usan pares disjuntos y cada uno
excluye al menos un patrón: `|𝒫_m| ≤ 2^{C(m,2)}(1−2^{−C(h,2)})^{a_h m²}`. ∎

Así, ni «sin `H` inducido», ni perfectos, ni cografos, ni ancho modular `≤ s` aparecen forzados. Si se permite `η → 0`, la prueba sigue valiendo
mientras `η ≥ 4ε`, con `ε ≍_c n^{1−2c} ln n`: hasta familias de codimensión `n^{1−2c+o(1)}` quedan excluidas, con tope `8 log n/η + 2`.

## 5. La mitad (I): cuándo el factor tiende a cero

`hom(G(n,½)) ≤ 2 log n` a.a.s. (primer momento), así que casi todo grafo tiene `hom < n^c` y el factor del núcleo es
`(1+o(1))·N(n,n^c)/2^{E_n}`.

**Proposición D · PROBADO.** Si `c > 2/3`, el factor tiende a 1. *Prueba.* Por 2.1, el número esperado de regulares de orden `k`
en `G(n,½)` es `≤ k(en/k)^k(C₁/√k)^k = k(eC₁n/k^{3/2})^k`, que suma `o(1)` sobre `k ≥ n^c`. ∎

**Proposición D′ · PROBADO, dada la cota inferior de KSW.** Supongo: para todo `e < 2/3`, `P(F(G(m,½)) ≥ m^e) → 1` (Krivelevich–Sudakov–Wormald;
**no leí la fuente**). Entonces, para `0 < c < 2/3` y `θ > 0`, si `n` es grande, `N(n,n^c)/2^{E_n} ≤ 2^{−n^{2−3c−θ}}`.
*Prueba.* `{F < k}` con `k` fijo es hereditaria. Por Shearer sobre los `m`-subconjuntos (cada par queda cubierto `C(n−2,m−2)` veces),

    log N(n,k) / C(n,2) ≤ log N(m,k) / C(m,2)   para m ≤ n.     (*)

Con `m = ⌈n^{3c/2+θ/4}⌉` (y `θ` chico para que `m ≤ n`; achicar `θ` sólo refuerza la conclusión) y `k = n^c`, `N(m,k) ≤ ½·2^{C(m,2)}` para `n` grande. Luego
`log N(n,k) ≤ E_n − E_n/C(m,2) ≤ E_n − n²/m²`. ∎

**Lectura.** Para `½ < c < 2/3` el déficit `E_n − log N` está entre `n^{2−3c−o(1)}` y `n^{4−4c+o(1)}`. El factor tiende a cero muy rápido y aun así no
fuerza estructura (Teorema C): **«tan rápido que fuerza estructura» falla aunque la mitad (I) sea cierta.** El exponente exacto del déficit queda ABIERTO.

## 6. Qué pasa con `c ≤ ½`

**Proposición L · PROBADO.** Sean `𝒫` con `F(P) ≥ |P|^γ` para todo `P ∈ 𝒫`, y `c′γ > c > 0`. Son equivalentes: (a) para `n` grande todo `G` con
`F(G) < n^c` tiene un inducido en `𝒫` de orden `≥ n^{c′}`; (b) `f(n) ≥ n^c` para `n` grande.
*Prueba.* (b)⇒(a): vacuidad. (a)⇒(b): si `F(G) < n^c`, entonces `F(G) ≥ n^{c′γ} > n^c`, absurdo. ∎

Por eso, para `c ≤ ½`: (1) refutar L80 en esa forma exige grafos con `F < n^c`, es decir bajar el techo conocido `√n` (sin construcción:
`13_techo_bajo_raiz_de_n.md`); (2) probarlo es probar `F(n) ≥ n^c`. No hay escalón intermedio en el enunciado; sólo podría haberlo en el método.

**Proposición V (salto del conteo) · PROBADO.** Si `f(n−b) < k`, `1 ≤ b < n`, entonces `N(n, k+b) ≥ 2^{C(b,2)}`. *Prueba.* `G₀` extremal de orden `n−b` y `B` arbitrario
sobre los otros `b` vértices: `F(G₀ ⊔ B) ≤ F(G₀) + b < k + b`. ∎

O sea que `N(n, 2n^c)` es `≥ 2^{C(⌊n^c⌋,2)}` apenas `f(n−⌊n^c⌋) < n^c`. Un método de conteo que quiera concluir `f(n) ≥ n^c` tiene que bajar `log N` desde
`E_n ≈ n²/2` hasta menos de `≈ n^{2c}/2`. Una cota `2^{(π+o(1))E_n}` con `π > 0`, o con `π = 0` y error `o(n²)` sin tasa, no llega.

**Primer paso que falta (sublema `S_c`) · ABIERTO.** Para algún `c < ½`: existe `π < 1` con `log N(n,n^c) ≤ π·E_n` para infinitos `n`. Es lo mínimo para que el método
de contenedores tenga algo que decir. Es **necesario** para `f(n) ≥ n^c` (con `N = 0` vale trivialmente) y no suficiente (Prop. V). Por (*), alcanzaría verificarlo con
`N(m, n^c)` para un solo `m ≤ n`, pero con `m` potencia de `n`: es un enunciado de gran desvío, `P(F(G(m,½)) < m^{c″}) ≤ 2^{−(1−π)C(m,2)}`. El Teorema A muestra que
es falso para `c″ > ½`. No tengo ruta para `c″ < ½`, y aun probado no daría la mitad (II).

## 7. Testigos y control

| Testigo | Qué pasa | Etiqueta |
|---|---|---|
| `G(n,½)` | `F < n^c` a.a.s. si `c > 2/3` (Prop. D): contradice L80 ahí, por el Lema E de 42. Para `c < 2/3` no satisface la hipótesis, dado KSW | PROBADO / dado KSW |
| `G ⊔ Ḡ` | Con `G` del modelo de §3 y `½ < c₁ < c`: `F ≤ 2F(G) < 2n^{c₁}`. Si `𝒫` es hereditaria, un inducido en `𝒫` deja la mitad de su orden en un lado (`𝒫` o su familia de complementos, misma entropía), así que tampoco hay de orden `n^{c′}`. También contradice L80 | PROBADO |
| Sustituciones `Q_t[G]`, `Q_t` de orden `t` | `F(Q_t[G]) ≤ tF(G)`: el grado externo es constante en cada módulo, así que un regular inducido corta a cada módulo en un regular. Con `G` del modelo de §3 (`c₁ < c`) y `t = n^{o(1)}`, se conserva `F < (tn)^c`; para `𝒫` hereditaria el tope es `t·O(log n) = n^{o(1)}`. Contradice L80 | PROBADO |
| Paley, circulantes primos | Son regulares: `F = n`. No cumplen `F < n^c`; L80 no los toca. Quitarles un vértice da el problema Q₀, ajeno a este núcleo | PROBADO (inmediato) |
| Host «código-ventana» (`documentos/COLAe_sintesis_2026-09-02.md`) | Está definido por `hom` y sesgos, no por `F`. No sé si cumple `F < n^c` para algún `c < 1` | ABIERTO, no decide |

**Control (exhaustivo sobre los grafos etiquetados de `n ≤ 7` vértices; C, 1,4 s).** Va `N(n,k)` y `r = log N(n,k)/C(n,2)`:

| `k` | `n=3` | `n=4` | `n=5` | `n=6` | `n=7` |
|---|---|---|---|---|---|
| 3 | 6 (0,8617) | 12 (0,5975) | 0 | 0 | 0 |
| 4 | — | 56 (0,9679) | 500 (0,8966) | 3480 (0,7843) | 0 |
| 5 | — | — | 1010 (0,9980) | 30310 (0,9925) | 1620990 (0,9823) |
| 6 | — | — | — | 32596 (0,9995) | 2025940 (0,9976) |

- `r` no crece con `n` en ninguna fila, como dice (*).
- Con `k = 4`, `N` pasa de 3480 en `n = 6` a 0 en `n = 7`: cae de golpe, sin pasar antes por valores chicos.
- Los regulares etiquetados de orden `n = 3,…,7` son 2, 8, 14, 172 y 932, y `√n·P(regular)^{1/n}` vale 1,091, 1,189, 0,948,
  1,021 y 0,878: compatible con el Lema 2.1, sólo para sucesiones constantes y `p = ½`.

El control revisa cuentas; no prueba nada asintótico y no contrasta los Teoremas A a C, que son para `n` grande.

```c
#include <stdio.h>
#include <math.h>
int main(){ static long N[9][10];
 for(int n=3;n<=7;n++){ int E=n*(n-1)/2; long h[9]={0}, reg=0;
  for(unsigned g=0; g<(1u<<E); g++){ unsigned a[7]={0}; int e=0,F=1;
   for(int i=0;i<n;i++)for(int j=i+1;j<n;j++,e++) if(g>>e&1){a[i]|=1u<<j;a[j]|=1u<<i;}
   for(unsigned S=3;S<(1u<<n);S++){ int s=__builtin_popcount(S); if(s<=F)continue; int d=-1,ok=1;
     for(int v=0;v<n&&ok;v++) if(S>>v&1){int x=__builtin_popcount(a[v]&S); if(d<0)d=x; else if(x!=d)ok=0;}
     if(ok)F=s; }
   h[F]++; if(F==n)reg++; }
  long c=0; for(int k=1;k<=n+1;k++){N[n][k]=c; if(k<=n)c+=h[k];}
  printf("n=%d regulares=%ld  P^(1/n)*sqrt(n)=%.3f\n",n,reg,pow((double)reg/(1u<<E),1.0/n)*sqrt(n)); }
 for(int k=3;k<=7;k++){ printf("k=%d:",k); double p=2;int mono=1;
  for(int n=k;n<=7;n++){ if(!N[n][k]){printf(" n=%d N=0",n);continue;}
   double r=log2(N[n][k])/(n*(n-1)/2); if(r>p+1e-12)mono=0; p=r; printf(" n=%d N=%ld r=%.4f",n,N[n][k],r);}
  printf(" monotona=%d\n",mono);} }
```

## 8. Cierre

**Autorrevisión.** Rehíce las cuentas de A a V en una segunda pasada, sin cambios en los enunciados. No es un gate: es el mismo autor.

**Qué queda probado.** Teoremas A, B, C, Lema 4.2, Proposiciones D, L y V; D′ dada la cota inferior de KSW. El primer lema L80 es falso para todo `c ∈ (½,1)`.

**Qué no.** Nada sobre `c ≤ ½`: ahí L80 equivale al objetivo y sigue abierto. Tampoco se excluyen familias `𝒫` de entropía casi completa.

**Primer paso que falla.** «El factor chico fuerza estructura»: para `½ < c < 2/3` el factor es muy chico (dado KSW) y el conjunto es de entropía `(1−o(1))E_n`.

**Siguiente paso concreto.** No seguir esta ruta con familias de baja entropía. Lo único con contenido propio es `S_c`: decidir si `P(F(G(m,½)) < m^{c″})` puede ser
`2^{−Ω(m²)}` para algún `c″ < ½`. Es necesario para `n^c` y no alcanza.

**Leído en la fuente:** los archivos del repo citados con sección. **Dado por bueno:** Hoeffding, Shearer, y KSW sólo en D′ y en la fila de `G(n,½)` con `c < 2/3`.

ESTADO: REFUTADO — el primer lema (estructura de baja entropía forzada por `F < n^c`) es falso para todo `c ∈ (½,1)`; para `c ≤ ½` equivale a `F(n) ≥ n^c` y sigue abierto.
