# Encargo 07 · `F(R − v)` con `R` transitivo en vértices

> **Etiqueta aceptada: ver `review/enjambre/LEEME.md`; lo no revisado por otro agente es PARCIAL.**

24/12/2026. Autor: frente 07 (claude-opus), una sesión retomada tras un corte, sin subagentes. **Sin gate.**
Lean de Howe: `~/howe82` existe y no se usó: el encargo no pide nada formal y Q₀ ya está en `Q0.lean`.

Lecturas en el repo: `review/2026-12-23/F_Q0_y_techo.md`, `documentos/objetivo_2026-11-13/B/{INFORME,TABLAS}.md`,
`documentos/objetivo_2026-11-13/A/INFORME.md` §0–2, `review/2026-12-14/caminos/{GATE_A0_B0_C0_T_P,CRUCE,LLUVIA_astra,LLUVIA_claude}.md`
(C₀, C₁, D₀) y `documentos/equipo_2026-10-07/TANDA2_PIZARRA.md` (cita de KSW).
Lo que **no** leí en la fuente lo marco como «cita sin leer»: el teorema de Burnside sobre grupos de grado primo,
el de Hall sobre subgrupos de Hall, el enunciado exacto de KSW (el repo leyó sólo el abstract) y las cotas de
subgrupos maximales de los grupos simples.

Notación: `Γ = Aut(R)`, `m = |V(R)|`. Principio que usa todo este informe, **O** (PROBADO, elemental; es B7 de B):
si `K ≤ Γ` tiene una órbita `O ≠ V`, entonces `R[O]` es regular (`K` es transitivo sobre `O` y preserva `R[O]`).
Si `R` es transitivo en vértices, se elige `w ∉ O` y `g ∈ Γ` con `g(w) = v`. Así `g(O)` evita `v`, y
`F(R − v) ≥ |O|` para **todo** `v`.

---

## 1. Qué argumento da cada cota conocida y dónde usa la hipótesis

| Clase | Cota | Argumento | Hipótesis extra que usa |
|---|---|---|---|
| SRG (B4) | `(m−1)/2` | `N(v)` es `λ`-regular y `V∖N[v]` es `(d−μ)`-regular | constancia de `λ`, `μ` (no usa simetría) |
| arco-transitivo (B5) | `(√(4m−3)−1)/2` | `max(d, ⌈(m−1)/(d+1)⌉)`: `N(v)` es órbita del estabilizador y el voraz da un independiente | estabilizador transitivo sobre `N(v)` |
| Cayley abeliano de orden compuesto (B6) | `√m` | coclase de un subgrupo de índice primo mínimo `p ≤ √m` | existencia de un subgrupo propio grande (falla en orden primo) |
| transitivo con rango `r` (B7) | `(m−1)/r` | mayor órbita del estabilizador | rango chico |
| circulante primo con `d = |S△aS| < 4τ` (D₀, Astra, gate de un agente) | `l` | copias multiplicativas `x⟨a⟩` que no tocan clases malas | casi-invariancia bajo un multiplicador `a` de orden `l` |
| general (Q₀, Howe et al.) | `ω(log m)` sin tasa | teorema aplicado a `R − v` | ninguna |
| todo grafo de grado `d` | `(m−1)/(min(d, m−1−d)+1)` | Turán / voraz en `R − v` o en su complemento | `d ≤ m^{1−c}` o `d ≥ m − m^{1−c}` da `m^c` |

Las cotas B5–B7 y D₀ son instancias de **O**: una órbita propia grande de algún subgrupo de `Aut(R)`. B4 no usa
simetría: usa una partición equitativa. B6 es **O** con `K = H` actuando por traslaciones.

---

## 2. Extensiones probadas: transitivos de orden compuesto y Cayley no abeliano

### Lema 2.1 (órbitas de un Sylow). PROBADO (elemental; usa Sylow y que todo `p`-grupo tiene una cadena de subgrupos de índice `p`).
Sea `Γ` transitivo de grado `m`, `p | m`, `p^a ‖ m`, y `P ∈ Syl_p(Γ)`.
(a) Toda órbita de `P` tiene tamaño `p^b` con `b ≥ a`.
(b) Para cada `x` y cada `0 ≤ i ≤ b`, algún subgrupo `P_j ≤ P` tiene órbita de `x` de tamaño exactamente `p^i`.

