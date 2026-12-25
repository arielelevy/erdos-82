# Encargo 121 · Enunciados exactos de cinco herramientas que el repo cita

Frente con web y sin consola, 24/12/2026. Un agente (Fable 5.2), sin gate.

**Cómo se leyó.** Cada fuente la leyó un subagente lector de páginas (uno por artículo) sobre la versión HTML de
arXiv (`arxiv.org/html/<id>vN`); los PDF llegaron como binario comprimido y **no se leyeron**. El lector tiene un
tope de 125 caracteres por cita literal, así que lo que va entre comillas «…» es literal y lo demás es
**transcripción de las fórmulas con redacción propia**, hecha por el lector con el texto delante. Yo no vi el texto
de las fuentes: vi los informes de los lectores. Eso es un eslabón más que «leído por mí»; lo declaro en cada ítem.
La primera sesión se cortó por límite de uso sin leer nada; todo lo de abajo es de la segunda.

## Qué queda probado (enunciados leídos en la fuente por el lector)

### 1. Alon–Krivelevich–Sudakov, «Large nearly regular induced subgraphs» — arXiv:0710.2106v2 (25/02/2008)

Leído en `https://arxiv.org/html/0710.2106v2` (introducción completa) y resumen en `https://arxiv.org/abs/0710.2106`.

**Definiciones (transcripción).** `G` es `c`-casi regular si `Δ(G) ≤ c·δ(G)`. Para `c ≥ 1`, `f(G,c)` es el máximo
`|U|` con `G[U]` `c`-casi regular; `f(n,c) = min f(G,c)` sobre los grafos de `n` vértices. `f(n,1)` es el caso
regular (el `F(n)` del repo). Densidad: `p = |E|/C(|V|,2)`.

**Numeración real de la introducción** (corrige la del encargo: no hay «Teorema 1.1»; 1.1 y 1.5 son proposiciones):

- **Proposición 1.1.** «There exists an absolute constant b so that for K≥2.1», `f(n,K) ≥ n^{1−b/K}`.
- **Teorema 1.2** (transcripción). Sean `ε > 0` chico y `0 < p < 1`. Para todo `n` suficientemente grande, todo grafo
  de `n` vértices con densidad **al menos `p`** contiene un inducido `(1+ε)`-casi regular con al menos
  `0,5·(ε/6)^{(144/ε²)·ln(1/p)}·n` vértices.
  Hipótesis: densidad `≥ p` fija; tamaño **lineal** en `n` con constante que depende de `ε` y `p`; es casi regular,
  no regular.
- **Teorema 1.3** (transcripción). Sea `ε > 0` constante suficientemente chica. Para todo `n` suficientemente grande,
  `f(n,1+ε) ≥ n^{ε²/(250·ln(1/ε))}`. Sin hipótesis de densidad.
- **Teorema 1.4** (transcripción). `f(n,1) ≤ O(n^{1/2}·log^{3/4} n)`. El artículo dice que mejora levemente la cota de
  Bollobás `f(n,1) ≤ c(ε)·n^{1/2+ε}` para todo `ε > 0`.
- **Proposición 1.5** (transcripción). Para toda constante `K ≥ 2`, `f(n,K) ≤ 7K·n/log n`.

**Sobre `f(n,1)` en la introducción.** «The problem of estimating f(n,1) was posed by Erdős, Fajtlowicz and Staton».
Ramsey da `f(n,1) ≥ Ω(ln n)`. Sobre la conjetura `f(n,1)/ln n → ∞`: «We are unable to prove or disprove this
conjecture.» El resumen (iii): `Ω(ln n) ≤ f(n,1) ≤ O(n^{1/2} ln^{3/4} n)`.

**Contra el repo.** `AGENTS.md` cita «`f = O(n^{1/2}·log^{3/4}n)` (AKS, Thm 1.4)»: **coincide**. El exponente del log
es `3/4` y el objeto es `f(n,1)`.

Etiqueta: **PROBADO** (enunciado leído en la fuente por el lector; fórmulas transcriptas, no citadas literalmente,
salvo las comillas). No leído: el PDF; el cuerpo de las pruebas.

