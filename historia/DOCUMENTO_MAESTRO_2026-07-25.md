# Erdős Problem #82 — Documento Maestro

**Última actualización**: 25 de julio de 2026
**Autor**: Ariel Levy (con asistencia computacional de Claude)

> **Nota sobre la numeración**: durante parte de la sesión inicial este problema se llamó "#81" por error. La numeración correcta en la base de Bloom (https://www.erdosproblems.com) es **#82**. El #81 es otro problema (sobre particiones de aristas en grafos cordales). Toda la matemática del proyecto es válida — solo cambia el número de referencia.

---

## Tabla de contenidos

1. [El problema](#el-problema)
2. [Resultados demostrados (incondicional)](#resultados-demostrados-incondicional)
3. [Resultados computacionales (n hasta 200)](#resultados-computacionales-n-hasta-200)
4. [Caminos descartados, con razón estructural](#caminos-descartados-con-razón-estructural)
5. [Direcciones pendientes de evaluación](#direcciones-pendientes-de-evaluación)
6. [Plan secuencial para retomar](#plan-secuencial-para-retomar)
7. [Estructura del proyecto](#estructura-del-proyecto)
8. [Referencias](#referencias)

---

## El problema

Erdős, Fajtlowicz y Staton (c. 1980) preguntaron:

> Sea F(n) el mayor entero tal que todo grafo en n vértices contiene un subgrafo regular inducido en al menos F(n) vértices. ¿Es cierto que F(n)/log n → ∞?

Estado de conocimiento previo:
- **Cota inferior** (heredada de Ramsey; vigente 2026: GNNW, `R(k,k) ≤ 3.8^{k+o(k)}`): F(n) ≥ (0.5192−o(1))·log₂n — y toda la ruta Ramsey tiene techo (2+o(1))·log₂n (Erdős 1947)
- **Cota superior** (Levy 2026, Teorema A, arXiv enviado): F(n) ≤ (√(2e)+o(1))·√n = 2.3316√n — mejora la de Dyson–McKay (√(163n/9) = 4.257√n; su v2 anuncia 2.424)
- **Valores pequeños**: `f(16)=4`, `f(17)=...=f(20)=5`; `5≤f(n)≤6` para `21≤n≤29`

La conjetura sigue **abierta desde ~1980 (~46 años)**.

---

## Resultados demostrados (incondicional)

### Teorema 1 (caso triangle-free)

> Existe c > 0 absoluta tal que todo grafo triangle-free G en n vértices satisface
> F(G) ≥ c·√(n log n).

**Demostración** (resumen): casos según el grado máximo Δ.
- Si Δ ≥ √(n log n): el vecindario del vértice de grado máximo es un set independiente (G triangle-free) → α(G) ≥ Δ.
- Si Δ < √(n log n): aplicamos Shearer (1983), α(G) ≥ (1+o(1)) n log d / d donde d es grado promedio.

**Sharpness**: la cota es sharp salvo constante por Kim 1995 (R(3,t) = Θ(t²/log t)).

### Teorema 2 (caso K_r-free, r fijo)

> Para cada r ≥ 3 fijo, existe c_r > 0 tal que todo grafo K_r-free G en n vértices satisface
> F(G) ≥ c_r · n^{1/(r-1)} (log n)^{(r-2)/(r-1)}.

**Demostración**: combinando R(r,t) ≤ (1+o(1)) t^{r-1}/(log t)^{r-2} (AKS80 refinado por Li-Rousseau-Zang) con extracción de set independiente.

**Tabla de exponentes**:

| r | Hipótesis | F(G) ≥ |
|:-:|:-:|:-|
| 3 | triangle-free | n^{1/2} (log n)^{1/2} |
| 4 | K₄-free | n^{1/3} (log n)^{2/3} |
| 5 | K₅-free | n^{1/4} (log n)^{3/4} |
| 6 | K₆-free | n^{1/5} (log n)^{4/5} |

Para r=4 la cota es sharp hasta polilogs (Mattheus-Verstraëte, Annals 2024).

### Teorema 3 (refinamiento, ω creciente — incondicional)

> Sea ω: ℕ → ℕ con ω(n) → ∞ y ω(n) = o(log n / log log n). Para toda secuencia {G_n} de grafos K_{ω(n)+1}-free con |V(G_n)| = n,
> F(G_n) / log n → ∞.

**Demostración** (vía Erdős-Szekeres elemental):

Lema 4: G K_s-free n vértices ⇒ α(G) ≥ ((s-1)/e) · n^{1/(s-1)} - O(s).

*Sale de R(s,t) ≤ C(s+t-2, s-1) ≤ (s+t-2)^{s-1}/(s-1)! despejando t y aplicando Stirling.*

Aplicando con s = ω(n)+1:

log F(G_n) ≥ log n / ω + log ω - O(1).

Como ω = o(log n / log log n), el cociente log n / ω crece más rápido que log log n, garantizando F(G_n)/log n → ∞.

### Corolario (reducción del problema)

> La conjetura completa de #82 se reduce a probar
> F(G_n) / log n → ∞ para ω(G_n) ≥ Ω(log n / log log n).

Este es el rango donde viven los grafos extremales conocidos: Bollobás-AKS, G(n, 1/2).

---

## Resultados computacionales (n hasta 200)

ILP exacto vía CBC/PuLP sobre el modelo Bollobás-AKS (random graph con P_{ij} = p_i·p_j, p_i = 1/4 + i/(2n)):

| n | F(G) = α(G) | √n · log^{3/4} n | F/AKS | F/log n |
|:-:|:-:|:-:|:-:|:-:|
| 50 | 13 | 19.7 | 0.66 | 3.32 |
| 100 | 20 | 31.4 | 0.64 | 4.34 |
| 150 | 21 | 41.0 | 0.51 | 4.19 |
| 200 | 24 | 49.4 | 0.49 | 4.53 |

**Tres hallazgos**:

1. **F(G) = α(G) en este modelo**. Para todos los grados d > 0 probados, no hay subset d-regular más grande que el set independiente. Significa que en el Bollobás-AKS simple, **el set independiente domina** — no hay estructura regular oculta no-trivial.

2. **F crece como √n, sin factor log^{3/4}**. F/AKS decreciente → el modelo simple no satura la cota AKS upper bound.

3. **F/log n crece** (3.3 → 4.5 al cuadruplicar n) — evidencia computacional consistente con la conjetura.

**Validación de la herramienta** (sanity check con grafos auto-regulares):
- Paley(13): F=13 ✓
- Paley(17): F=17 ✓
- T(12,3): F=12 ✓
- T(15,3): F=15 ✓

---

## Caminos descartados, con razón estructural

Durante el proyecto se evaluaron **siete direcciones** de ataque al caso difícil de #82 (ω(G) ≥ Ω(log n / log log n)). Seis fueron descartadas con razón estructural identificable. Una merece estudio futuro.

### Patrón observado

Las herramientas modernas estándar de combinatoria asumen **estructura previa** del grafo (densidad, propiedad H-free, jumbledness, regularidad espectral, dicotomía aprovechable). El problema #82 prohíbe asumir cualquier estructura — pide cota uniforme en TODOS los grafos. Por eso esas herramientas no muerden el caso difícil.

### Tabla resumen

| Herramienta | Referencia | Veredicto | Razón estructural |
|---|---|---|---|
| Dependent Random Choice | Fox-Sudakov 2010 | Descartada | Requiere densidad alta. Survey original dice: *"current versions cannot be used for very sparse graphs"*. #82 no asume densidad. |
| Containers asimétricos | Morris-Samotij-Saxton 2018 | Descartada | Maneja restricciones locales para enumeración H-free. #82 es global con cuantificador existencial — no se descompone en restricciones tamaño-acotado. |
| Sparse pseudorandom | Conlon-Fox-Zhao 2014 | Descartada | Asume grafos (p,β)-jumbled. El grafo de Bollobás (extremal de #82) NO es jumbled — tiene estructura específica. |
| Janzer-Sudakov | FoM Pi 2023 | Descartada | Da subgrafo k-regular **no inducido**. La maquinaria borra aristas. #82 pide inducido. |
| Combinatoria aditiva | Gowers/Tao/Green | Descartada | Dicotomía estructura/aleatoriedad requiere estructura previa explotable. Normas U^k operan en setting de densidad alta. |
| Espectrales | Alon-Cheeger-Hoffman | Descartada | Métodos potentes (expander mixing lemma, Cheeger) requieren regularidad o expansión de partida. Los grafos extremales de #82 no la tienen. |

### Detalles por dirección

**1. Dependent Random Choice (DRC)** — Fox-Sudakov 2010

*Qué hace*: dado un grafo denso, encuentra un subset U donde todos los pares tienen muchos vecinos comunes (codegrees concentradas).

*Por qué no aplica a #82*: Lema 2.1 requiere d ≳ n^{1-1/r}, es decir m ≳ n^{2-1/r} aristas. El problema #82 vive sin esa hipótesis. Bollobás construye grafos con densidad intermedia (no ε n² ni n^{1+o(1)}) donde F es chico — DRC no los toca.

*Confirmado por el propio survey*: "current versions of dependent random choice cannot be used for very sparse graphs".

---

**2. Containers asimétricos** — Morris-Samotij-Saxton 2018

*Qué hace*: enumera funciones h: V → {0,1} sujetas a restricciones (A₀, A₁) — útil para contar grafos H-free.

*Por qué no aplica a #82*: containers manejan propiedades descritas por **restricciones locales** sobre conjuntos pequeños. La propiedad "F(G) ≥ k" es **global con cuantificador existencial**: existe S ⊂ V con |S| ≥ k tal que G[S] es regular. No admite codificación en restricciones tamaño-acotado.

*Tipo de problema vs. tipo de problema*: containers atacan **enumeración H-free**, #82 pide **existencia de subgrafo regular**.

---

**3. Sparse pseudorandom graphs** — Conlon-Fox-Zhao 2014

*Qué hace*: extiende DRC a grafos (p, β)-jumbled — sparse pero pseudorandom (espectro acotado, distribución uniforme de aristas).

*Por qué no aplica a #82*: todos los teoremas son condicionales a pseudorandomness. El grafo de Bollobás-AKS NO es jumbled — tiene estructura específica que produce el upper bound. La maquinaria sparse pseudorandom no toca ese grafo.

---

**4. Janzer-Sudakov** — Forum of Mathematics Pi 2023

*Qué hace*: resolvió el problema Erdős-Sauer 1975. Todo grafo n-vértices con grado promedio ≥ C log log n contiene subgrafo k-regular.

*Por qué pareció prometedor inicialmente*: el threshold log log n es extremadamente bajo, mucho mejor que log n. Su key lemma menciona "induced subgraph with much better regularity properties".

*Por qué no aplica a #82*:
- El subgrafo k-regular es **no inducido** — la maquinaria borra aristas.
- En #82 las aristas están fijas por el grafo original. No podés tocarlas.
- El "induced" del key lemma es paso intermedio del argumento; el output final no preserva la estructura inducida.

*Conclusión adicional*: el que esta técnica resuelva Erdős-Sauer (no inducido) pero no toque #82 (inducido) sugiere que la diferencia inducido/no-inducido es **barrera estructural real**, no superficial.

---

**5. Combinatoria aditiva** — Gowers, Tao, Green

*Qué hace*: dicotomía structure vs randomness — descompone objetos en parte estructurada más parte casi-aleatoria. Normas U^k de Gowers, Freiman, Balog-Szemerédi-Gowers.

*Por qué no aplica a #82*: requiere que el objeto tenga ya alguna estructura aprovechable: densidad alta, propiedad aritmética, gap espectral. El libro de Yufei Zhao (MIT 2023) tiene la dicotomía como tema central explícito. El lema de Szemerédi solo funciona en grafos densos. Sparse regularity (Kohayakawa-Rödl) requiere pseudoaleatoriedad del host.

---

**6. Métodos espectrales** — Alon, Cheeger, Hoffman, expander mixing

*Qué hace*: relaciona autovalores del grafo con propiedades estructurales. Expander mixing lemma da info sobre subgrafos en grafos con buen gap espectral.

*Por qué no aplica a #82*: AKS 2008 ya usa argumentos espectrales internamente — no es área inexplorada. Las técnicas espectrales potentes requieren empezar desde un grafo con propiedades espectrales conocidas (regularidad, expansión, gap). Esos son precisamente los grafos donde #82 es **fácil**. Para grafos arbitrarios sin estructura espectral previa, las herramientas no muerden.

*Datos relevantes*: papers recientes (Draganić-Keevash 2024 sobre paths inducidos en expanders, Chapman-Linial-Peled sobre expansion local) aplican espectrales a problemas similares — pero parten de grafos que ya son expanders. No funciona partiendo de grafos arbitrarios.

---

## Direcciones pendientes de evaluación

Las siguientes direcciones **no fueron evaluadas a fondo** durante el proyecto. Se identifican como candidatas porque potencialmente rompen el patrón "asumir estructura". Cada una requiere lectura de papers específicos antes de dictaminar si aplica o se descarta.

### Dirección 1: KSSS 2023 — DESCARTADA tras evaluación 2026-05-02

**Referencia**: Kwan-Sah-Sauermann-Sawhney, *Anticoncentration in Ramsey graphs and a proof of the Erdős-McKay conjecture*. Forum of Mathematics Pi 11:e21 (2023). arXiv:2208.02874.

**Lo que prueban (Teorema 1.2)**: anti-concentración escalar de $e(G[U])$ en C-Ramsey graphs.

**Por qué no aplica a #82**: KSSS controla la **dispersión** de un escalar (edge count), #82 pide **concentración** simultánea de un vector (todas las degrees-in-S iguales). Las dos preguntas son estructuralmente duales/opuestas. La maquinaria — inverse Littlewood-Offord cuadrático, Carbery-Wright, decoupling — está pointed wrong-way.

**Caveat útil**: el Lemma 4.12 de KSSS (dicotomía aditiva sobre el degree sequence, particion en O(1) buckets de near-constant degree) es información estructural sobre C-Ramsey graphs que vale guardar como hecho separado, aunque no produzca lower bound sobre F(G) por sí sola.

Confirmación negativa: 0 menciones de "induced regular subgraph" o F(G) en el paper. Los autores no consideraron la conexión.

---

### Dirección 2 (prioridad alta): ML/FunSearch para descubrir construcciones extremales

**Referencia base**: Romera-Paredes et al., *Mathematical discoveries from program search with large language models*. Nature 625:468-475 (2024).

**Por qué es candidata**: FunSearch es exactamente lo opuesto a "asumir estructura previa". Es búsqueda generativa sobre el espacio de construcciones combinatorias, evaluada por una función objetivo computable. Para #82 la función objetivo es F(G), que ya sabemos calcular con ILP hasta n=200.

**Precedente directo**: cap sets — FunSearch encontró construcciones nuevas que humanos no veían en décadas, mejorando lower bounds que eran "estables" desde 1990s.

**Status estructural**: rompe el patrón porque **descubre construcciones**, no aplica teoremas. No requiere asumir estructura.

**Pregunta a responder**: ¿se puede entrenar FunSearch-style para descubrir grafos n-vértices con F(G) menor que las construcciones conocidas (Bollobás-AKS)?

**Costo**: implementación es trabajo de semanas-meses. Requiere infraestructura GPU. Una versión modesta corre en F16 spot Azure ($50 USD planeados).

**Por qué es compatible con perfil técnico**: AI Developer, Python, infraestructura — exactamente lo que requiere.

---

### Dirección 3: Malliaris-Shelah — DESCARTADA tras evaluación 2026-05-02

**Referencia**: Malliaris-Shelah, *Regularity lemmas for stable graphs*. Trans. AMS 366 (2014). arXiv:1102.3904.

**Lo que prueban (Theorem 5.18)**: para grafos con la **non-k-order property** (cota finita sobre half-graphs inducidos = "estables"), una versión mejorada del lema de regularidad de Szemerédi sin pares irregulares y con bound exponencial $m \leq (3+\epsilon)(8/\epsilon)^{k_{**}}$ en lugar de torre.

**Por qué no aplica a #82** (dos obstáculos):

1. **Hipótesis falla en extremales**: los grafos extremales de #82 (C-Ramsey, Bollobás-AKS, $G(n, 1/2)$) son **random-like** — contienen half-graphs inducidos arbitrariamente grandes (probabilístico, $\Theta(\log n)$). NO son $k$-stable para ningún $k$ fijo. La hipótesis falla en el régimen difícil. *Observación del propio paper*: "in a graph with the non-k-order property the density between sufficiently large $\epsilon$-regular pairs will be near 0 or 1" — los grafos estables tienen densidades 0/1, mientras los extremales de #82 tienen densidad intermedia (Erdős-Szemerédi).

2. **Output no traduce a F(G)**: aún si aplicara, la conclusión es una **partición de regularidad con buenos constantes**. Eso no traduce directamente a un lower bound sobre $F(G)$ — regularidad de pares ≠ existencia de subgrafo regular inducido.

Detalle completo en `documentos/direccion3_malliaris_shelah.md`.

---

### Dirección 4: TDA — DESCARTADA tras evaluación 2026-05-02

**Referencia**: Carlsson, *Topological pattern recognition for point cloud data*. Acta Numerica 23 (2014).

**Idea**: clique complex de $G$ + persistent homology. Hipótesis: subgrafos regulares tienen firma topológica.

**Por qué descartado**: las invariantes TDA son **agregadas globales** (rangos de $H_k$); $F(G)$ es **existencia combinatorial específica**. Búsqueda confirma: 0 papers aplicando TDA a $F(G)$. La firma topológica de $G[S]$ regular varía drásticamente según $d$ y la estructura — no hay invariante topológica que controle $F(G)$.

Detalle en `documentos/direccion4_tda.md`.

---

### Dirección 5: Graph limits — DESCARTADA tras evaluación 2026-05-02

**Referencia**: Lovász, *Large Networks and Graph Limits*. AMS 2012.

**Idea**: extender $F$ a funcional sobre graphons $W: [0,1]^2 \to [0,1]$, usar herramientas de optimización analítica.

**Por qué descartado**: $F$ es **entera y existencial**; graphons capturan **densidades de subgrafos** (homomorphism counts). La extensión natural $F(W) = \sup\{\mu(U) : \deg_W(\cdot|U) \text{ constante}\}$ es trivial (medida cero satisface) o no traduce. Aún si se definiera apropiadamente, el round-trip discreto↔continuo pierde factores que son fatales para #82 (que solo pide $\omega(\log n)$). Búsqueda confirma: 0 papers extendiendo $F$ a graphons.

Detalle en `documentos/direccion5_graph_limits.md`.

---

## Candidatos de matemática nueva — descartados (análisis 2026-05-02)

Tras descartar D1 KSSS y observar el patrón de fracaso de las 7 herramientas existentes, se identificaron 3 candidatos de "índice o herramienta nueva" que potencialmente romperían el patrón. Cada uno fue evaluado a fondo y descartado con razón estructural identificable. Las notas de trabajo están en `documentos/candidato{1,2,3}_*.md`.

### Cand 1 — Pro-concentración / Reverse Littlewood-Offord

**Idea**: dual de KSSS — pro-concentración del vector $\mathbf{D}(W) = (\deg_{G[W]}(v))_{v \in W}$ en el subespacio diagonal, vía argumento de varianza + integralidad ("varianza < 1 ⟹ degrees todos iguales por enteridad").

**Precedente directo**: Krivelevich-Sudakov-Wormald 2008 — usaron segundo momento para probar $F(G(n, 1/2)) = \Theta(n^{2/3})$. Su técnica usa esencialmente independencia de aristas en $G(n, 1/2)$.

**Hallazgo decisivo (AKS 2008)**: el paper "Large Nearly Regular Induced Subgraphs" (Alon-Krivelevich-Sudakov, SIAM J. Discrete Math. 22) ya estudió formalmente la idea de near-regular vía la función $f(n, c)$:

| Régimen | Bound |
|---|---|
| $c > 2.1$ fijo (loose) | $n^{1 - O(1/c)} \leq f(n, c) \leq O(cn / \log n)$ |
| $c = 1+\epsilon$ chico | $f(n, c) \geq n^{\Omega(\epsilon^2 / \log(1/\epsilon))}$ |
| $c = 1$ (exacto) | $\Omega(\log n) \leq f(n, 1) \leq O(n^{1/2} \log^{3/4} n)$ |

(Estos bounds NO estaban documentados en versiones previas del MAESTRO. Se agregan ahora.)

**Por qué descartado**: forzar exact-regular requiere $\epsilon < 1/\delta$. Sustituyendo en AKS (ii):
$$m \geq n^{(1/m)^2 / \log m} \implies m^2 (\log m)^2 \geq \log n \implies m \gtrsim \sqrt{\log n}/\log m$$
**Peor que el trivial Ramsey $\Omega(\log n)$**. La integralidad simple no puentea el gap near→exact.

### Cand 2 — Polinomio enumerador + Lorentzian polynomials

**Idea**: estudiar el polinomio $R_G(z) = \sum_k R_G(k) z^k$ donde $R_G(k) = \#\{S : |S|=k, G[S] \text{ regular}\}$ vía la maquinaria Brändén-Huh 2020 (Lorentzian polynomials, log-concavidad).

**Por qué descartado**: la maquinaria requiere que el sequence sea de bases de matroide (o equivalentemente que el soporte sea M-convexo). **Test fundamental**: ¿es $\mathcal{R}(G) = \{S : G[S] \text{ regular}\}$ cerrado bajo subsets?

**Contraejemplo**: $G = $ dos aristas disjuntas. $G[V]$ es 1-regular (matching). Quitar un vértice: degrees $(1, 1, 0)$, no regular. **$\mathcal{R}(G)$ NO es complejo simplicial ni matroide**.

Búsqueda de literatura: 0 papers aplicando Lorentzian polynomials a regular induced subgraphs.

### Cand 3 — Método de entropía

**Idea**: aplicar Shearer/Han/Madiman-Tetali al conteo de regulares inducidos. Si $H(\text{distrib. de regulares}) > 0$, el count es positivo.

**Por qué descartado**: el método de entropía requiere descomposición — factorización (Brégman), submodularidad (Madiman-Tetali), localidad (containers, Kruskal-Katona). La constraint "$G[S]$ regular" se acopla por aristas compartidas: dos constraints sobre $u, v$ comparten la indicador de la arista $uv$. **No hay cubrimiento independiente**, **no es submodular** sobre aristas. La regularidad inducida no admite la descomposición que las herramientas de entropía requieren.

### Síntesis del análisis triple

Los tres candidatos fallan por razones **estructuralmente distintas**:
- Cand 1: gap cuantitativo (near→exact)
- Cand 2: no es matroide (no clausura bajo subsets)
- Cand 3: no factoriza (no submodularidad)

Las tres razones apuntan al mismo hecho: **la regularidad inducida sobre grafos arbitrarios no admite ninguna de las propiedades estándar (clausura, factorización, gap accesible, régimen estructurado) que las herramientas modernas explotan**. Eso es la información real del análisis.

**Implicación**: una resolución de #82 requiere herramienta que **no opere por descomposición/factorización/relajación**. Eso elimina prácticamente el toolkit moderno entero. Refuerza estructuralmente la dirección computacional (Cand 2 original = D2 = FunSearch en plan), que opera por evaluación directa sin requerir estructura.

---

## Plan secuencial para retomar

Una a la vez, en orden de probabilidad estimada (estimación honesta, puede estar equivocada):

### Fase 0 (ya pendiente): cierre del trabajo de hoy

1. Mandar mail a Bloom o Hunter validando novedad de Teoremas 1, 2, 3. Draft listo en `documentos/novelty_check.md`.
2. Decidir Camino 2 computacional: Gurobi sí/no, $50 USD Azure.
3. Si vas a colaborar con matemático: pasarle este documento + `evaluacion_direcciones.md`.

### Fase 1 (semanas 1-4): ML/FunSearch — Dirección 2

**Por qué primera**: precedente directo (cap sets), compatible con tu perfil, publicable independientemente del resto. Si encuentra grafo extremal nuevo, contribución concreta sin necesitar resolver #82.

**Outputs esperados**: implementación, dataset de grafos descubiertos, comparación con Bollobás-AKS.

### Fase 2 (meses 2-3): KSSS 2023 — Dirección 1

**Por qué segunda**: la más prometedora matemáticamente, pero requiere lectura técnica seria. Tu matemático debería involucrarse acá.

**Outputs esperados**: nota técnica corta evaluando si la maquinaria KSSS extiende a F(G). Si sí, paper colaborativo posible.

### Fase 3 (meses 4-6): Malliaris-Shelah — Dirección 3

**Por qué tercera**: requiere leer teoría de modelos, costo de entrada alto. Pero rompe el patrón estructural más claramente.

### Fase 4 (mes 6+): TDA y graph limits — Direcciones 4 y 5

**Por qué últimas**: más especulativas. Considerarlas solo si las anteriores no produjeron avance y queda interés.

---

## Estructura del proyecto

```
erdos82_proyecto/
├── DOCUMENTO_MAESTRO.md              ← Este documento
├── explicacion_en_prosa.md           ← Versión accesible sin matemática
├── evaluacion_direcciones.md         ← Las 7 herramientas evaluadas (resumen)
├── cinco_direcciones_pendientes.md   ← Las 5 direcciones nuevas (resumen)
├── CIERRE_PROYECTO.md                ← Estado original del cierre
│
├── documentos/
│   ├── erdos82_partial_resolution.md   ← Argumento formal Teoremas 1, 2
│   ├── teorema3_incondicional.md       ← Teorema 3 con Lema 4
│   ├── novelty_check.md                ← Plan mail a Bloom
│   └── roadmap.md                      ← Roadmap original
│
└── codigo/
    ├── erdos82_core.py              ← Funciones básicas
    ├── solver_ilp.py                ← Cálculo F(G) vía PuLP/CBC
    ├── construcciones_extremales.py ← Bollobás-AKS y otros modelos
    ├── heuristica_v2.py             ← Búsqueda local (mediocre)
    ├── experimento_final.py         ← Pipeline completo
    ├── resultados_bollobas.md       ← Datos n=200 con análisis
    └── README.md                    ← Instrucciones
```

---

## Honestidad sobre lo que NO sabemos

**El proyecto NO resolvió la conjetura.** Era esperable. Lo que sí queda:

- Tres teoremas demostrados parciales (probable folklore matemático, articulación nueva en contexto de #82)
- Mapa claro de qué herramientas no funcionan y por qué
- Cinco direcciones identificadas que merecen evaluación seria
- Herramienta computacional funcionando y validada hasta n=200

**Lo que requiere humildad**: 46 años de matemáticos con nivel medalla Fields no resolvieron esto. La probabilidad de que cualquier dirección listada acá efectivamente resuelva #82 es **baja**. La probabilidad de que ninguna funcione es **alta**.

**Esto sigue siendo trabajo válido**: cada evaluación negativa (cuando es estructural y bien hecha) es contribución al campo. Saber por qué una técnica NO aplica importa.

---

## Referencias

**Sobre el problema #82**:
- [AKS] Alon, Krivelevich, Sudakov. *Large nearly regular induced subgraphs*. SIAM J. Discrete Math. 22 (2008).
- [AKS80] Ajtai, Komlós, Szemerédi. *A note on Ramsey numbers*. J. Combin. Theory A 29 (1980).
- [Bl] Bloom. *Erdős Problem #82*. https://www.erdosproblems.com/82
- [CG] Chung, Graham. *Erdős on Graphs: His Legacy of Unsolved Problems*. AK Peters 1998.
- [CY] Caro, Yuster. *Induced subgraphs with many repeated degrees*. arXiv:1811.07221.
- [DM] Dyson, McKay. *Ramsey numbers for regular induced subgraphs*. arXiv:2604.08215 (abril 2026).
- [KSW] Krivelevich, Sudakov, Wormald. *Regular induced subgraphs of a random graph*. arXiv:0808.2023.
- [MV] Mattheus, Verstraëte. *The asymptotics of r(4,t)*. Ann. Math. 199 (2024).
- [Sh83] Shearer. *A note on the independence number of triangle-free graphs*. Discrete Math. 46 (1983).

**Direcciones evaluadas (descartadas)**:
- Fox, Sudakov. *Dependent random choice*. Random Structures Algorithms 38 (2011).
- Morris, Samotij, Saxton. *An asymmetric container lemma*. arXiv:1806.03706.
- Conlon, Fox, Zhao. *Extremal results in sparse pseudorandom graphs*. Adv. Math. 256 (2014).
- Janzer, Sudakov. *Resolution of the Erdős-Sauer problem*. Forum of Math. Pi 11 (2023).
- Zhao. *Graph Theory and Additive Combinatorics*. Cambridge 2023.

**Direcciones pendientes (no evaluadas a fondo)**:
- [KSSS] Kwan, Sah, Sauermann, Sawhney. *Anticoncentration in Ramsey graphs and a proof of the Erdős-McKay conjecture*. Forum of Math. Pi 11:e21 (2023). arXiv:2208.02874.
- [FS24] Romera-Paredes et al. *Mathematical discoveries from program search with large language models*. Nature 625:468-475 (2024).
- [MS] Malliaris, Shelah. *Regularity lemmas for stable graphs*. Trans. AMS 366 (2014).
- [Lov] Lovász. *Large Networks and Graph Limits*. AMS Colloquium Publications 60 (2012).

---

*Documento maestro consolidado. Reemplaza los archivos individuales como punto de entrada al proyecto. Los archivos individuales se mantienen para detalle técnico.*
