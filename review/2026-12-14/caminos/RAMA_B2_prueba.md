# Ola 1 · rama B₂ · intento de prueba (coordinadora) · ronda 1

14/12/2026. Coordinadora de Teorema, sesión 2ea66f36 (Claude Opus 5.5). Sólo papel, sin gate. En paralelo, la
Astra refutadora (01a276d8) intenta tirar B₂ sin leer esta nota.

**Corte sellado antes de trabajar.**
- **Prueba:** que `h = o(n²)` implique un `I` admisible de tamaño `ω(log n)` para `Δ` simétrica.
- **Refutación:** una familia simétrica con `h = o(n²)` y todo `I` admisible `O(log n)`.
- **Parcial:** una reducción a un lema más limpio, con el lema abierto.

**Resultado de la ronda.** **Reducción** de B₂ (forma débil) a un lema de grafos puro, CL, sobre subgrafos
inducidos que son unión de cliques. No uso ni márgenes nulos ni conexión. CL queda **Abierto**, con evidencia a favor
en todas las familias que probé y el obstáculo nombrado.

## 1. Reformulación exacta (Probado, cuenta de dos líneas)

`B₀ = J − I − A_G` y `B` binaria. Por eso cada entrada no nula de `Δ = B − B₀` tiene **el signo que le impone `G`**:
- fuera de la diagonal, `Δ_ij ≠ 0 ⇒ Δ_ij = 2A_ij − 1`;
- en la diagonal, `Δ_ii ∈ {0, 1}`.

Sea `H` el grafo del soporte fuera de la diagonal, sin el índice de `v`. Sus aristas se colorean de rojo si son
aristas de `G` (`Δ = +1`) y de azul si no lo son (`Δ = −1`). Para `I` y `i ∈ I`, la suma de la fila es
`Σ_{j∈I} Δ_ij = d^{rojo}_{H[I]}(i) − d^{azul}_{H[I]}(i) + Δ_ii`.

## 2. Una familia de `I` admisibles: racimos (Probado)

Sea `I = P₁ ⊔ … ⊔ P_r` tal que:
- cada `P_j` es una clique de `H`;
- no hay aristas de `H` entre racimos distintos;
- cada `G[P_j]` es `d`-regular, todos los racimos tienen el mismo tamaño `t` y el mismo `d`;
- `Δ_ii` es el mismo en todo `I`.

Dentro de `P_j` el rojo es `G` y el azul es su complemento. Entonces la suma de cada fila es
`d − (t−1−d) + Δ_ii = 2d − t + 1 + Δ_ii`, constante. **`I` es admisible**, de tamaño `rt`, y por el mecanismo de
parejas (CRUCE, hipótesis M) da un regular inducido en `R − v`.

Para armarlo desde un subgrafo inducido de `H` que sea unión de cliques `Q₁, …, Q_r` (un «grafo de racimos»):
- en cada `Q_j` de tamaño `s_j ≥ 2`, tomo un homogéneo de `G` de tamaño `⌊½log₂ s_j⌋`, por `R(t,t) ≤ 4^t`;
- los `Q_j` de tamaño 1 dan racimos de tamaño 1;
- después uniformizo el tamaño, el tipo (clique o independiente de `G`) y `Δ_ii`, con a lo sumo 4 clases de tipo y
  `Δ_ii`, y una clase de escala diádica.

**Peso de un grafo de racimos:** `W := Σ_j w(s_j)`, con `w(1) = 1` y `w(s) = ⌊½log₂ s⌋` si `s ≥ 2`. Lo anterior da
un `I` admisible con `|I| ≥ W/(4·#escalas)`.

## 3. La densidad ya es casi constante (Probado, es Turán del 12/12)

Sea `N ≥ (n−1)/2` y `ε := h/N²`. Turán sobre `H` da racimos de tamaño 1 con `W ≥ 1/(2ε)`. Si `F(R−v) ≤ K ln n`,
entonces `ε ≥ 1/(2K' ln n)`. **Sólo hace falta tratar `ε ∈ [1/(2K' ln n), o(1)]`.** Es el régimen donde
Erdős–Szemerédi pierde sólo un `log(1/ε) = O(log log n)`.

## 4. El lema que falta

**Lema CL (débil).** Para todo grafo `H` de `N` vértices con `≤ εN²` aristas y `ε ∈ [1/log N, ε₀]`, hay un subgrafo
inducido de racimos con peso `W ≥ g(ε)·log N`, donde `g(ε) → ∞` cuando `ε → 0`. Basta `g(ε) = c/(ε log(1/ε))`.

**CL ⇒ B₂ débil ⇒ `h = Ω_K(n²)` (Reducción, sin gate).**
1. Con `h = o(n²)`, `ε → 0`.
2. CL da `W ≥ g(ε)·log N`.
3. Uniformizar las escalas cuesta a lo sumo un factor `O(log log N)`. Esa pérdida se evita si CL entrega racimos de
   tamaño comparable, que es lo que dan los ejemplos.
4. Resulta un `I` admisible de tamaño `ω(log n)`, lo que contradice `F(R−v) ≤ K ln n`.

⚠ La pérdida `log log N` del paso 3 sólo se absorbe si `g(ε)/log log N → ∞`, o sea con `ε = o(1/(log log N)²)` en
la forma `c/(ε log(1/ε))`. Para el rango intermedio hay que pedirle a CL racimos de tamaño homogéneo. Lo escribo como
**CL-homogéneo**: todos los racimos del mismo tamaño, salvo un factor 2.

**No se usan** ni los márgenes nulos ni la conexión del soporte. Si CL vale, da B₂ en el caso simétrico general. Por
eso CL es un lema sobre grafos `H` arbitrarios, de densidad `o(1)` pero no menor que `1/log N`.

