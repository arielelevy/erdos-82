# Candidato 1 — Pro-concentración / Reverse Littlewood-Offord

**Estado**: formulación afinada tras encontrar ancestro directo (KSW 2008), 2026-05-02. Reformulado como "versión adversarial determinística de KSW second moment".

**Contexto**: tras descartar 7 herramientas existentes (DRC, containers, sparse pseudorandom, Janzer-Sudakov, comb. aditiva, espectrales, KSSS) por razón estructural identificable — todas asumen estructura previa o controlan dispersión escalar — la pregunta abierta es qué tipo de herramienta nueva podría atacar #82 directamente. Tres candidatos identificados; este es el primero.

---

## 1. Motivación: KSSS está pointed wrong-way

KSSS Teorema 1.5 (versión limpia): $G$ C-Ramsey, $W$ k-subset uniforme con $\lambda n \leq k \leq (1-\lambda)n$:

$$\sup_{x \in \mathbb{Z}} \Pr[e(G[W]) = x] \leq \frac{K_{C,\lambda}}{n}$$

Esto es **anti-concentración escalar**: el polinomio $e(G[W])$ se dispersa, ningún valor es muy probable.

#82 pide la **pregunta dual**: ¿cuándo el vector $\mathbf{D}(W) := (\deg_{G[W]}(v))_{v \in W}$ se concentra en el subespacio diagonal $\Delta_W = \{d \cdot \mathbf{1}_W : d \in \mathbb{Z}_{\geq 0}\}$?

| | KSSS | #82 dual |
|---|---|---|
| Tipo de bound | sup (anti) | inf (pro) |
| Objeto | escalar $e(G[W])$ | vector $\mathbf{D}(W)$ |
| Dirección | dispersión | concentración |
| Subespacio | $\mathbb{Z}$ entero | diagonal $\Delta_W \subset \mathbb{Z}^k$ |

## 2. Formulación operativa

**Definición (índice de balance)**:
$$\beta(G, k) := \min_{S \subseteq V(G),\ |S|=k}\ \text{Var}_{v \in S}\bigl(\deg_{G[S]}(v)\bigr)$$

**Equivalencia con F(G) por integralidad**:
$$F(G) \geq k \iff \beta(G, k) = 0 \iff \beta(G, k) < 1$$

(La equivalencia $\beta < 1 \Leftrightarrow \beta = 0$ vale porque las degrees son enteras: $k$ enteros con varianza $< 1$ son todos iguales.)

**Pregunta operacional**: ¿hay maquinaria que acote por arriba $\beta(G, k)$ para todo G C-Ramsey con $k = k(n)$ creciendo apropiadamente?

## 3. Por qué esto es genuinamente nuevo

La literatura clásica de Littlewood-Offord:

| Tipo | Desarrollo | Ejemplo central |
|---|---|---|
| Anti-concentración (sup-bound, escalar) | 80+ años, muy desarrollada | Erdős, Halász, Kim-Vu, Tao-Vu, KSSS |
| Inverse LO (caracterización del fallo) | 20+ años | Tao-Vu, Nguyen-Vu, Rudelson-Vershynin |
| Pro-concentración (inf-bound, escalar) | Parcial | Log-concavidad discreta (Saumard-Wellner) |
| **Pro-concentración vectorial multivariada + integralidad** | **Prácticamente ausente** | — |

La idea concreta — usar **integralidad** para colapsar "casi-regular" a "regular exacto" vía un argumento de varianza < 1 — no aparece en literatura clásica de #82 ni en KSSS.

## 4. Primer chequeo heurístico

¿$\mathbb{E}_W[\text{Var}(\mathbf{D}(W))]$ es chica?

Para $G(n, 1/2)$ y $W$ k-subset random:
- Cada $\deg_{G[W]}(v) \sim \text{Binomial}(k-1, 1/2)$
- Varianza individual $\approx (k-1)/4$
- $\mathbb{E}\,\text{Var}(\mathbf{D}(W)) \sim k \cdot (k-1)/4 \approx k^2/4$

Para que $\beta(G, k) < 1$ con $k = \omega(\log n)$: necesitamos $k^2/4 \to 0$ en alguna sub-família — falso en aproximación naive.

**El segundo momento simple no da gratis**. Hace falta paso intermedio.

## 5. Caminos de paso intermedio

Cinco posibilidades para conseguir $\beta < 1$ partiendo de $\mathbb{E}[\beta] \sim k^2$:

