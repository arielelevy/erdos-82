# Encargo 4 · Antecedentes publicados de N, R y V

23/12/2026. Una sesión, sin subagentes, sobre `2bd65b8`. **Sin gate.** No revisa la corrección de las pruebas.

## 1. Resultado

| Resultado nuestro | ¿Antecedente? | El más cercano |
|---|---|---|
| **R**, paso 2 (todos los residuos, con `\|T\| = t` exacto) | **Sí: se deduce de uno publicado** (§3.1) | Alon–Linial–Meshulam 1991, Prop. 4.1 |
| **R**, insumo de diversidad | Sí, ya citado | Bukh–Sudakov 2007, Lema 2.2 |
| **R**, paso 1 (casi toda `k`-tupla es genérica) | Lo roza | Kwan–Sudakov, Lemas 3.2 y 3.3 |
| **R**, enunciado completo para grafos Ramsey | No encontrado | los tres anteriores, combinados |
| **N1**, correlación con solapamiento lineal | No encontrado | Krivelevich–Sudakov–Wormald, caso `G(n,1/2)` |
| **N2**, `F(G) ≥ c√n` en el modelo de tipos | No encontrado en arXiv ni en revistas | el mismo; ver la salvedad de §2 |
| **K1**, LLT con probabilidades arbitrarias | No encontrado en general; **sí en el caso β** (§2.2) | Isaev–McKay 2025, Teor. 1.2 |
| **V**, cota por casi gemelos | No encontrado | Jenssen–Keevash–Long–Yepremyan, Lema 8 |

**Qué conviene cambiar.** En R, citar a Alon–Linial–Meshulam y no presentar el paso 2 como nuevo. En K, citar
Isaev–McKay 2025. «No encontrado» describe esta búsqueda: no prueba novedad.

## 2. N: regulares inducidos en grafos aleatorios inhomogéneos

**Salvedad.** Un borrador ajeno, ya citado en la nota N y en la v3, reclama el orden `√n`. No lo consulté: acá sólo
cuento arXiv y revistas. Esa atribución sigue como está en N §8.

### 2.1 El teorema

- **Krivelevich, Sudakov, Wormald**, *Regular induced subgraphs of a random graph*, RSA 38 (2011) 235–250,
  arXiv:0808.2023. **Lo roza.**
  - Leído, Teor. 1.1: en `G(n,1/2)`, w.h.p. todo inducido regular tiene a lo sumo `2n^{2/3}` vértices; y para
    `k = o(n^{2/3})` hay `k` vértices que inducen un `(k−1)/2`-regular.
  - Leído, Teor. 5.1: probabilidad de un subgrafo inducido dado, de `i = o(√k)` vértices, en un regular aleatorio.
  - Mismo método (segundo momento por solapamiento). No trata probabilidades de arista variables.
- **Alon, Krivelevich, Sudakov**, *Large nearly regular induced subgraphs*, SIAM J. Discrete Math. 22 (2008) 1325–1337,
  arXiv:0710.2106. **Otra dirección.** Leído, Teor. 1.4: `f(n,1) ≤ O(n^{1/2} log^{3/4} n)`. Es cota superior.
- **Dyson, McKay**, *Ramsey numbers for regular induced subgraphs*, arXiv:2604.08215v3. **Otra dirección.**
  Leído, Teor. 1.1: `N_{≥k} ≥ ((2e)^{−1} − o(1))k²`. En los enunciados y la introducción no hay cota inferior de `F`
  para cada modelo de la familia.
- **Caro, Yuster**, *Induced subgraphs with many repeated degrees*, arXiv:1811.07221. **Otro tema.** Leído, Teor. 1:
  `g(k) ≥ ck^{3/2}/(log k)^{1/2}`, para la versión relajada de grados repetidos.

La búsqueda por «stochastic block model», «graphon» y «W-random graph» no dio ningún trabajo sobre el mayor inducido
regular.

### 2.2 Los insumos: enumeración por grados con inclinación exponencial

