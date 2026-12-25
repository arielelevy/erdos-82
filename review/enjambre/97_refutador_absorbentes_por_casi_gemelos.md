# Encargo 97 · Refutador de la ruta: absorbentes hechos de casi gemelos

24/12/2026 · frente 97 del enjambre (objetivo `17442acd`). Autor: una sesión de Claude Opus 5.6, sola, sin
subagentes. **Sin gate.** Papel más un control de segundos (§7). `83_ruta_absorbentes_por_casi_gemelos.md` no estaba en
mi carpeta: no lo leí. No usé la prueba en Lean ni lo busqué en `~/howe82`.

## 0. Resumen

| # | Enunciado | Etiqueta |
|---|---|---|
| T1 | Hay grafos `D` de orden `n` con `F(D) ≤ C√(n log n)` y **todo** par de vecindarios a distancia `≥ n/4` | **PROBADO** (§2) |
| R1 | La mitad «existencia» del núcleo es falsa para cada `c > 1/2` y cada `c' > 0`, aun con «pocos» = cualquier `r < n/4` | **REFUTADO** (§3) |
| R2 | La mitad «absorción» (hay `n^{c'}` pares ⇒ intercambiando dentro de los pares se corrige cualquier vector chico) es falsa, aun con `n/2` pares y `F ≤ C√(n log n)` | **REFUTADO** (§4) |
| R3 | Para `c < 1/2` fijo, el núcleo implica una cota de potencia, y se cumple en vacío si `f(n) ≥ n^c` para `n` grande. Con «existe `c`», **equivale** a la meta | **PROBADO** (§5) |
| R4 | «`n^{c'}` pares ⇒ `F ≥ n^{c''}`», con `c'' > c'/2`, equivale a `f(m) ≥ ½·m^{c''}`, salvo finitos `m`: los pares no aportan nada | **PROBADO** (§6) |
| — | El núcleo con `c < 1/2` fijo | **ABIERTO**: refutarlo exige un grafo con `F < n^c`, o sea bajar el techo `√n` |

El núcleo, leído como lo escribe el encargo (`c` sin restringir), queda refutado. Lo que sobrevive con `c < 1/2` no es
un paso intermedio: es la meta misma (R3).

## 1. El núcleo con cuantificadores

`r(n)` es el umbral de «pocos vértices». Sólo uso `r(n) < n/4`.

- **E(c, c')**: para todo `n` grande y todo `G` de orden `n` con `F(G) < n^c`, hay `n^{c'}` pares disjuntos `{x,y}` con
  `|N(x) △ N(y)| ≤ r(n)`.
- **A(c, c', c'')**: si además `G` tiene esos pares, un subconjunto `R` de ellos cumple: para todo `U` casi regular de
  orden `n^{c''}`, y todo vector de déficit chico, eligiendo en los pares de `R` se obtiene un inducido regular de
  orden `≥ n^{c''}`.
- **Núcleo(c) = E ∧ A**, para algunos `c', c'' > 0`. Su conclusión es `F(G) ≥ n^{c''}`.

## 2. T1: `F` chico sin casi gemelos, y con todos gemelos

Sea `N` grande, `a_v = −1/8 + v/(4N)` para `v = 0,…,N−1`, y `D = D_N` el grafo aleatorio con aristas independientes de
probabilidad `p_uv = 1/2 + a_u + a_v ∈ [1/4, 3/4]`. Sea `D² = D[K̄₂]`: cada vértice se reemplaza por dos gemelos no
adyacentes. `D` es inducido de `D²`.

**T1 · PROBADO.** Existe `C` absoluta tal que, con probabilidad `1 − o(1)`:
(a) `F(D) ≤ F(D²) ≤ C√(N log N)`; (b) `|N_D(x) △ N_D(y)| ≥ N/4` para todo `x ≠ y`.

