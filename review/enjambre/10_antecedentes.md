# 10 · Antecedentes publicados

24/12/2026. Autor: frente 10 (`claude-opus-5-6`). Búsqueda bibliográfica; no opina sobre la corrección de las pruebas
del repo. No encontrar un antecedente **no prueba novedad**.

## Cómo se leyó (limita todo lo demás)

- No hubo WebFetch directo ni consola con red. Las páginas se abrieron con el lector web del entorno, que técnicamente
  es un agente auxiliar. **Es un desvío de la regla «sin subagentes»**: se usó sólo para abrir páginas y transcribir
  enunciados. Las búsquedas, la comparación con las notas y los juicios son de este frente.
- **[L]** = el lector abrió el texto completo (HTML de arXiv o README) y llegó al enunciado. Lo devolvió en paráfrasis
  con números e hipótesis, no copiado entero. **Antes de citar en un paper hay que cotejar contra el PDF.**
- **[B]** = visto sólo en un extracto del buscador. No sirve como cita.
- **[X]** = no se pudo abrir.

## Resumen

| Nota | Resultado | Antecedente más cercano |
|---|---|---|
| N, Teorema N2 (`c√n` en el modelo por tipos) | **Con antecedente**: el mismo enunciado, con constante explícita | Borrador público de Charroin, Teor. 1.3 |
| N, Proposición N1 (solapamiento lineal) | **Con antecedente**: el de Charroin tiene la misma forma, hasta `κ ≤ y/4` | El mismo borrador, Teor. 1.2(2) |
| K1 (LLT de una copia; insumo de N) | Lo roza de cerca | Isaev–McKay 2508.18731, Teor. 1.2; Barvinok–Hartigan, Teor. 1.4 |
| RAMA_R (residuos mod `p`) | Sin antecedente encontrado para grafos Ramsey; técnica conocida en `G(n,1/2)` | Ferber–Hardiman–Krivelevich, Lema 2.6 |
| RAMA_V (casi gemelos ⇒ `F` grande) | Sin antecedente encontrado; dos pasos tienen paralelo publicado | Jenssen–Keevash–Long–Yepremyan, Lemas 8, 9 y 11 |
| L (tasa candidata) | Sin antecedente encontrado: ninguna tasa ni potencia publicada | Howe y otros, cualitativo, según fuente secundaria |
| `F(R − v)`, `R` transitivo | Sin antecedente encontrado | Evans 2202.03700 (cotas necesarias, no existencia) |

## 1. Cotas inferiores generales y tasa (contra `L_tasa_umbrales.md`)

- **Dyson y McKay**, *Ramsey numbers for regular induced subgraphs*, arXiv:2604.08215v3 (13/08/2026). **[L]**
  Teor. 1.1: `N_{≥k} ≥ ((2e)^{-1} − o(1))k²`, o sea un **techo** `f(n) ≤ (√(2e)+o(1))√n`. La introducción da por
  abiertas `f(n)/log n → ∞` y `f(n) − t(n) → ∞`. *Otro sentido:* no da cota inferior.
- **Howe, Huffman, Kohlmeyer y Kruer**, *Induced regular subgraphs of superlogarithmic order* (12/12/2026). **[X]** No
  encontré el texto original; `conjectures.io` dio error 522. Sólo lo vi citado en dos README de Charroin **[L]**, que
  dicen «strictly qualitative, no explicit quantitative rate» y dan por abierta toda cota explícita, como
  `(log n)^{1+δ}` o `n^c`. Es fuente secundaria. *Relación:* es el teorema cualitativo del que sale L; según esa
  fuente, no enuncia la tasa.
- **`formal-conjectures`, `ErdosProblems/82.lean`** (rama main, leída el 24/12). **[L]** `erdos_82` sigue como
  `research open`, con `sorry`. Lo marcado `solved` es la variante del techo `O(√n (log n)^{3/4})`. No contradice la
  recompilación del repo: sólo dice que ese archivo no la registra.
- **Repositorio `lean4human/L4H-20261210-063545-F615-…`.** **[L]** Plantea la pregunta Q1 de Dyson–McKay; figura
  `open-question`, sin prueba ni tasa.
- **Ramos, Hulak y de Queiroz**, arXiv:2604.23882v1. **[L]** Teor. 4.1, **condicional**: dos hipótesis de absorción de
  testigos modulares darían `M(2^r,2^r) ≤ 2^{A(r+1)²}` y de ahí `F(n)/log n → ∞`. Las hipótesis son su Conjetura 7.1.
  *Roza:* otra ruta, no probada. Si se probaran, esa cota sería más fuerte que la de L.