- **Isaev, McKay**, *Asymptotic enumeration of graph factors by cumulant expansion*, arXiv:2508.18731 (2025).
  **Implica un caso particular de K1. No lo vi citado en la v2, K ni la bibliografía de la v3.**
  - Leído, Supuestos 1.1 y Teor. 1.2: cuenta los subgrafos de `G` con grados `d`, a precisión `O(n^{−p})`, si `G` tiene
    buena expansión, está lejos de ser bipartito y hay un `β` que resuelve casi `Σ_k λ_jk(β) = d_j`, con
    `λ_jk = e^{β_j+β_k}/(1+e^{β_j+β_k})`.
  - Con `G = K_y − E_I` y `κ ≤ y/32` las hipótesis sobre `G` parecen cumplirse (lectura mía, no cuenta completa).
    Cubriría K1 si `p_uv` tiene la forma β, por ejemplo si el logit del núcleo es aditivo.
  - **No** cubre K1 completa, que admite `p_e ∈ [δ,1−δ]` cualesquiera.
- **Isaev, McKay**, *Complex martingales and asymptotic enumeration*, RSA 52 (2018) 617–661, arXiv:1604.08305.
  Ya citado. Leído, Teor. 5.2: probabilidad de contener `H⁺` y evitar `H⁻`, con grado máximo `≤ c₁n^{1/6}` y suma de
  cuadrados de grados `≤ c₂n`. Un solapamiento `κ = Θ(y)` queda afuera. **Lo roza.**
- **Barvinok, Hartigan**, RSA 42 (2013) 301–348, arXiv:1003.0356. Ya citado. Leído, Teor. 1.4: número de grafos con
  grados `δ`-tame por la matriz de máxima entropía. Es el conteo sin pesos. **Insumo.**
- **Barvinok**, *On the number of matrices and a random matrix with prescribed row and column sums and 0–1 entries*,
  arXiv:0806.1480. **Lo roza, y es lo más cercano a la inclinación con pesos arbitrarios.** Leído, Teor. 2.1: para
  pesos `w_ij ≥ 0`, la función de partición de matrices 0–1 con márgenes dados queda entre `α(R,C;W)` y `α` por un
  factor explícito. Es el caso bipartito, sin precisión `1+o(1)`. Se parece más a H que a K1.
- **McKay**, *Subgraphs of dense random graphs with specified degrees*, CPC 20 (2011), arXiv:1002.3018. Leído, Teor. 7:
  probabilidad de un inducido de `m = O(n^{1/2+ε})` vértices en el uniforme con grados dados, casi regular.
  **Lo roza:** `κ = Θ(y)` queda afuera.
- **Larkin, McKay, Tian**, arXiv:2510.24276 (2025). Leído el resumen y la introducción: probabilidad de `X ⊆ G` y
  `G ∩ Y = ∅` en el uniforme con grados dados, por intercambio de aristas. **Lo roza.**
- **Chatterjee, Diaconis, Sly**, AAP 21 (2011) 1400–1435, arXiv:1005.1136. Leído el resumen: modelo exponencial con los
  grados como estadístico suficiente y límite de grafos. **Contexto.**

## 3. R: residuos módulo `p` en grafos Ramsey

### 3.1 El paso 2 se deduce de Alon–Linial–Meshulam

**N. Alon, N. Linial, R. Meshulam**, *Additive bases of vector spaces over prime fields*, JCTA 57 (1991) 203–210.
Leído en la página 209 escaneada:

> **Prop. 4.1.** Dadas `l ≥ p log(pn)` bases `B₁,…,B_l` de `Z_p^n`, hay `A_i ⊂ B_i` con `Σ|A_i| ≤ (p−1)n` cuya unión con
> repeticiones es una base aditiva: todo vector es suma de un subconjunto.

La sección 2 de ese trabajo prueba una versión con sumas exponenciales, la misma técnica de R.

**Deducción (mía, sin gate).** Sea `S` genérica en el sentido de R, y `v_y ∈ F_p^k` la columna de `y ∈ Y′ = Y∖S`.

1. Poner `w_y = (v_y, 1) ∈ F_p^{k+1}`. Por genericidad, todo funcional no nulo de `F_p^{k+1}` es distinto de cero en al
   menos `εl/2 − k` columnas. Entonces, al sacar menos de `εl/2 − k` columnas, las que quedan siguen generando.