*Prueba.* (a) Se tiene `|Γ| = m|Γ_x|` y `P_x = P ∩ Γ_x` es un `p`-subgrupo de `Γ_x`, así que
`|P : P_x| ≥ |Γ|_p / |Γ_x|_p = p^a`.
(b) Sea `P = P_0 > P_1 > … > P_s = 1` una cadena con índices `p`, y sea `o_j = |P_j : (P_j)_x|`. Entonces
`o_j / o_{j+1} = p / |(P_j)_x : (P_{j+1})_x|`. Como `(P_{j+1})_x = P_{j+1} ∩ (P_j)_x`, ese índice es `≤ p`, y la
razón vale `1` o `p`. La sucesión baja de `p^b` a `1` por factores `1` o `p`, así que pasa por cada `p^i`. ∎

### Corolario 2.2. PROBADO.
Sea `R` transitivo en vértices de orden `m`. Para todo `v`:
- si `m = p^a` con `a ≥ 2`, entonces `F(R − v) ≥ m/p ≥ √m`;
- si `m` no es potencia de primo, entonces `F(R − v) ≥ P(m)`, la mayor potencia de primo que divide a `m`.

*Prueba.* Por 2.1 y **O**, con una órbita de tamaño `p^{a−1} < m` en el primer caso y de tamaño `p^a < m` en el
segundo. ∎
`P(m)` puede ser `Θ(log m)` (primoriales). Esta parte **no** da potencia.

### Proposición 2.3 (transitivo resoluble). PROBADO, módulo el teorema de Hall (cita sin leer, clásico).
Si `Aut(R)` contiene un subgrupo resoluble transitivo y `m` es compuesto, entonces `F(R − v) ≥ √m` para todo `v`.

*Prueba.* Si `m = p^a`, aplicar 2.2. Si no, sean `k ≥ 2` primos que dividen a `m`, y `q^c ‖ m` la menor de sus
potencias de primo; vale `q^c ≤ m^{1/k} ≤ √m`. Sea `π` el conjunto de los otros primos y `H` un `π`-subgrupo de Hall
del subgrupo resoluble transitivo `T`. Como `H_x` es un `π`-subgrupo de `T_x`, la órbita de `x` tiene tamaño
`|H : H_x| ≥ |T|_π / |T_x|_π = m_π = m/q^c ≥ √m`. Ese tamaño es un `π`-número, luego `≠ m`, y la órbita es propia.
Concluye **O**. ∎
Cubre los Cayley sobre cualquier grupo resoluble de orden compuesto, abeliano o no.

### Proposición 2.4 (Cayley sobre cualquier grupo). PROBADO salvo la hipótesis (S).
Sea `R = Cay(G, C)` y `μ(G)` el orden del mayor subgrupo propio. Vale `F(R − v) ≥ μ(G)`: las coclases `gH`
inducen `Cay(H, C∩H)`, ver B6. Además `μ(G) ≥ √|G|` para todo `G` de orden no primo, siempre que valga
**(S)**: `μ(S) ≥ √|S|` para todo grupo simple no abeliano `S` que aparezca como cociente en la inducción de abajo.

*Prueba por inducción.* Sea `G` no simple, con `1 < N ⊲ G` propio.
- Si `|G/N| = p` es primo: o bien `|N| ≥ √m`, o bien `p > √m`. En el segundo caso, Cauchy da un subgrupo de orden
  `p`, propio porque `N ≠ 1`.
- Si `|G/N|` no es primo: por inducción (o por (S) si `G/N` es simple no abeliano) hay `K/N` propio con
  `|K/N| ≥ √(m/|N|)`. Entonces `|K| ≥ √(m|N|) ≥ √m`.

Un `G` simple abeliano tiene orden primo y queda excluido. ∎

Verificado en (S) a mano:
- `A_n`, `n ≥ 5`: `A_{n−1}` sirve, porque `2n ≤ (n−1)!`.
- `PSL(2,q)`: el Borel sirve, porque `q(q−1) ≥ d(q+1)` con `d = gcd(2, q−1)`, para `q ≥ 4`.

Los demás tipos de Lie y los esporádicos quedan **ABIERTOS aquí**. Es esperable por CFSG (los parabólicos tienen
orden `> |S|^{1/2}`), pero no lo leí.