- **Dyson**, arXiv:2612.14762v1 (09/12/2026). **[L]** Teor. 1.1: `N_{≥6} ≤ 29` y `N_6 ≤ 52`. *Otro tema:* casos finitos.
- **Alon, Krivelevich y Sudakov**, *Large nearly regular induced subgraphs*, arXiv:0710.2106v2; SIAM J. Discrete Math.
  22 (2008). **[L]** Teor. 1.3: `f(n,1+ε) ≥ n^{ε²/(250 ln(1/ε))}` para `ε` chico. Teor. 1.4: `f(n,1) ≤ O(√n (log n)^{3/4})`.
  *Roza:* la potencia es para **casi** regulares; no cubre `ε = 0`.
- **Charroin**, repositorio `improved-aks-nearly-regular` (12/2026). **[L, sólo README]** `f(n,1+ε) ≥ n^{ε²/100}` para
  todo `n ≥ 1` y `ε ∈ (0,1]`. *Roza:* tampoco es regular exacto.
- `erdosproblems.com/82` y su foro: **[X]**, error 403. **Es el hueco principal de este punto**, porque ahí se
  anunciaría primero una mejora.

**Listado de arXiv.** Se consultó la API por resúmenes con «regular induced» e «induced regular», los 60 más nuevos de
cada una (hay 104 y 157 en total; la parte final de cada lista se leyó sólo resumida). Sobre este problema aparecieron
2612.14762, 2608.08169, 2604.23882 y 2604.08215, ninguno con tasa inferior. El trabajo de Howe y otros no apareció.

**Balance.** No encontré ninguna tasa explícita ni potencia de `n` para el caso regular exacto.

## 2. Grafos aleatorios inhomogéneos y el orden `√n` (contra `N_solapamiento_lineal.md`)

- **Charroin**, repositorio público `levy-regular-induced-subgraphs`, borrador v0.1, `paper/main.tex`. **[L, parcial:
  introducción y enunciados; no las pruebas]** Se declara «AI-Assisted Working Preprint», con pruebas en prosa.
  - *Teor. 1.3:* para `W` simétrica y Lipschitz en `[p₀,1−p₀]` con `L > 0`, y todo `δ > 0`, existe
    `q₀(p₀,L,δ) > 0` tal que, para `n` grande, `P(F(G) < c_δ√n) ≤ exp(−q₀ n^{1/4})`, con `c_δ` explícita. Usa
    `⌊1/w⌋ = Θ(n^{1/4})` franjas disjuntas de ancho `w = γy^{−1/2}`.
  - *Teor. 1.2(2):* para `2 ≤ κ ≤ y/4` y `w = O(y^{−1/2})`, el cociente de correlación es a lo sumo
    `(1+o(1)) exp(0,52κ³/y² + C₁(p₀)κ²/y² + C₂κ²w²)`, con `C₂ = 3L²/v₀`.
  - **Implica N2**, si es correcto: mismo modelo, orden y tipo de probabilidad de falla, y con constante explícita.
  - **Implica la forma de N1**, si es correcto (cuenta mía): con `κ ≤ y/4`, `κ³/y² ≤ κ²/(4y)` y `κ²/y² ≤ 1/16`; con
    `w² = ω²/y` y `ω² ≤ v₀/(8L²)`, `C₂κ²w² ≤ (3/8)κ²/y`. Queda `K₀e^{C₀κ²/y}` con constantes que dependen de `p₀`.
    Los cuantificadores coinciden según el texto leído: condiciona en «any realization of types x» y es «uniformly over
    all S, S' ⊆ B». No dice de qué depende `o_y(1)`, ni desde qué `y` vale la parte (2).
  - Lo distinto de N es el camino de prueba, como ya dice su §8. El enunciado no es nuevo frente a ese borrador.
- **Levy**, arXiv:2608.08169 (v2, leída en `paper/publicados/regular_induced_typebased.tex`). Teor. 1.4:
  `F(G) ≥ n^{1/2−ε}` a.a.s., **condicional** a las Hipótesis 4.1 y 4.3. *Es el punto de partida de N.*