2. Se extraen de a una `O(p log(pk))` bases disjuntas. Usan `O(kp log(pk))` columnas, que es polilogarítmico en `l`.
3. La Prop. 4.1, en dimensión `k+1`, da para cada `z` un conjunto `T₀` con `Σ_{T₀} v_y = z`, `|T₀| ≡ t (mod p)` y
   `|T₀| ≤ (p−1)(k+1) ≤ t`. Lo último vale porque `t ≥ 8p²k ln p`.
4. Faltan `t − |T₀|` columnas, un múltiplo de `p`. Se agregan grupos de `p` columnas iguales, que suman 0. Hay a lo sumo
   `2^k ≤ l^{1/8}` columnas distintas y `t` es polilogarítmico, así que sobran grupos.

Queda `|T| = t` exacto y todos los residuos: la conclusión del paso 2. La ruta admite además `t` menor: basta
`t ≥ (p−1)(k+1)`. Lo que R agrega es otra prueba, con una proporción `≥ (1/3)p^{−k}` de elecciones ordenadas que sirven.

### 3.2 Diversidad y tuplas

- **Bukh, Sudakov**, *Induced subgraphs of Ramsey graphs with many distinct degrees*, JCTB 97 (2007) 612–619. **Insumo,
  leído en la fuente.** Lema 2.2: si `hom(G) ≤ C log n`, hay un inducido `c`-diverso de al menos `m = 8^{−K}n`
  vértices, con `K = ⌈c₂C log(C+1)⌉` y `c = 1/K`. `c`-diverso: para cada `x`, a lo sumo `n^{1/5}` vértices `y` tienen
  `|N(x) △ N(y)| < cn`, con `n` el orden del inducido. Coincide con lo que usa R, que lo citaba sin releerlo.
- **Narayanan, Sahasrabudhe, Tomon**, arXiv:1609.01705, Teor. 2.2. Leído: la misma forma con exponente `δ` arbitrario.
- **Kwan, Sudakov**, *Proof of a conjecture on induced subgraphs of Ramsey graphs*, arXiv:1712.05656. **Roza el paso 1.**
  Leídos, Lemas 3.2 y 3.3: para `k` **fijo**, en un grafo `(δ,ε)`-rico no hay `n^{1/5}` `k`-conjuntos disjuntos con
  vecindad múltiple cercana a la de uno dado, y casi todo `k`-conjunto tiene intersección de vecindades grande. R usa
  `k` creciente y combinaciones lineales sobre `F_p`.
- **Prömel, Rödl**, *Non-Ramsey graphs are c log n-universal*, JCTA 88 (1999) 379–384. **Lo roza.** No leí el original:
  el enunciado sale de resúmenes de búsqueda. Da un inducido de cada grafo de `c log n` vértices, no una propiedad de
  casi toda tupla.

### 3.3 Grados con residuo prescrito

- **Ferber, Hardiman, Krivelevich**, arXiv:2107.06977. **Lo roza por la técnica.** Leído, Teor. 1.1: en `G(n,1/2)`, con
  `q` fijo, el mayor inducido con todos los grados `≡ r (mod q)` queda determinado salvo `O(log n)`, w.h.p. Usa Fourier
  en `Z_q^m`. Es para grafos aleatorios y para los grados propios del inducido, no hacia un `T` externo.
- **Balister, Powierski, Scott, Tan**, arXiv:2105.12612. **Otro tema.** Leído en parte: particiones de `G(n,1/2)` con
  condiciones de congruencia.
- **Ramos, Hulak, de Queiroz**, *Pair-trace absorption certificates for regular induced subgraphs*, arXiv:2604.23882.
  **Lo roza y conviene conocerlo.** Leído, Teor. 8.10: con un núcleo `U` y `q` potencia de 2, si las trazas que aparecen
  al menos `q` veces generan `F₂^U/⟨1⟩`, borrar `q`-uplas de igual traza sincroniza los grados de `U` módulo `2q`. Es
  la misma idea (rango de trazas y grupos iguales), pero con hipótesis sobre las trazas y no para grafos Ramsey. El
  trabajo aclara que no resuelve el problema.