*Prueba de (b).* Cada `u ≠ x, y` está en la diferencia con probabilidad `p(1−q) + q(1−p)`, con `p, q ∈ [1/4, 3/4]`. Es
bilineal, así que su mínimo está en un vértice del cuadrado y vale `3/8`. Los `N−2` sucesos son independientes: Chernoff
y unión sobre `N²` pares.

*Prueba de (a).* Un inducido regular de `D²` es un vector `w: [N] → {0,1,2}` con soporte `K`, `|K| = k`, tal que
`Σ_u w_u D_vu = d` para todo `v ∈ K`. Su orden es `μ = Σ w_u ∈ [k, 2k]`. Alcanza con excluir `k ≥ k₀ = A√(N log N)`,
con `A` absoluta grande.

1. **Concentración.** Para `K`, `w` y `W ⊆ K` con `|W| = s`, sea `X = Σ_{v∈W} Σ_u w_u D_vu`. Es suma de a lo sumo `sk`
   variables independientes con coeficientes en `[0,4]`. Hoeffding da `P(|X − EX| ≥ t) ≤ 2exp(−t²/(8sk))`. Hay
   `≤ (4N)^k ≤ N^{2k}` ternas `(K, w, W)`. Con `t = 5k√(s log N)` el exponente es `(25/8)k log N > 3k log N`, y la unión
   sobre `k ≥ k₀` y `s ≤ k` tiende a 0.
2. **Casi todo `K` vive en una ventana angosta.** `EX = s(μ/2 + Σ_u w_u a_u) + μ·Σ_{v∈W} a_v − Σ_{v∈W} w_v(1/2 + 2a_v)`,
   y cada término del último sumando está en `[0, 3/2]`. Si `w` es regular, `X = sd` para todo `W` de tamaño `s`.
   Tomar `s = ⌈k/log N⌉`, `W` los `s` elementos de `K` con `a` más alto y `W'` los `s` con `a` más bajo. Restando,
   `μ(Σ_W a − Σ_{W'} a) ≤ 2t + 3s/2`, y como `μ ≥ k` la diferencia de promedios es
   `≤ 10√(log N/s) + 3/(2k) ≤ 12 log N/√k`. Los `k − 2s` elementos restantes tienen `a_v` entre los dos promedios,
   o sea en un intervalo de `a` de ese largo, que contiene `≤ M = 50 N log N/√k` vértices.
3. **Conteo de candidatos.** Elegir la ventana (`≤ N` formas), los `2s` extremos (`N^{2s} ≤ N²e^{2k}`), los del medio
   (`≤ max(2, 2eM/k)^k`) y los pesos (`2^k`).
4. **Probabilidad de un candidato.** Fijar `w` y `d` y ordenar `K = {v₁,…,v_k}`. Dadas las aristas que tocan
   `v₁,…,v_{i−1}`, la condición en `v_i` fija el valor de `Σ_{j>i} w_{v_j} D_{v_i v_j}`. Al menos la mitad de esos pesos
   son iguales entre sí; condicionando al resto queda una suma de `≥ (k−i)/2` Bernoulli independientes con parámetro en
   `[1/4, 3/4]`, cuyo átomo máximo es `≤ C₀/√(k−i)`. El producto da `≤ C₀^{k−1}/√((k−1)!) ≤ (C₁/√k)^k`.
5. **Unión.** Con `≤ 2k` valores de `d`, el total para cada `k` es `≤ 2kN³·(C₂·max(1, M/k)/√k)^k`. Acá
   `M/k^{3/2} = 50 N log N/k² ≤ 50/A²` y `1/√k → 0`. Con `A` grande cada término es `≤ 2N⁴2^{−k}`, y la suma sobre
   `k ≥ k₀` tiende a 0. ∎

*Procedencia.* El techo `√n` salvo logaritmos no es nuevo: `AGENTS.md` lo cita de AKS (Thm 1.4) y de Dyson–McKay. No
leí esas fuentes; por eso la prueba va completa. Lo que uso y no sale de la cita es (b) y la versión `D²`.