### Qué no se extiende. ABIERTO.
Para transitivos generales de orden compuesto con `Aut(R)` sin subgrupo transitivo resoluble, sólo queda 2.2:
`P(m)`, que no es potencia. La ruta natural es un subgrupo normal minimal `N ⊲ Γ`. Sus órbitas son bloques: si son
propios dan **O**; si `N` es transitivo y abeliano se aplica 2.3. Queda el caso `N = T^k` no abeliano y transitivo.
No lo resolví.

---

## 3. Circulantes de orden primo

### 3.1 El método de órbitas tiene techo `|M|`. PROBADO, módulo el teorema de Burnside (cita sin leer).
Sea `R = Cay(Z_p, C)`, ni completo ni vacío, y `M = {u ∈ Z_p^* : uC = C}` (contiene `±1`). Toda órbita propia de un
subgrupo de `Aut(R)` tiene tamaño `≤ |M|`. Para `C` genérico, `M = {±1}` y la cota que da **O** es 2.

*Prueba.* Por Burnside, un grupo transitivo de grado primo es 2-transitivo o está en `AGL(1,p)`. Si `Aut(R)` fuera
2-transitivo, `R` sería completo o vacío. Luego `Aut(R) = Z_p ⋊ M`. Sea `K ≤ Aut(R)`:
- si `K` contiene una traslación no trivial, contiene `Z_p` y es transitivo;
- si no, `K` se inyecta en `M`, que es cíclico; luego `K = ⟨x ↦ ux + b⟩`, que con `u ≠ 1` fija `c = b/(1−u)`.
  Así `K` está en el estabilizador de `c`, y sus órbitas tienen tamaño `≤ |K| ≤ |M|`.

En grado primo no hay bloques. ∎

Consecuencia: en orden primo, cualquier cota `p^c` necesita conjuntos regulares **que no son órbitas**. Es el
«C₁» que el repo dejó abierto. D₀ es la única robustez conocida de B7 en esta dirección.

### 3.2 Identidad exacta: circulante primo menos un vértice es un grafo de Toeplitz. PROBADO.
Se etiqueta `R − v` por `v+1, …, v+p−1 ↦ 1, …, n`, con `n = p − 1`. Para `i < j` las diferencias `j − i` están en
`[1, n−1]` y nunca dan `0 mod p`. Luego `R − v ≅ T_D`, el grafo de Toeplitz sobre `[1,n]` con `i ~ j ⟺ |i−j| ∈ D`,
donde `D = C ∩ [1, n−1]`. La simetría `C = −C` dice exactamente que `δ ∈ D ⟺ n+1−δ ∈ D` para `2 ≤ δ ≤ n−1`
(símbolo «casi palindrómico»; `δ = 1` es libre). Recíprocamente, todo `D` casi palindrómico sale de un circulante.
Por tanto

    q_circ(p) := min_C F(Cay(Z_p,C) − v) = min { F(T_D) : D ⊆ [1, p−2] casi palindrómico }.

**Corolario (T ⇒ Circ).** Si todo grafo de Toeplitz de `n` vértices tiene `F ≥ c·n^γ`, entonces todo circulante
primo cumple `F(R − v) ≥ c(p−1)^γ`. La recíproca no la tengo: un Toeplitz se sumerge en un circulante, pero eso
acota en la dirección equivocada.

Control (sección 6): con el programa propio, el mínimo sobre símbolos casi palindrómicos reproduce el censo de B en
`p = 5, 7, 11, 13, 17, 19, 23` (2, 4, 6, 6, 8, 8, 10). Con eso queda validado el instrumento, no el censo de B en
general. Sin la restricción palindrómica, el mínimo es más bajo:

| `n` | 10 | 12 | 14 | 16 | 18 | 20 |
|---|---|---|---|---|---|---|
| Toeplitz general | 4 | 4 | 5 | 6 | 6 | 7 |
| casi palindrómico | 6 | 6 | (10; `n+1 = 15` no es primo) | 8 | 8 | — |

Es control finito y no dice nada sobre órdenes de crecimiento.