1. **Restricción a sub-clase estructurada**: dentro de los buckets de KSSS Lemma 4.12 (donde $\deg_G(v)$ es casi constante), $\mathbb{E}[\beta]$ podría ser mucho más chica.
2. **Cleaning argument**: tomar $W$ con varianza chica, eliminar outliers iterativamente. Estilo Behrend / triangle removal.
3. **ε-net en el espacio de subsets**: cubrir $\binom{n}{k}$ con red fina, integer rounding.
4. **Refinamiento por concentración cuadrática**: usar Talagrand sobre $\text{Var}(\mathbf{D}(W))$ (que es polinomio de grado 4 en indicadores) para que la cola sea exponencial.
5. **Reverse-LO genuinamente nuevo**: probar que la distribución de $\mathbf{D}(W)$ tiene log-concavidad o propiedad similar que fuerza atomización en la diagonal.

## 6. Búsqueda de literatura pendiente

Términos a buscar (arxiv, Google Scholar):
- "almost regular induced subgraph"
- "variance method regular subgraph"
- "second moment regular induced"
- "balanced subgraph existence"
- "vector anticoncentration multivariate"
- "reverse Littlewood-Offord"
- "Lorentzian polynomial induced subgraph"

## 7. KSW 2008 es el ancestro directo (hallazgo crítico)

**Krivelevich-Sudakov-Wormald 2008** (`reg-ind-ran.pdf`, arXiv:0808.2023) probó vía método del segundo momento que $F(G(n, 1/2)) = \Theta(n^{2/3})$ con alta probabilidad.

Su técnica:
- $X(k) := \#\{S \subseteq V : |S|=k,\ G[S] \text{ es } (k-1)/2\text{-regular}\}$
- Cálculo de $\mathbb{E}[X]$ vía $\Pr[G(k, 1/2) \text{ es } d\text{-regular}] = p_k = ((1+o(1))\sqrt{\pi k/2})^{-k}$
- Cálculo de $\text{Var}[X]$ vía conteo $N(k, H) :=$ \# subgrafos $d$-regulares en $k$ vértices que contienen $H$ (Theorem 5.1)
- Por Chebyshev, $X > 0$ w.h.p. para $k = o(n^{2/3})$

**Ingrediente esencial**: independencia de aristas en $G(n, 1/2)$. La probabilidad de que dos sets $V_1, V_2$ ambos induzcan regular factoriza por el solapamiento $|V_1 \cap V_2|$ — esto sólo vale en grafos con aristas independientes.

## 8. Reformulación afinada de Candidato 1

> **Versión adversarial determinística de KSW**: correr el segundo momento en C-Ramsey graphs **deterministas**, sin la independencia de aristas, usando la estructura "random-like" que KSSS prueba (anti-concentración escalar, dicotomía de buckets).

**Bridge propuesto**: KSSS Lemma 4.12 (caso aditivamente estructurado) + KSW second moment dentro de buckets

1. G C-Ramsey, additively estructurado → buckets $B_i$ con $|B_i| \approx n/K$, $\deg_G(v)$ casi constante en $B_i$
2. Por Lemma 4.4 (richness), $\deg_{G[B_i]}(v)$ casi constante para $v \in B_i$
3. Es decir, $G[B_i]$ es "aproximadamente regular"
4. Si vale un counting lemma análogo a KSW para grafos casi-regulares pseudoaleatorios, $F(G[B_i]) \geq \Omega(|B_i|^{2/3}) \geq \Omega(n^{2/3})$
5. $F(G) \geq F(G[B_i]) \geq \Omega(n^{2/3})$ — mucho más fuerte que el $\omega(\log n)$ que pide #82

**Caso aditivamente no estructurado** (RLCD grande): se trata por separado, posiblemente vía CLT y argumento más estándar.

## 9. El problema técnico real

"Aproximadamente regular" no implica "tiene muchos subgrafos regulares". Contraejemplo: degrees todos $d \pm 1$, mitad $+1$ mitad $-1$.

**Lo que falta**: un **counting lemma para subgrafos regulares inducidos en grafos pseudoaleatorios densos casi-regulares**. Estilo Conlon-Fox-Zhao para counts H-free, pero adaptado a regulares.

Status: no encontrado en literatura tras búsqueda inicial. Si no existe, hay espacio genuino. Si existe y falló, importa saber por qué.

## 10. Status afinado