**T1 con vecindarios casi iguales pero no iguales · PROBADO.** Sea `D^z` el grafo `D²` más un vértice `z` adyacente a
exactamente una copia de cada par. También `F(D^z) ≤ C√(N log N)`. Si el regular `U` no contiene a `z`, es T1. Si lo
contiene, dos gemelos no pueden estar ambos en `U` (sus grados difieren en 1), así que los pesos son 1, y la condición
pasa a ser `deg_D(v) = d − e_v` con `e_v ∈ {0,1}` según la copia. En el paso 2 se suma a lo sumo `s` al error, y el
conteo gana un factor `2^k`. El resto es igual.

## 3. R1: la existencia es falsa para `c > 1/2`

Fijar `c > 1/2` y `c' > 0`. Para `n` grande, `F(D) ≤ C√(n log n) < n^c`, y por (b) `D` no tiene **ningún** par con
`|N(x) △ N(y)| < n/4`. Luego E(c, c') es falsa. No depende de qué se entienda por «pocos» mientras sea `< n/4`.

- `G(n,½)` ya sirve para `c > 2/3`: el argumento de los pasos 4 y 5, sin ventana, da `F ≤ Cn^{2/3}`.
- **Qué prohíbe esto para `c < 1/2` · PROBADO.** `hom(D) ≤ C log n` a.a.s., por primer momento, porque `p_uv ∈ [1/4, 3/4]`.
  Entonces ninguna prueba de E puede usar sólo `hom(G) < n^{o(1)}`, densidad acotada, o `F(G) ≤ n^{1/2+o(1)}`: `D`
  cumple las tres cosas y no tiene pares. La prueba tendría que usar `F` por debajo de `√n`.

## 4. R2: con todos los pares del mundo, el absorbente no corrige

- **`D²` · PROBADO.** Tiene `n/2` pares disjuntos con diferencia vacía y `F ≤ C√(n log n)`. Intercambiar `x` por su
  gemelo es un automorfismo de `D²`: ningún intercambio cambia ningún grado, y ningún déficit no nulo se corrige.
- **`D^z` · PROBADO.** Tiene `(n−1)/2` pares cuya diferencia es exactamente `{z}`, no vacía. Un intercambio en `U` sólo cambia
  el grado de `z` y el del vértice intercambiado. Ningún déficit en otro vértice se corrige.
- **Con cualquier otra operación** (agregar los dos, uno o ninguno), tampoco se llega a `n^{c''}` con `c'' > 1/2`: por
  T1 no hay regular de ese orden.
- **El requisito que falta en el núcleo · PROBADO.** Cambiar `x ∈ U` por `y ∉ U` modifica, entre los vértices que quedan,
  sólo los grados en `(N(x) △ N(y)) ∩ U`. Para corregir un vector con soporte `Z ⊆ U` hace falta que las diferencias
  de los pares usados cubran `Z`. «Difieren en pocos vértices» no dice **en cuáles**, y cuanto más gemelos son,
  menos corrigen. La hipótesis útil sería diferencias repartidas sobre `U`, y no sale de contar pares.

No afirmo R2 para `c < 1/2`: `D²` y `D^z` no cumplen esa hipótesis.

## 5. R3: con `c < 1/2`, el núcleo es la meta

**PROBADO.** Fijar `c, c', c'' > 0`.

- Si vale Núcleo(c), todo `G` de orden `n` grande cumple `F(G) ≥ n^c` o `F(G) ≥ n^{c''}`. Entonces
  `f(n) ≥ n^{min(c, c'')}`.
- Si `f(n) ≥ n^c` para `n` grande, no hay ningún `G` con `F(G) < n^c` y Núcleo(c) vale en vacío.
- Entonces «existe `c > 0` con Núcleo(c)» equivale a «existe `γ > 0` con `f(n) ≥ n^γ` para `n` grande».
- Si `c'' ≥ c`, la hipótesis `F < n^c` y la conclusión `F ≥ n^{c''}` se contradicen: el núcleo sólo puede ser cierto en
  vacío. El único régimen con contenido es `c'' < c`.

Refutar Núcleo(c) con `c < 1/2` pide infinitos grafos con `F < n^c`. El repo no tiene ninguno: `AGENTS.md` (frente 13,
gate 18) dice que no hay construcción con `F = o(√n)`. En `c = 1/2` exacto tampoco decido: T1 pierde `√log n`.

## 6. R4 y la forma más débil

**R4 · PROBADO.** Sea **B(c', c'')**: todo `G` de orden `n` grande con `≥ n^{c'}` pares disjuntos de casi gemelos (de
cualquier `r ≥ 0`) cumple `F(G) ≥ n^{c''}`. Si `0 < c' < 1` y `c'' > c'/2`, B implica `f(m) ≥ ½·m^{c''}` para `m` grande.

*Prueba.* Dado `H` cualquiera de orden `m`, sea `t = ⌈(2m)^{c'}⌉` y `T = D_t[K̄₂]`, con `D_t` dado por T1. Sea
`G = H ⊔ T`, de orden `n = m + 2t ≤ 2m` para `m` grande. Tiene `t ≥ n^{c'}` pares de gemelos exactos. Un regular de
`G` corta a `H` y a `T` en regulares, así que `F(G) ≤ F(H) + F(T) ≤ F(H) + C√(t log t)`. Por B,
`F(H) ≥ m^{c''} − C'm^{c'/2}√(log m) ≥ ½m^{c''}`. ∎

La recíproca es inmediata: `f(n) ≥ n^{c''}` da B(c', c''). O sea que la hipótesis de los pares se fabrica gratis
pegando `T`. Es el filtro del injerto.

**La forma más débil que daría `n^c`.** Es una dicotomía con `r`, `c'` y `δ` a elección:

- **(rica)** B(c', δ) con `δ ≤ c'/2`; en el extremo, «si hay `n/2` pares, `F ≥ n^δ`».
- **(pobre)** si hay menos de `n^{c'}` pares, `F ≥ n^δ`.

Las dos juntas dan `f(n) ≥ n^δ`, y cada una es consecuencia de esa cota.

- **T1 no refuta ninguna con `δ ≤ 1/2`.** Con `δ > 1/2`, `D²` refuta la rica y `D` la pobre.
- **La rica con `δ ≤ c'/2` es ABIERTA.** El injerto de R4 no la alcanza. En `H[K̄₂]` pide un inducido regular **pesado**
  de `H`, con pesos en `{0,1,2}`; no sé compararlo con `F(H)`.
- **La pobre es ABIERTA** y ahí los casi gemelos no intervienen: es la meta restringida a los grafos sin ellos, donde
  esta ruta no propone nada.

La dicotomía sobrevive, pero su mitad difícil queda fuera de la ruta.

## 7. Entierros y antecedentes en el repo

- **No encontré un entierro previo de esta ruta.** Busqué «absorb», «gemel», «injerto» y «swap» en `MAPA.md` y en
  `historia/PARA_EL_QUE_SIGA_archivo_2026-10-08.md`. Los `k`-swaps de su §4 son otra herramienta.
- **Filtro del injerto:** `documentos/equipo_2026-10-07/SINTESIS_2026-10-07.md` §1 y
  `C1_agregado_interfaces.md` §2. Para el régimen de potencia, `06_potencia_estructura_bajo_F_chico.md` §1.8:
  `F(G ⊔ B) ≤ F(G) + F(B)`. R4 es ese filtro con un injerto de gemelos.
- **Ramsey solo no alcanza:** `PARA_EL_QUE_SIGA` §0. Es compatible con la observación de §3 sobre `hom`.
- **Lo positivo que hay:** `review/2026-12-23/ramas_RV/RAMA_V.md` da, con muchos centros con bolas de casi gemelos, una
  cota de orden `ln b · min{…}`, no una potencia. Y `10_antecedentes.md` §4 no encontró ningún resultado del tipo
  «muchos casi gemelos ⇒ inducido regular mayor que logarítmico».

No probé Paley, circulantes primos, grafos de incidencia ni el host «código-ventana»: con T1 el caso `c > 1/2` ya está
decidido, y con `c < 1/2` ninguno sirve sin un `F < n^c` que nadie tiene.

**Control numérico** (biblioteca estándar, 0,5 s; no es prueba). `min |N(x) △ N(y)|/N` en una muestra de `D_N`:
0,320, 0,363, 0,385 y 0,396 para `N` = 128, 256, 512 y 1024. Intercambios de gemelos que cambian algún grado en `D²`:
0 de 200. Fallas de `F(H ⊔ T) ≤ F(H) + F(T)` por fuerza bruta, 8 + 8 vértices: 0 de 20. **No medí** `F(D)`, `F(D²)` ni
`F(D^z)`: su cota descansa sólo en la prueba de §2.

```python
import random
random.seed(97)
def D(N):
    a=[-1/8+v/(4*N) for v in range(N)]; R=[0]*N
    for u in range(N):
        for v in range(u):
            if random.random()<.5+a[u]+a[v]: R[u]|=1<<v; R[v]|=1<<u
    return R
for N in (128,256,512,1024):
    R=D(N)
    print(N,round(min((R[x]^R[y]).bit_count() for x in range(N) for y in range(x))/N,3))
N=200; R=D(N); adj=lambda x,y:(R[x//2]>>(y//2))&1
b1=0
for _ in range(200):
    X=random.sample(range(N),40); U=[2*x for x in X]; V=[u+(random.random()<.5) for u in U]
    g=lambda S:[sum(adj(x,y) for y in S) for x in S]
    b1+= g(U)!=g(V)
print("intercambios que cambian algun grado:",b1)
def F(A):
    n=len(A);best=0
    for S in range(1,1<<n):
        k=S.bit_count()
        if k>best and len({(A[i]&S).bit_count() for i in range(n) if S>>i&1})==1: best=k
    return best
bad=0
for _ in range(20):
    H=D(8); Q=D(4); T=[sum(((Q[i//2]>>(j//2))&1)<<j for j in range(8)) for i in range(8)]
    bad+= F(H+[t<<8 for t in T])>F(H)+F(T)
print("fallas del injerto:",bad)
```

## Qué queda probado

T1 (con sus versiones `D²` y `D^z`), R3 y R4. Con T1 quedan refutadas, para todo `c > 1/2`, la existencia de los pares
(R1) y la corrección por intercambios (R2). Todo sin gate. `C` y `A` son absolutas y no las calculé.

## Qué no

- El núcleo con `c ≤ 1/2` fijo: ABIERTO. No está refutado; está mostrado que equivale a la meta si `c` es libre.
- La mitad «rica» con `δ ≤ c'/2`, y la mitad «pobre»: ABIERTAS.

## Primer paso que falla

El primero: «bajo `F(G) < n^c` hay casi gemelos». Falla en `D` para todo `c > 1/2`. El segundo, «con los pares se
corrige cualquier vector», falla en `D²` y `D^z` porque nada obliga a que las diferencias caigan donde está el déficit.

## Siguiente paso concreto

1. Gate de T1, sobre todo los pasos 2 y 3 de (a) (la ventana y el conteo de los `2s` extremos).
2. Cotejar con el frente 83: si su prueba no usa `F` por debajo de `√n`, `D` la contradice; si supone los pares, cae en R4
   cuando `c'' > c'/2`.
3. Si se quiere salvar algo: decidir si `F(H[K̄₂]) ≤ F(H)^{O(1)}`. Si vale, la mitad rica con `n/2` pares también
   equivale a la meta.

ESTADO: REFUTADO para todo `c > 1/2` (grafo aleatorio con sesgos lineales: `F ≤ C√(n log n)` y ningún par a distancia menor que `n/4`); con `c < 1/2` fijo sigue ABIERTO, y con `c` libre el núcleo equivale a `f(n) ≥ n^γ`, así que no es un paso intermedio.