### 3.3 Lema de composición lexicográfica (multiescala). PROBADO (elemental).
Sean `p` primo, `C = −C ⊆ Z_p^*`, `R ≥ 1`, pasos enteros `0 < a_1 < … < a_L` y `S_i := R·Σ_{j<i} a_j`.
Hipótesis:
(i) `S_{L+1} < p/2`;
(ii) `a_i > S_i` para todo `i`;
(iii) para cada `i` y cada `δ ∈ [1,R]`, el intervalo entero `[δa_i − S_i, δa_i + S_i]` está entero dentro de `C` o
entero fuera de `C` (mirado `mod p`).

Sea `Γ_i` el Toeplitz sobre `[0,R]` con `x ~ y ⟺ |x−y|·a_i ∈ C`. Si `X_i ⊆ [0,R]` induce en `Γ_i` un grafo
`r_i`-regular, entonces `A = {Σ x_i a_i : x_i ∈ X_i}` tiene `Π|X_i|` elementos distintos y `R[A]` es regular de
grado `Σ_i r_i Π_{j<i}|X_j|`. En consecuencia, `F(R − v) ≥ Π_i F(Γ_i)` para todo `v`.

*Prueba.* Sean dos puntos con nivel diferente más alto `i` y `δ = x_i − x'_i ≠ 0`. Su diferencia es `δa_i + e` con
`|e| ≤ S_i < a_i`, así que es no nula. Por (i) y la simetría de `C` no hay vuelta modular. Por (iii), la adyacencia
depende sólo de `|δ|`, es decir, de la adyacencia en `Γ_i`. Los vecinos de un punto con nivel más alto `i` son:
`r_i` opciones de dígito en el nivel `i`, niveles inferiores libres y niveles superiores iguales. Como `|A| < p`,
algún traslado de `A` evita `v`. ∎

**Uso.** El Ataque 2 de Astra (`LLUVIA_astra.md` §C), para `C` con `r ≤ 2^{√log p}` tramos, construye exactamente
pasos con (i)–(iii) y `L = Θ(√log p)` niveles con `R = 2^{√log p}`. Él toma `X_i` homogéneos. Con el lema se puede
tomar `X_i` regular de cualquier grado, y **C₁ se reduce a**: obtener `F(Γ_i) ≥ R^{γ}` en una fracción positiva de
niveles, donde los `Γ_i` son Toeplitz de `R+1` vértices. Eso daría `F(R − v) ≥ p^{Ω(γ)}` en la clase de pocos tramos
(PARCIAL: reducción, no prueba). Hay libertad extra porque en cada nivel `a_i` puede elegirse entre `≈ R²(2S+1)`
candidatos y cada uno da otro `Γ_i`. Sólo con Ramsey el lema da `(log R)^L = exp(Θ(√log p · log log p))`, lo mismo
que los homogéneos.

**Límite.** Para `C` arbitrario (por ejemplo aleatorio), (iii) falla salvo en el nivel 1: no hay intervalos
constantes largos. El lema no sirve fuera de la clase estructurada, y ahí es donde entra 3.4.

### 3.4 Casi todo circulante primo tiene `F(R − v) ≥ p^{2/9−o(1)}`. PARCIAL: depende de KSW, que sólo se leyó por abstract.
Sea `C` uniforme entre los `2^{(p−1)/2}` conjuntos simétricos, es decir, cada par `±δ` entra con probabilidad ½ y de
forma independiente.

*Paso 1 (PROBADO).* Hay `A ⊆ Z_p` con `|A| ≥ (p/3)^{1/3}` tal que `{a,b} ↦ ±(a−b)` es inyectiva en los pares.
Voraz: agregar `x` está prohibido sólo si `x ∈ A`, si `x = a ± (b−c)` o si `2x = a+b`, que son `< 2k³ + k² + k`
valores.

*Paso 2 (PROBADO).* Para ese `A` fijo, `R[A]` tiene la ley exacta de `G(|A|, ½)`: cada arista depende de una moneda
distinta. Esto vale también para todo traslado de `A`.

*Paso 3 (cita).* Krivelevich–Sudakov–Wormald, RSA 38 (2011), arXiv:0808.2023. El abstract, leído por el repo y no
por mí, dice: «with high probability a largest induced regular subgraph of G(n,1/2) has about n^{2/3} vertices».
**Si** eso incluye `≥ n^{2/3−o(1)}` w.h.p., entonces con probabilidad `1 − o(1)` sobre `C` vale
`F(R − v) ≥ p^{2/9 − o(1)}` para todo `v`, y `p^{1/3−o(1)}` con un Sidon de Singer de tamaño `≈ √p` (cita sin leer).