### 2. Krivelevich–Sudakov–Wormald, «Regular induced subgraphs of a random graph» — arXiv:0808.2023v1 (14/08/2008)

Leído en `https://arxiv.org/html/0808.2023v1`, primeros ~40.000 de ~67.600 caracteres (resumen, §§1–3 y comienzo
de §4), y `https://arxiv.org/abs/0808.2023` (única versión: v1).

- **Resumen.** «We prove that with high probability a largest induced regular subgraph of G(n,1/2) has about n^{2/3}
  vertices.»
- **Teorema 1.1** (`G = G(n,1/2)`, `n → ∞`):
  - *Cota superior:* «with high probability every induced regular subgraph of G has at most 2n^{2/3} vertices.»
  - *Cota inferior:* «for k = o(n^{2/3}), with high probability G contains a set of k vertices that span a
    (k−1)/2-regular graph».
  - Sólo `p = ½`. La superior tiene constante 2; **la inferior es para todo `k = o(n^{2/3})`, sin constante**: no da
    `c·n^{2/3}` con `c > 0` fijo. En la prueba `k` es impar (paráfrasis del lector).
  - «whp»: la probabilidad tiende a 1 cuando `n → ∞`.
- **Teorema 2.1** (transcripción; corolario de los Teoremas 2 y 3 de McKay–Wormald, ref. [5] del artículo). Para
  enteros `d_j = d_j(k)` con suma `λk(k−1)` par, `1/3 < λ < 2/3` y `|λk − d_j| = O(k^{1/2+ε})` uniforme con `ε` fijo
  chico, el número de grafos con sucesión de grados `d` es
  `f(d)·(λ^λ(1−λ)^{1−λ})^{C(k,2)}·∏_j C(k−1,d_j)` con `f(d) = O(1)`; si `max|λk − d_j| = o(√k)`, `f(d) ~ √2·e^{1/4}`.
- **Lema 2.2.** «For every degree sequence d = (d_1,…,d_k), P[G(k,0.5) has degree sequence d] = O(p_k).» Con `p_k` la
  probabilidad de que `G(k,½)` sea `⌊(k−1)/2⌋`-regular, y `p_k = ((1+o(1))√(πk/2))^{−k}`.
- **Lema 3.2** (el lema clave de la cota inferior). «For i = o(√k), p_{k,i} = (1+o(1)) p_k.» Con `p_{k,i}` el máximo,
  sobre grafos `H` de `i` vértices, de `P[G(k,½) es ((k−1)/2)-regular | G[i] = H]`.
- **Lema 3.1** (transcripción parcial). Para `2 ≤ i ≤ k−1`, `p_{k,i}/p_k ≤ C·e^{k·log(k/(k−i))}`.
- **Segundo momento (§3, paráfrasis).** `X` = número de `k`-conjuntos que inducen un `((k−1)/2)`-regular;
  `E[X] = C(n,k)·p_k`; basta `Var X = o(E²X)` (Chebyshev).

No leído: fin de §4, §5 (**Teorema 5.1**, la fórmula asintótica del número de regulares que contienen un `H` dado de
`o(√k)` vértices: sólo su mención en la introducción), Corolarios 4.4–4.5.

Etiqueta: **PROBADO** para el Teorema 1.1 y los Lemas 2.2 y 3.2 (citas literales). **PARCIAL** para el Teor. 2.1 y el
Lema 3.1 (transcripción) y **ABIERTO** el enunciado del Teor. 5.1 (no leído).

### 3. Bukh–Sudakov, «Induced subgraphs of Ramsey graphs with many distinct degrees», JCTB 97 (2007) 612–619

**El artículo no se pudo leer en esta pasada** (ver «Qué no»). Lo único leído en fuente es **cómo lo citan otros dos
artículos**, que es fuente secundaria respecto del Lema 2.2:

- En Narayanan–Sahasrabudhe–Tomon, **Teorema 2.2**, atribuido a Bukh–Sudakov (transcripción): para todo `C, δ > 0`
  existe `c > 0` tal que todo grafo `C`-Ramsey de `n` vértices contiene un inducido **`(c,δ)`-diverso** de al menos
  `cn` vértices. `(c,δ)`-diverso: para cada vértice `x`, `|Γ(x) △ Γ(y)| ≥ cn` para todos los `y` salvo a lo sumo
  `n^δ`. **Ojo:** acá el exponente de excepciones es un `δ > 0` **arbitrario**, no `1/5`.