- **Krivelevich, Sudakov y Wormald**, *Regular induced subgraphs of a random graph*, arXiv:0808.2023; Random Structures
  Algorithms 38 (2011) 235–250. **[L]** Teor. 1.1, en `G(n,1/2)`: con alta probabilidad todo inducido regular tiene a
  lo sumo `2n^{2/3}` vértices, y para `k = o(n^{2/3})` hay uno `(k−1)/2`-regular de `k` vértices. *Roza:* mismo método
  de segundo momento, en el caso homogéneo, que la Definición 1.2 con `L > 0` excluye.
- **Caro y Yuster**, *Induced subgraphs with many repeated degrees*, arXiv:1811.07221. **[L]** Teor. 1:
  `g(k) ≥ c k^{3/2}/(log k)^{1/2}`, con un grafo aleatorio no uniforme `p_i = 1/4 + i/(2n)`. *Roza:* mismo tipo de
  modelo, usado como techo y para grados repetidos.
- **Southwell y Wormald**, arXiv:2303.08339. **[L]** Grados del subgrafo inducido por un conjunto **fijo** en un grafo
  aleatorio con grados dados. *Otro tema.*

No encontré ningún trabajo con revisión por pares sobre inducidos regulares en modelos de bloques o de grafón.

## 3. Enumeración por grados y límites locales inhomogéneos (insumos H, K1 y 4.3)

- **Barvinok y Hartigan**, arXiv:1003.0356v3. **[L]** Teor. 1.4: para `D` `δ`-tame de suma par,
  `|G(D)| ≈ 2e^{H(z)} (2π)^{−n/2} (det Q)^{−1/2} e^{−μ/2+ν}`, con error relativo `ε` si `n ≥ (1/ε)^{γ(δ)}`. Observan que
  las aristas independientes de máxima entropía, condicionadas a los grados `D`, dan el uniforme. *Roza:* cubre
  probabilidades de tipo β en el grafo completo; no `p_e` arbitrarias ni aristas prohibidas.
- **Isaev y McKay**, *Asymptotic enumeration of graph factors by cumulant expansion*, arXiv:2508.18731v1 (26/08/2025).
  **[L]** Teor. 1.2: número de `d`-factores de un grafo `G` con buena expansión, por cumulantes, con error `O(n^{−p})`
  para cualquier `p`, bajo hipótesis de Cheeger, de no bipartición y `|β_j − β_k| ≤ C`.
  **Es el antecedente más cercano a K1 y no aparece en la bibliografía de la v2.** Con `G = K_y − E_I` y
  probabilidades de tipo β daría un límite local análogo y con mejor error (inferencia mía; no verifiqué sus hipótesis
  en ese grafo). No implica K1 tal como está escrita, que admite `p_e ∈ [δ,1−δ]` **cualesquiera**.
- **Isaev y McKay**, *Complex martingales and asymptotic enumeration*, arXiv:1604.08305v4. **[L, sólo § 2]** No se llegó
  al Teor. 4.4 ni a la § 5. La introducción anuncia aristas forzadas y prohibidas «in moderate number». El PDF está en
  el repo; el cotejo del 4.4 queda para otro frente.
- **Chatterjee, Diaconis y Sly**, *Random graphs with a given degree sequence*, arXiv:1005.1136v5; Ann. Appl. Probab. 21
  (2011). **[L]** Lema 6.2: con aristas independientes `p_ij ∈ [δ,1−δ]` **no idénticas** y `d_i = Σ_j p_ij` gráfica, la
  probabilidad de tener exactamente los grados `d` es al menos del orden `exp(−C_δ n^{3/2+ε})`, para todo `ε > 0` y `n`
  grande. (La página imprime `−log(δ)` con un signo que no cierra; interpreto la constante como positiva.)
  **Es una cota inferior local para `p_ij` arbitrarias, publicada.** *Roza H y K1:* mismo objeto, mucho más débil que
  `(c/√y)^{y−1} = exp(−Θ(y log y))`. Conviene citarlo.
- **Liebenau y Wormald**, arXiv:1702.08373v3; J. Eur. Math. Soc. 26 (2024). **[L]** Teor. 1.4 y Prop. 1.1: los grados
  de `G(n,m)` y `G(n,p)` contra binomiales independientes. *Roza:* caso homogéneo.
- **McKay**, *Subgraphs of dense random graphs with specified degrees*, arXiv:1002.3018v2. **[L]** Teor. 4 y 7:
  probabilidad de contener, evitar o inducir un subgrafo dado, con grados casi constantes. El Teor. 7 pide
  `m = O(n^{1/2+ε})`. *Roza 4.3:* no trata dos conjuntos solapados ambos regulares, ni solapamiento lineal.