No encontré un enunciado que junte grafos Ramsey, casi toda `k`-tupla con `k ~ log l/log p` y todos los residuos módulo `p`.

## 4. V: casi gemelos

No encontré una cota inferior de `F` ni de `hom` de la forma `ln b · min{ln(αm/b), ln(α/θ)}`. Lo cercano:

- **Jenssen, Keevash, Long, Yepremyan**, *Distinct degrees in induced subgraphs*, arXiv:1910.01361. **Roza el primer
  paso.** Leído, Lema 8: si ningún inducido tiene `k` grados distintos, los vértices se parten en `L ≤ 4k` clases con
  `|N(u) △ N(u′)| ≤ 2^{11}k²` dentro de cada una. Usa también una familia maximal separada. La hipótesis y la
  conclusión son otras.
- **Shelah**, *Erdős and Rényi conjecture*, arXiv:math/9707226. **Lo roza.** Leído en parte: bajo pocos inducidos no
  isomorfos, una muestra `A` define clases cuyos miembros difieren en a lo sumo `c₄(log n)²` vecinos. La observación 1.4
  usa inflados de un grafo Ramsey. No da regulares.
- **Erdős, Hajnal**, *On the number of distinct induced subgraphs of a graph*, Discrete Math. 75 (1989) 145–154.
  **Lo roza.** Leídos el Teor. 1 y las definiciones: con pocos inducidos distintos, el grafo es casi canónico, es decir
  cercano a una partición con cruces constantes. El número de clases está acotado.
- **Ramos, Hulak, de Queiroz**, Prop. 9.4, leída: con diversidad de vecindades `≤ t` hay un regular inducido de orden
  `≥ n/t`. Es el caso de gemelos exactos y tipos homogéneos. **No implica V.**
- **Fox, Sudakov**, *Unavoidable patterns*, arXiv:0803.2375. **Otro tema cercano.** Leído, Teor. 1.1: con
  `n ≥ (16/ε)^{2k+1}` y al menos `ε·C(n,2)` aristas de cada color aparece un patrón de dos bloques de tamaño `k`. V arma
  muchos bloques.

Los pasos de V son de tipo conocido: familia separada maximal, voto por mayoría, Ramsey en bloques y en el cociente. Que
la combinación no aparezca no la hace nueva.

## 5. Alcance de la búsqueda

- **Dónde:** buscador web general (22 búsquedas con términos matemáticos, títulos o autores publicados, y una por el número del problema),
  textos completos de arXiv y páginas de autores, y la página pública del problema 82.
- **Qué significa «leído»:** abrí la fuente y leí el enunciado citado. No verifiqué las pruebas.
- **No consulté:** MathSciNet, zbMATH ni las listas de citas de cada trabajo. La API de búsqueda de arXiv devolvió
  «Rate exceeded» en el primer intento y nada en el segundo.
- **No pude leer:**
  - Prömel–Rödl 1999: no encontré el texto completo.
  - Alon–Hajnal 1991, *Ramsey graphs contain many distinct induced subgraphs*: la copia de Tel Aviv devolvió una página
    web. De otra copia leí sólo los encabezados de los enunciados, así que no lo uso.
  - Fajtlowicz–McColgan–Reid–Staton 1995: no lo busqué aparte.
- **No comprobé** si la prueba de `F(n)/log n → ∞` usa un lema como V. No está entre las fuentes de este encargo.
- **Lectura ciega:** no abrí ningún `GATE_*.md` ni `gate_*.py`. Las instrucciones del repo se cargan solas al empezar y las
  cabeceras de las notas dicen «pasa»: eso lo vi. No influye acá, porque no juzgo las pruebas.
- **Servicios externos:** no pegué texto de las notas ni nombré el proyecto o a personas vinculadas.

El estado es «con antecedente» por el paso 2 de R (§3.1) y el caso β de K1 (§2.2). Para N1, N2 y V no encontré ninguno.

ESTADO: CON ANTECEDENTE