Como cada clase de isomorfismo tiene a lo sumo `(p−1)/2` versiones etiquetadas, lo mismo vale para casi todas las
clases. **Una familia mala, si existe, es una fracción `o(1)` y estructurada.** No dice nada del peor caso.

### 3.5 Peor caso en orden primo. ABIERTO.
No probé `p^c` para todo circulante primo, ni construí una familia con `F(R − v) = p^{o(1)}`.
- Lo que una familia mala tendría que evitar, a la vez:
  - el método de órbitas (cota `|M|`, sin costo);
  - Turán (`d ≤ p^{1−c}` y su complemento);
  - D₀ (multiplicadores casi invariantes);
  - el lema 3.3 (pocos tramos con Toeplitz de dígitos buenos);
  - y la tipicidad de 3.4.
- Los candidatos del repo para homogéneos chicos (intervalos de Astra con dos dígitos, bandas multiplicativas) son
  justamente multiescala. Con 3.3, la intuición es que ahí `F` se **multiplica** por niveles: si los Toeplitz de
  dígitos aleatorios tienen `F ≥ R^γ`, se obtiene `p^{Ω(γ)}`. No los creo buenos candidatos a familia mala.
  Es una heurística, no un resultado.
- Censo: `q/√p ∈ [1,66; 2,16]` para `13 ≤ p ≤ 31` (B). No es evidencia de exponente.

---

## 4. Respuestas a «Decidir»

1. Cada cota es una órbita propia de `Aut(R)` (B5, B6, B7, D₀) o una partición equitativa (B4). La
   arco-transitividad da la órbita `N(v)` del estabilizador. El orden compuesto da un subgrupo propio grande.
2. Circulantes primos: ni prueba de `p^c` ni familia mala. Lo que sí hay:
   - techo del método de órbitas (3.1);
   - identidad con Toeplitz y la suficiencia T ⇒ Circ (3.2);
   - composición multiescala, que reduce C₁ a Toeplitz de dígitos (3.3);
   - `p^{2/9−o(1)}` para casi todo `C`, condicionado a KSW (3.4).
3. Cayley no abeliano: `√m` sobre grupos resolubles (2.3 o 2.4) y sobre todo grupo cuyos cocientes simples cumplen
   (S); verificado para `A_n` y `PSL(2,q)`. Transitivos: `m/p` en orden potencia de primo y `√m` con subgrupo
   transitivo resoluble; en general sólo `P(m)`. Orden primo: igual que el punto 2.
4. Exponente `½` en 2.2 (potencias de primo), 2.3 y 2.4, absoluto y sin constantes ocultas. `2/9` en 3.4, sólo
   para casi todo `C` y condicionado.

## Qué queda probado
**O**, 2.1, 2.2, 2.3 (módulo Hall), 2.4 (módulo (S) fuera de `A_n` y `PSL(2,q)`), 3.1 (módulo Burnside), 3.2 y 3.3.
De 3.4 están probados los pasos 1 y 2.

## Qué no
`p^c` para todo circulante primo. `√m` (o `m^c`) para transitivos sin subgrupo transitivo resoluble. (S) en
general. La cota inferior de KSW leída en la fuente.

## Primer paso que falla o falta
Circulante primo con `C` sin intervalos constantes largos y sin multiplicador casi invariante. Ahí no hay órbitas
(3.1), el lema 3.3 se queda en un nivel y la tipicidad (3.4) no se aplica. Por 3.2 es el problema
«`F(T_D) ≥ n^c` para Toeplitz casi palindrómicos».

## Siguiente paso concreto
(a) Atacar `F(T_D) ≥ n^c` para Toeplitz, que basta por 3.2. Primero en los Toeplitz de dígitos aleatorios que pide
3.3, lo que cerraría C₁ en la clase de pocos tramos. Un ensayo barato es la ley de `F` de Toeplitz aleatorios a
`n ≤ 24` con el programa de abajo.
(b) Leer KSW (arXiv:0808.2023, el teorema con la cota inferior) para subir 3.4 a PROBADO.
(c) Leer Burnside y Hall en un texto (Dixon–Mortimer, *Permutation Groups*) y la cota de subgrupos maximales para
los grupos de Lie, para (S).