- **Mehrdad**, arXiv:2611.02191v1 (01/11/2026). **[L]** Teor. 1.2:
  `G(d) ≥ √D(d)·exp(−C n log n · log(2+M/n))`. *Otro tema:* error exponencial, no límite local.

En las cinco fuentes de enumeración de esta sección pedidas con ese fin (todas menos 2508.18731 y 1005.1136) no apareció la
probabilidad conjunta de que dos conjuntos solapados induzcan ambos un grafo regular, dentro de lo que se llegó a leer.

## 4. Residuos módulo `p` y casi gemelos en grafos Ramsey

**Contra `RAMA_R.md`:**
- **Ferber, Hardiman y Krivelevich**, *On subgraphs with degrees of prescribed residues in the random graph*,
  arXiv:2107.06977; Random Structures Algorithms (2023). **[L]** Teor. 1.1–1.3: en `G(n,1/2)`, para `q ≥ 2` y `r` fijos,
  tamaño del mayor inducido con todos los grados `≡ r (mod q)`, versión con distribución de residuos y partición en
  `q+1` partes. **Lema 2.6:** ley conjunta mod `q` de las sumas de filas y columnas de una matriz Bernoulli(1/2), por
  caracteres. *Roza:* misma técnica de Fourier; grafo aleatorio y no Ramsey determinista.
- **Narayanan, Sahasrabudhe y Tomon**, arXiv:1609.01705v3. **[L]** Teor. 2.2 (atribuido a Bukh–Sudakov): para todo
  `C, δ > 0` hay `c > 0` tal que todo `C`-Ramsey de `n` vértices contiene un inducido `(c,δ)`-diverso de al menos `cn`
  vértices. Es el insumo que cita R, y coincide. El artículo no contiene enunciados módulo `p`.
- **Kwan y Sudakov**, arXiv:1712.05656v4. **[L, primera mitad]** Lema 3.1 (inducido rico lineal) y Lemas 3.2–3.3, sobre
  `k`-conjuntos de vértices: pocos tienen vecindad común chica o casi igual. *Roza el paso 1 de R* (genericidad de
  tuplas): trata intersecciones con `k` fijo, no combinaciones lineales sobre `F_p` con `k` creciente.
- **Kwan y Sudakov**, arXiv:1711.02937v4. **[L]** Lemas 3–4: rico implica diverso, también para pares. *Roza.*
- **Kwan, Sah, Sauermann y Sawhney**, arXiv:2208.02874v2; Forum Math. Pi 11 (2023) e21. **[L, sólo introducción]** Teor. 1.2:
  `sup_x P(e(G[U]) = x) ≤ K n^{−3/2}` en grafos Ramsey. *Roza:* número de aristas, no residuos de grados.
- **Charroin**, `induced-afk-divisible-subgraphs` (12/2026). **[L, sólo README]** Inducidos con grados divisibles por `q`
  bajo grado mínimo grande, vía la constante de Davenport. *Otro régimen:* no menciona grafos Ramsey.

**Contra `RAMA_V.md`:**
- **Jenssen, Keevash, Long y Yepremyan**, *Distinct degrees in induced subgraphs*, arXiv:1910.01361v1. **[L]**
  - *Lema 8:* si ningún inducido tiene `k` grados distintos, `V(G)` se parte en a lo sumo `4k` clases con
    `|N(u) △ N(u')| ≤ 2¹¹k²` dentro de cada una.
  - *Lema 9:* si `|V₁| ≥ 2D` y dentro de `V₁` y de `V₂` las vecindades difieren en a lo sumo `D`, entonces todos los
    vértices de `V₁` tienen a lo sumo `4D` vecinos en `V₂`, o todos tienen al menos `|V₂| − 4D`.
  - *Lema 11:* de esas clases se pasa a una perturbación de un *blow-up* no degenerado.
  - **Es el paralelo más cercano al paso «cada cruce es casi un bit» de V.** Ese paso no debería presentarse como idea
    nueva. *No implica V:* su control es puntual, el de V es en promedio, y ninguno de esos lemas concluye algo sobre `F`.