- En Jenssen–Keevash–Long–Yepremyan (introducción): «Bukh and Sudakov [2] showed that any N-vertex graph G with
  hom(G) ≤ C log N has f(G) = Ω_C(N^{1/2}), thus confirming a conjecture in [5]…».
- Página de uno de los autores (`borisbukh.org/writing.html`), descripción propia, no el teorema: un grafo sin clique
  ni independiente de tamaño `C log n` contiene un inducido en el que `β(C)√n` vértices tienen grados distintos.

**Lectura anterior del repo (no mía, no de hoy).** `documentos/GATE3_cerrado_2026-08-22.md` §1(c) transcribe, de
`borisbukh.org/distinct-degrees.pdf`, leído el 22/08 por otra sesión:

> *A graph `H` of order `n` is `c`-diverse if for every `x` there are at most `n^{1/5}` vertices `y` with
> `|N(x) Δ N(y)| < cn`.* **Lemma 2.2**: `hom(G) ≤ C log n`, `K = ⌈c₂C log(C+1)⌉`, `m = 8^{−K}n`, `c = 1/K` ⟹ `G`
> tiene un inducido `c`-diverso de orden `≥ m`.

Es la única transcripción del Lema 2.2 que existe en el repo. **Hoy no la pude cotejar**: segunda tanda de intentos
(PostScript del autor, copia en ETH, ScienceDirect, DOI, CORE, Semantic Scholar, scholar.archive.org) sin texto
legible: binario, 403 o límite de tasa. Un resumen automático del `.ps` (no leído por el lector, **no verificado**)
coincide en tres puntos con esa transcripción: la definición se llama «`c`-diverse», aparece `n^{1/5}`, y el
«Teorema 2.1» es Erdős–Szemerédi (no hay «Lema 2.1»). Vale como indicio, no como lectura.

**Contra el repo.** La transcripción del 22/08 da exponente **`1/5` fijo**; la cita de NST (Teor. 2.2, leída hoy) da
`n^δ` con **`δ > 0` arbitrario** y tamaño `≥ cn`. No son el mismo enunciado. Lecturas posibles, **sin decidir**:
(a) NST enuncia una forma más fuerte que sale de la misma prueba y se la atribuye a Bukh–Sudakov; (b) alguna de las
dos transcripciones está mal. Consecuencia práctica: **quien necesite `n^δ` con `δ < 1/5` debe citar NST, Teor. 2.2
(arXiv:1609.01705v3), no «Bukh–Sudakov, Lema 2.2»**, y quien cite el Lema 2.2 debe usar `1/5`. El «conteo
`O(m^{6/5})`» de Gate 3 depende de cuál valga: con la forma de NST sería `O(m^{1+δ})`. Etiqueta: **ABIERTO**.

### 4. Narayanan–Sahasrabudhe–Tomon, «Ramsey graphs induce subgraphs of many different sizes» — arXiv:1609.01705v3 (07/09/2017)

Leído en `https://arxiv.org/html/1609.01705v3`, primeros ~40.000 de ~76.000 caracteres (resumen, §§1–3 y §4 hasta la
Afirmación 4.7), y `https://arxiv.org/abs/1609.01705`. No se cotejó con la versión de Combinatorica.

- **Definición.** `hom(G)` = mayor conjunto homogéneo. `G` de `n` vértices es `C`-Ramsey si `hom(G) ≤ C log n`,
  **logaritmo en base 2**. `Φ(G)` = conjunto de los `e(H)` con `H` inducido; `Ψ(G)` = conjunto de pares `(v(H),e(H))`.
- **Resumen.** «for any fixed C>0, every C-Ramsey graph on n vertices induces subgraphs of at least n^{2-o(1)}
  distinct sizes.»