## 5. Evidencia a favor de CL (cuentas en papel, no prueba)

Familias de densidad `ε`, con el peso `W` que logra un grafo de racimos explícito:

| `H` | racimos | `W` |
|---|---|---|
| `G(N, ε)` | singletons de un independiente | `≈ (2/ε)·ln(εN)` |
| `1/ε` cliques disjuntas de tamaño `εN` | las cliques | `(1/ε)·½log(εN)` |
| `1/ε` copias disjuntas de `G(εN, ½)` | independientes de cada copia | `(1/ε)·2log(εN)` |
| blow-up en cliques de `G(m, ε)` | independiente del cociente, cliques enteras | `(2/ε)ln(εm)·½log(N/m)` |

En las cuatro, `W ≍ (1/ε)·log(εN)`, que es más que lo que pide CL. Erdős–Szemerédi da `max(α, ω) ≥
c log N/(ε log(1/ε))`. El lado `α` ya es un grafo de racimos de tamaño 1. **El problema es el lado `ω`**: una clique
de tamaño `T` sola pesa sólo `½log T`.

## 6. Obstáculo nombrado (Abierto)

El paso que falta es **un Erdős–Szemerédi que en el caso clique devuelva muchas cliques mutuamente no adyacentes**, y
no una sola.

- El codicioso no alcanza. Si se elige una clique y se borra su vecindad, el costo es `|Q|·2εN` y la ganancia
  `½log|Q|`. Es peor que tomar singletons, y vuelve a Turán, `1/ε`.
- Hace falta recurrir *dentro* de las vecindades y no-vecindades conservando la densidad, como en la prueba de ES.
  Hay que llevar dos parámetros: el número de racimos y el tamaño de cada uno.

Literatura a revisar antes de seguir, porque «ya está» es una afirmación hasta leerlo:
- Erdős–Szemerédi 1972, prueba original;
- Fox–Sudakov, «Density theorems for bipartite graphs and related Ramsey-type results» (2009);
- resultados sobre subgrafos inducidos sin `P₃` (que son los grafos de racimos) en grafos ralos.

**Refutación de CL, si existe:** un `H` de densidad `o(1)` en el que todo grafo de racimos inducido pese `O(log N)`.
Para eso hace falta que las cliques grandes estén **entrelazadas**: cada clique grande toca a casi todas las demás,
y no hay independientes grandes. Le paso este blanco a la refutadora en la ronda 2.

## 7. Decisión de la ronda

**Seguir.** CL es un enunciado de grafos puro, más limpio que B₂, y no depende de la estructura de dos copias. Ronda
2: escribir la recursión de ES con dos parámetros y revisar la literatura de subgrafos inducidos sin `P₃`.

## Estado tras la ronda 2 de la refutadora (14/12, noche)

- **CL queda refutado** (Astra 01a276d8, `RAMA_B2_refutacion.md` §§2.1–2.3, sin gate). El testigo:
  `k = ⌈ln ln m⌉` cliques de tamaño `m`, con cruces Bernoulli(`1/k`) independientes, duplicadas con signos opuestos.
  Revisé §2.3 y la cuenta se sostiene: cada parte toca a lo sumo un racimo, y a lo sumo un racimo tiene `≥ t`
  originales en alguna parte, así que `W = O(ln N)`. En esa familia, sin embargo, `M = n−2`.
  **Mi error:** al buscar el regular de `G` con Ramsey *dentro* de cada clique, se pierde un logaritmo, y eso es
  justamente lo que CL no puede recuperar. La ruta por CL queda muerta.
- **B₂ débil, por otra vía (Astra, sin gate):**
  - bloques homogeneos en los tres colores `0, +, −`, tomados de una clase de vértices con el mismo patrón de
    conflictos con los bloques anteriores;
  - `r = ⌊1/(64ε)⌋` y `t = ⌊ln N/(8 ln(e/ε))⌋`;
  - resultado: `M ≳ ln N/(ε ln(e/ε))`.

  Hice la crítica de la versión uniforme en papel y la verificación está abajo. Si se sostiene, da `h = Ω_K(n²)` en la
  versión suficiente **simétrica**, sin usar márgenes ni conexión.

### Crítica de la coordinadora sobre la ronda 3 de Astra (§§3.1–3.3)

Repasé cada paso y no encontré fallas:
- **Patrón común:** todos los vértices del bloque nuevo comparten `P = N_H(x) ∩ S`. Así, la unión de los vecinos del
  bloque dentro de `S` es `P`, y `|P| ≤ t/8`.
- **Borrados:** entre dos bloques que sobreviven no queda ninguna arista de `H`, porque todo vecino anterior del más
  nuevo está en su `P` y se borra.
- **Cuentas:**
  - la suma de `|P(x)|` es `≤ |S|·2ρN`, porque `S ⊆ U`;
  - hay `≥ N/8` candidatos;
  - hay a lo sumo `(8er)^{t/8} ≤ N^{1/64}` patrones;
  - la clase de un mismo patrón tiene `≥ 27^t` candidatos;
  - Ramsey con tres colores por pivotes funciona, porque la clase mayor sobre `3^a` vértices tiene `≥ 3^{a−1}`;
  - se borran `≤ rt/8` vértices, sobreviven `≥ 3r/4` bloques, y `≥ r/4` de ellos son del mismo color.
- **Paso al modelo de dos copias:** el grado de `(i,1)` es `k−1+Σ_jΔ_ij`, para cualquier `G`, porque `B₀` compensa a
  `G[I]`. El de `(i,2)` usa `Δᵀ = Δ`. Coincide con §3.3.

**Etiqueta:** Probado en papel por la autora (Astra). Pasó la crítica de la coordinadora en una pasada, que no es un
gate. La revisión independiente queda para la ola 3.