- **Long y Ploscaru**, *Distinct degrees and homogeneous sets II*, arXiv:2409.14134v1. **[L, secciones 1–4 y Teor. 5.1]**
  Teor. 1.2: si `hom(G) ≤ √n`, hay un inducido con al menos `(n²/hom(G))^{1/3} e^{−C(log n)^{2/3}}` grados distintos.
  El Lema 4.7 arma grupos disjuntos de vértices de vecindad parecida, con centros separados. *Roza la partición en
  grupos de V;* concluye grados **distintos**, y en lo leído no hay inducidos regulares.
- **Long y Ploscaru**, *Distinct degrees and homogeneous sets*, arXiv:2204.05932v2; J. Combin. Theory Ser. B 159 (2023)
  61–100. **[L, hasta el Teor. 5.4]** Teor. 1.1: si `hom(G) ≤ m` con `m ≥ √n`, hay `Ω((n/m)/log^{7/2}(n/m))` grados
  distintos. *Otro sentido.*
- **Bukh y Sudakov**, *Induced subgraphs of Ramsey graphs with many distinct degrees*, J. Combin. Theory Ser. B 97 (2007)
  612–619. **[X]** El PDF del autor no se pudo decodificar. **El Lema 2.2 no se leyó en el original**, sólo la versión
  de Narayanan–Sahasrabudhe–Tomon.
- **Habib, Mouatadid y otros**, *Approximating Modular Decomposition is Hard*. **[X]**, sólo **[B]**: define `ε`-módulos,
  noción emparentada con los grupos de V. Falta leerlo.

No encontré ningún resultado del tipo «muchos casi gemelos ⇒ inducido regular mayor que logarítmico».

## 5. Grafos transitivos o de Cayley menos un vértice

- **Evans**, *Bounds for regular induced subgraphs of strongly regular graphs*, arXiv:2202.03700v2. **[L]** Teor. 4.2:
  cotas inferior y superior para el orden de **cualquier** inducido `d`-regular de un fuertemente regular; Teor. 5.5:
  mejoran las de Haemers. Son condiciones necesarias, no existencia, y no trata grafos menos un vértice. *Roza.*
- **Lehner y Verret**, arXiv:2004.01327v2. **[L]** Hay grafos transitivos y de Cayley con un inducido 1-regular en más de
  la mitad de los vértices, por ejemplo los grafos impares, con `(n+1)/(2n+1)`. *Roza:* familias particulares.
- **Potechin y Tsang**, arXiv:2003.13166v1. **[L]** Grado máximo en inducidos de más de la mitad de los vértices;
  probado para grupos abelianos, `√((|S|+t)/2)`. *Otro tema.*
- **Bamberg, Bishnoi y Royle**, *On regular induced subgraphs of generalized polygons*, arXiv:1708.01095v2; J. Combin.
  Theory Ser. A 158 (2018) 254–275. **[L]** Teor. 3.2: cotas espectrales para inducidos regulares de bipartitos
  regulares. *Roza.*

No encontré ninguna cota inferior para `F(R − v)` con `R` transitivo, ni una potencia de `n`.

## Qué queda probado

Nada matemático: es una búsqueda. Queda documentado que el enunciado de N2, y la forma del de N1, ya están en un borrador
público ajeno; que R y V tienen paralelos técnicos publicados; y que hay dos referencias de LLT que conviene citar
(2508.18731 y 1005.1136, Lema 6.2).

## Qué no

- No queda probada la novedad de R, V, L ni `F(R − v)`.
- La búsqueda no cubrió MathSciNet ni zbMATH, ni recorrió citas hacia adelante.
- Ningún enunciado [L] fue cotejado con el PDF: `pdftoppm` no está instalado y los PDF no se pudieron abrir.

## Primer paso que falta

Abrir lo que no respondió: `erdosproblems.com/82` (403), el texto de Howe y otros (`conjectures.io`, 522 en tres
intentos), Bukh–Sudakov y Habib–Mouatadid.

## Siguiente paso concreto

1. Una persona abre `erdosproblems.com/82` en un navegador y busca una tasa posterior al 12/12/2026.
2. Agregar a la v3 las citas de 2508.18731 y del Lema 6.2 de 1005.1136, tras cotejar los PDF.
3. Mantener la atribución del orden `√n` a Charroin, y citar los Lemas 8, 9 y 11 de 1910.01361 si V sale del repo.

ESTADO: PARCIAL CON ANTECEDENTE: N2 y la forma de N1 están en un borrador público ajeno; para R, V, la tasa de L y `F(R − v)`, sin antecedente encontrado, lo que no prueba novedad.