- **Conjetura 1.1** (Erdős–McKay; transcripción): para todo `C > 0` existe `δ(C) > 0` con `{0,…,δn²} ⊂ Φ(G)` para
  todo `C`-Ramsey de `n` vértices.
- **Conjetura 1.2** (Erdős–Faudree–Sós; transcripción): `|Ψ(G)| ≥ δn^{5/2}`.
- **Teorema 1.3** (resultado principal; transcripción): para `C, ε > 0` y `n` suficientemente grande,
  `|Φ(G)| ≥ n^{2−ε}` para todo `C`-Ramsey `G` de `n` vértices. Es el único teorema numerado de la introducción.
- **Teorema 2.1** (atribuido a Erdős–Szemerédi): la densidad de aristas de todo `C`-Ramsey está en `[δ, 1−δ]`, con
  `δ = δ(C)`.
- **Teorema 2.2** (atribuido a Bukh–Sudakov): el de diversidad, arriba en §3.
- **Teorema 4.1** (transcripción): para `C, ε > 0` existen `c₁, c₂ > 0` tales que, para `n` grande, todo `C`-Ramsey
  `G` y todo entero `m` con `c₁n² ≤ m ≤ 2c₁n²` admiten `U, W` disjuntos con (1) `|e(G[U]) − m| ≤ 2n^{3/2}`;
  (2) `|W| ≥ n^{1/2−ε}`; (3) los `d_U(x)`, `x ∈ W`, están en `[l, l + n^{1/2+ε}]` con `l ≥ c₂n`; (4) los `d_U(x)` son
  distintos en `W`.
- **Teorema 4.5** (transcripción): para `C, δ > 0`, `ε > 4δ`, `n` grande y un peso inyectivo
  `ω: V(G) → {0,…,n^{1+δ}}` sobre un `C`-Ramsey, `|Ψ(G,ω)| ≥ n^{3−ε}`.
- **Lema 4.6** (versión bipartita del Teor. 2.2; transcripción): hay `X, Y` de tamaño `≥ cn` tales que la mayoría de
  los `u ∈ Y` cumplen `|Γ_X(u) △ Γ_X(v)| ≥ cn` para todos los `v ∈ Y` salvo `n^δ`.

No leído: fin de §4 (Afirmaciones 4.8–4.13), §5, referencias. **No aparece** cita a Kwan–Sudakov en lo leído.

Etiqueta: **PROBADO** el Teor. 1.3 y la definición (cita literal del resumen + transcripción); **PARCIAL** los demás
(transcripción).

**Nota para el repo.** La cabecera dice «la parte cualitativa de E₁ y (P) sale de Bukh–Sudakov y NST». Lo que NST
enuncia son **tamaños de inducidos** (`Φ`, `Ψ`), no primalidad ni lejanía modular; el insumo estructural que aporta es
la diversidad (Teor. 2.2, de Bukh–Sudakov) y el Teor. 4.1 (muchos grados distintos en una ventana `n^{1/2+ε}`).
Cualquier uso de «NST» en el repo que no pase por esos enunciados necesita su propia derivación.

### 5. Jenssen–Keevash–Long–Yepremyan, «Distinct degrees in induced subgraphs» — arXiv:1910.01361v1 (03/10/2019)

Leído en `https://arxiv.org/html/1910.01361v1`, primeros ~40.000 de ~60.000 caracteres, y
`https://arxiv.org/abs/1910.01361` (única versión: v1; la página no trae la referencia de revista, no confirmé
«Proc. AMS 2020»).

- **Definiciones.** «we call U ⊂ V(G) homogeneous if the induced subgraph G[U] is complete or empty.»
  «f(G) := max{k ∈ ℕ : G has an induced subgraph with k distinct degrees}.» «An N-vertex graph is called C-Ramsey if
  it has no homogeneous set of size C log N.» `U ⊂ V(G)` es `δ`-diverso si `|N_G(u) △ N_G(u')| ≥ δ|V(G)|` para
  `u ≠ u'` en `U`. **Ojo: este `f(G)` es número de grados distintos, no el `F(G)` del repo.**