---

## 6. Control computacional (pegado)
`gcc -O2 -fopenmp`, 4 hilos, en erdos4.
- Tiempos: menos de 1 s hasta `n = 16`; `n = 18` general en 8 s; `n = 20` general en 124 s; `n = 22` palindrómico
  en 1,6 s.
- **No terminaron**: `n = 28` y `n = 30` palindrómicos, cortados por `timeout 900`. No reproduje `q(29)` ni `q(31)`.
- Esto es control del instrumento y de la identidad 3.2; no prueba nada asintótico.

```c
// min_D F(T_D) sobre grafos de Toeplitz de n vertices (D subconjunto de [1,n-1]);
// con 2do argumento: solo simbolos casi palindromicos (= circulante primo p=n+1 menos un vertice).
#include <stdio.h>
#include <stdlib.h>
static int n;
static int F_of(unsigned D){
  unsigned adj[32];
  for(int i=0;i<n;i++){adj[i]=0;for(int j=0;j<n;j++){int d=abs(i-j); if(d&&((D>>(d-1))&1))adj[i]|=1u<<j;}}
  int best=0; unsigned full=(1u<<n);
  for(unsigned S=1;S<full;S++){
    int k=__builtin_popcount(S); if(k<=best) continue;
    unsigned T=S; int v=__builtin_ctz(T); int d0=__builtin_popcount(adj[v]&S); T&=T-1; int ok=1;
    while(T){v=__builtin_ctz(T); if(__builtin_popcount(adj[v]&S)!=d0){ok=0;break;} T&=T-1;}
    if(ok) best=k;
  }
  return best;
}
int main(int argc,char**argv){
  n=atoi(argv[1]); int pal=argc>2;
  int mn=99; unsigned arg=0; long cnt=0;
  #pragma omp parallel for schedule(dynamic,64) reduction(+:cnt)
  for(long Dl=0;Dl<(1L<<(n-1));Dl++){
    unsigned D=(unsigned)Dl;
    if(pal){ int good=1; for(int d=2;d<=n-1;d++){int e=n+1-d; if(((D>>(d-1))&1)!=((D>>(e-1))&1)){good=0;break;}}
             if(!good) continue; }
    cnt++;
    int f=F_of(D);
    #pragma omp critical
    { if(f<mn){mn=f;arg=D;} }
  }
  printf("n=%d pal=%d grafos=%ld minF=%d testigo D(bits delta=1..)=0x%x\n",n,pal,cnt,mn,arg);
}
```

Salidas: `n=10 pal → 6`, `12 pal → 6`, `16 pal → 8 (0x13c8)`, `18 pal → 8 (0x1321)`, `22 pal → 10 (0x9e41)`.
General: `10 → 4 (0x57)`, `12 → 4`, `14 → 5`, `16 → 6 (0x6e)`, `18 → 6 (0x49f)`, `20 → 7 (0x1fa40)`.

**Ensayo (a), Toeplitz aleatorios** (`rtoep.c`, ver abajo). Para cada `n` hay 40 símbolos `D` uniformes, con semilla
`12345+n`, y `F` exacto:

| `n` | 12 | 16 | 20 | 24 | 28 | 30 |
|---|---|---|---|---|---|---|
| `F` mín / media / máx | 6 / 8,3 / 12 | 8 / 10,1 / 14 | 9 / 12,1 / 19 | 10 / 13,1 / 19 | 12 / 15,0 / 21 | 12 / 15,1 / 19 |

La media queda cerca de `n/2` en todo el rango. Es control finito: no separa `√n` de `n^{2/3}` de `n/2`. Indica que
los Toeplitz de dígitos aleatorios de 3.3 no son malos a estos tamaños; no prueba nada.
`rtoep.c` es `toep.c` con el bucle cambiado: sortea `D` con `rand()&1` por bit, en serie y con semilla `12345+n`,
y después calcula `F_of(D)` en paralelo e imprime mínimo, media y máximo.

ESTADO: PARCIAL — `√m` probado para transitivos de orden potencia de primo y para Cayley sobre grupos resolubles (y sobre todo grupo, módulo (S)); en orden primo, techo del método de órbitas, reducción a Toeplitz y `p^{2/9−o(1)}` para casi todo circulante (condicionado a KSW); el peor caso primo sigue abierto.