| Aspecto | Estado |
|---|---|
| Formulación precisa | Clara: bridging KSSS dichotomy + KSW second moment |
| Precedente directo | KSW 2008 (caso random). Adversarial: no encontrado |
| Camino concreto | Counting lemma para regulares en pseudorandom denso |
| Riesgo | Counting lemma puede no existir (Conlon-Fox-Zhao requiere jumbledness) |
| Costo evaluación seria | Medio: experimento numérico verificable + literatura específica |

## 11. AKS 2008 cierra el caso (hallazgo decisivo, 2026-05-02)

**Alon-Krivelevich-Sudakov 2008** ("Large Nearly Regular Induced Subgraphs", SIAM J. Discrete Math. 22) ya formalizó la idea de **near-regular** vía la función $f(n, c)$:

$$f(G, c) := \max\{|U| : G[U] \text{ es } c\text{-nearly regular}\},\quad f(n, c) := \min_G f(G, c)$$

donde $c$-nearly regular significa $\Delta \leq c \cdot \delta$.

**Sus tres bounds**:

| Régimen | Bound |
|---|---|
| $c > 2.1$ fijo (loose) | $n^{1 - O(1/c)} \leq f(n,c) \leq O(cn/\log n)$ |
| $c = 1+\epsilon$ chico | $f(n,c) \geq n^{\Omega(\epsilon^2/\log(1/\epsilon))}$ |
| $c = 1$ (exacto) | $\Omega(\log n) \leq f(n,1) \leq O(n^{1/2} \log^{3/4} n)$ |

Y escriben textualmente: *"We are unable to prove or disprove this conjecture [F(n)/log n → ∞] and can only obtain several bounds"*.

## 12. El cálculo que descarta Candidato 1

El argumento "near-regular + integralidad ⟹ regular exacto" pide $(c-1) \cdot \delta < 1$, es decir $\epsilon < 1/\delta$ donde $\delta$ es el min-degree del subgrafo near-regular.

Para subgrafos densos típicos ($\delta \approx m$ donde $m = |U|$), sustituyendo $\epsilon = 1/m$ en AKS (ii):

$$m \geq n^{(1/m)^2 / \log m}$$
$$\log m \geq \frac{\log n}{m^2 \log m}$$
$$m^2 (\log m)^2 \geq \log n$$
$$m \gtrsim \sqrt{\log n} / \log m$$

**Esto es PEOR que el trivial Ramsey** $\Omega(\log n)$.

Cuando $\epsilon$ se achica para forzar igualdad por integralidad, el bound polinomial AKS (ii) colapsa hasta sub-trivial. **El gap near→exact (= exactamente #82) no se puentea por integralidad simple**.

## 13. Veredicto: DESCARTAR

| Aspecto | Estado |
|---|---|
| Idea base | Variance/integralidad: refinar near-regular → regular exacto |
| Precedente | KSW 2008 (random) ✓, AKS 2008 (near-regular det.) ✓ |
| **Obstáculo estructural** | **AKS ya optimizó near-regular. Forzar exacto via $\epsilon \to 1/d$ destruye el bound polinomial. No hay margen entre AKS y trivial Ramsey.** |
| Veredicto | **Descartado** con razón estructural identificada |

**Consistencia**: si Candidato 1 funcionara, AKS 2008 lo habrían recorrido (ellos formalizaron $f(n, c)$). Que escriban explícitamente "we are unable to prove or disprove" indica que la integralidad ya fue considerada implícitamente y descartada.

## 14. Lo SÍ útil (a pesar del descarte)

1. **AKS bound (ii)** $f(n, 1+\epsilon) \geq n^{\Omega(\epsilon^2/\log(1/\epsilon))}$ es información nueva sobre #82 que no estaba documentada en nuestro `DOCUMENTO_MAESTRO.md`. Agregar.

2. **El gap "near→exact" es estructuralmente real** — pista importante para Candidatos 2 y 3: cualquier herramienta que intente pasar de "casi" a "exacto" por argumento simple va a fallar por la misma razón. Las opciones que quedan deben **evitar el paso near→exact** y atacar exact directamente.

3. **Atribución correcta en refs**: AKS 2008 no es solo "el upper bound paper" — también son los lower bounds para near-regular. Corregir en MAESTRO.

---

*Veredicto cerrado 2026-05-02. Razón estructural: el gap entre $f(n, 1+\epsilon)$ polinomial y $f(n, 1)$ trivial es exactamente #82, y la integralidad simple no lo puentea.*