- **Teorema 1.** «Let G be an N-vertex C-Ramsey graph. Then f(G) = Ω_C(N^{2/3}).»
- **Teorema 2** (transcripción): para todo `δ > 0` existe `c > 0` tal que todo grafo de `N` vértices con un conjunto
  `δ`-diverso de tamaño `N^{2/3}` tiene un inducido con al menos `cN^{2/3}` grados distintos.
- **Teorema 3.** «Suppose G is an N-vertex graph with N > (n-1)(k-1), where n = Ω(k^9). Then f(G) ≥ k or hom(G) ≥ n.»
  (En el resumen: `n ≥ n₀(k) = Ω(k⁹)`.) «The lower bound on N here is sharp, as shown by an appropriate Turán graph,
  and confirms a conjecture of Narayanan and Tomon.»
- **Ajuste.** «We improve this to Ω_C(N^{2/3}), which is tight up to the constant factor.» Contexto leído: resultado no
  publicado de Conlon–Morris–Samotij–Saxton sobre `f(G_{N,1/2})` del orden `N^{2/3}` whp.
- **Lemas (transcripción).** Prop. 5 (anticoncentración tipo Erdős–Littlewood–Offord): para reales `a_i ≠ 0` y
  `p_i ∈ [0,1; 0,9]`, `max_x P(Σ a_i X_i = x) = O(n^{−1/2})`. Lema 7: para `U` `δ`-diverso con `|U| ≤ N^{2/3}` hay
  `p ∈ [0,1; 0,9]^V` y `U' ⊂ U`, `|U'| ≥ c|U|`, con grados esperados de vértices distintos de `U'` separados en al
  menos 1. Lema 8: si `f(G) < k`, `V(G)` se parte en `L ≤ 4k` partes con diferencias simétricas de vecindades
  `≤ 2^{11}k²` dentro de cada parte. Lema 9: entre dos partes así, cada vértice de `V₁` tiene `≤ 4D` o
  `≥ |V₂| − 4D` vecinos en `V₂`.

No leído: Lemas 13–14, Def. 12, §3.3, observaciones finales.

Etiqueta: **PROBADO** Teoremas 1 y 3 y definiciones (literal); **PARCIAL** Teor. 2 y lemas (transcripción).

## Qué no

- **Bukh–Sudakov, Lema 2.2: NO LEÍDO.** No está en arXiv (`math/0609011` es otro artículo; búsqueda por título sin
  resultados; no figura en la página de autor de arXiv). El PDF de `borisbukh.org/distinct-degrees.pdf` existe pero
  llegó como binario. Segunda tanda: `distinct-degrees.ps` (sólo cabeceras de fuentes legibles), copia en
  `people.math.ethz.ch/~sudakovb/` (binario), ScienceDirect, CORE y Semantic Scholar (403), DOI (redirección sin
  texto), `scholar.archive.org` (límite de tasa). Los archivos que el lector bajó quedaron bajo `~/.claude`, que las
  reglas del enjambre prohíben leer: no los abrí.
- Ningún PDF se leyó: todo viene del HTML de arXiv. La numeración del HTML no se cotejó con la del PDF.
- Las partes finales de KSW (§5), NST (§4 final, §5) y JKLY (§3.3) no se leyeron.
- Citas literales de más de 125 caracteres: no hay; los enunciados largos son transcripción del lector.

## Primer paso que falla o falta

Leer el Lema 2.2 de Bukh–Sudakov en el original y decidir la discrepancia «`1/5` fijo» (transcripción del repo,
22/08) contra «`n^δ` con `δ` arbitrario» (cita en NST, Teor. 2.2). Con sólo web y lector de páginas no se puede: hace
falta extraer texto de un PDF.

## Siguiente paso concreto

Un frente con consola: bajar `https://www.borisbukh.org/distinct-degrees.pdf`, pasar `pdftotext` y copiar Lemas
2.1–2.3 con sus hipótesis; lo mismo con los PDF de arXiv para cotejar numeración y las partes no leídas.

ESTADO: PARCIAL — cuatro de las cinco fuentes leídas en el HTML de arXiv (AKS 1.2 y 1.4, KSW 1.1, NST 1.3, JKLY 1–3); el Lema 2.2 de Bukh–Sudakov sólo por cita secundaria.
