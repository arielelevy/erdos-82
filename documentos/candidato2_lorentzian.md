# Candidato 2 — Polinomio enumerador + Lorentzian polynomials

**Estado**: formulación inicial, 2026-05-02. Tras descartar Candidato 1 con razón estructural (gap near→exact insalvable por integralidad), arranco Candidato 2.

---

## 1. Lección heredada de Candidato 1

El descarte de Cand 1 (AKS 2008 + integralidad) reveló: **cualquier herramienta que intente pasar de "casi regular" a "regular exacto" por argumento simple falla**. La gap near→exact es exactamente #82.

Esto **filtra el espacio de candidatos**: Cand 2 (y Cand 3) deben **atacar regular exacto directamente**, sin pasar por near-regular como paso intermedio.

## 2. Idea base de Candidato 2

Estudiar la **geometría algebraica** del polinomio que enumera subgrafos regulares inducidos:

$$R_G(z) := \sum_{k=0}^{n} R_G(k)\, z^k$$

donde $R_G(k) = \#\{S \subseteq V(G) : |S| = k,\ G[S] \text{ es regular}\}$.

**Pregunta central**: ¿el coeficiente sequence $(R_G(k))_{k=0}^n$ tiene estructura algebraica (log-concavidad, ultra-log-concavidad, M-convexidad) que fuerce $R_G(k) > 0$ para $k > \log n$?

## 3. Por qué Lorentzian polynomials

Brändén-Huh 2020 (Annals) introdujeron **Lorentzian polynomials** — generalizan log-concavidad estricta a polinomios homogéneos en varias variables. Para $f \in \mathbb{R}_{\geq 0}[x_1, \dots, x_n]$ homogéneo de grado $d$, $f$ es Lorentzian si:
- Todos sus coeficientes son no-negativos
- El soporte (índices con coef no-cero) es M-convexo (matroid-like)
- Para toda dirección, ciertas condiciones de Hessian negativa-definida se cumplen

**Consecuencia estrella**: si $f$ es Lorentzian, entonces sus coeficientes son **ultra-log-concavos**. Para sequences combinatorios típicos (matroid bases, permanente, etc.), esto resuelve conjeturas abiertas de décadas.

**Si $R_G(z)$ fuera Lorentzian o similar**, tendríamos:
$$R_G(k)^2 \geq \left(1 + \frac{1}{k}\right)\left(1 + \frac{1}{n-k}\right) R_G(k-1) R_G(k+1)$$

Esto implica que el soporte de $R_G$ es un intervalo. Como $R_G(0), R_G(1), R_G(2) > 0$ trivialmente para todo grafo (singletons y pares son siempre regulares), entonces $R_G(k) > 0$ para todo $k$ hasta el máximo $F(G)$ — **lo cual no resuelve #82** porque sólo dice que el soporte es interval, no acota su tamaño.

## 4. Reformulación más fina

La log-concavidad / Lorentzianidad por sí sola **no acota $F(G)$ por abajo** — sólo da estructura al soporte.

Lo que necesitaríamos es una **versión cuantitativa**: bound del tipo
$$R_G(k) \geq \phi(k, G)$$
donde $\phi$ es función explícita que crece con propiedades de G y fuerza $R_G(k) > 0$ para $k$ grande.

Las técnicas de Brändén-Huh-Anari-Liu-Oveis-Gharan dan log-concavidad pero **no bounds inferiores cuantitativos** sobre coeficientes individuales.

## 5. Posibles ataques

### 5.1. Vía polinomio de matroides extendido

Si $(R_G(k))$ se puede ver como sequence de bases de algún matroide asociado a $G$, **automáticamente es Lorentzian** (Brändén-Huh). El obstáculo: regular induced subgraphs **no forman un matroide en general**. Los axiomas de exchange fallan: si $G[S]$ es regular y $G[T]$ es regular, no es cierto en general que $G[S \triangle \{v\}]$ sea regular para algún $v \in T \setminus S$.

**Verdict**: probablemente NO se puede ver como matroide directamente.

### 5.2. Vía "twin" polynomial / variante con ponderación

Considerar polinomio modificado:
$$\tilde R_G(z, w) := \sum_S z^{|S|} w^{\text{Var}(\deg_{G[S]})}$$
donde $\text{Var}$ es la varianza de degrees. Entonces $R_G(k)$ se recupera evaluando $w^0$. Tal vez $\tilde R_G$ tenga propiedades de log-concavidad que se reflejen en bounds cuantitativos.

**Status**: especulativo, no obvio que ayude.

### 5.3. Vía Newton polytope y soporte

El soporte de un polinomio Lorentzian es M-convexo. Si pudiéramos identificar un polinomio relacionado con $R_G$ cuyo Newton polytope tenga propiedades específicas (e.g., contiene puntos arriba de $\log n$), eso daría existencia de subgrafos regulares en ese tamaño.

**Status**: speculativo, requiere construir el polinomio adecuado.

### 5.4. Vía Lorentzian + AKS-near-regular como input

Cand 1 falló porque integralidad sobre AKS pierde demasiado. Pero AKS da **muchos** subgrafos near-regular. Tal vez la **distribución** de near-regular subgraphs (no su existencia individual) tiene propiedades log-concavas que combinadas con bounds cuantitativos dan exact-regular.

**Status**: especulativo.

## 6. El test crítico: ¿es $\mathcal{R}(G)$ matroide o complejo simplicial? (NO)

El framework Brändén-Huh / Lorentzian polynomials **requiere que el sequence sea de bases (o caras) de un matroide**, o equivalentemente que el soporte sea **M-convexo**. Esto a su vez requiere típicamente que los soportes formen un **complejo simplicial** (cerrado bajo subsets).

**Test**: ¿es $\mathcal{R}(G) := \{S \subseteq V : G[S] \text{ regular}\}$ cerrado bajo subsets?

**Contraejemplo trivial**: $G = $ dos aristas disjuntas $\{ab, cd\}$, $V = \{a,b,c,d\}$. $G[V]$ es 1-regular (matching perfecto), está en $\mathcal{R}$. Tomar $T = \{a, b, c\}$. Entonces $G[T]$ tiene degree sequence $(1, 1, 0)$: **NO es regular**, $T \notin \mathcal{R}$.

Por lo tanto $\mathcal{R}(G)$ **no es un complejo simplicial**. No es un matroide. **La maquinaria Lorentzian no aplica directamente.**

Búsqueda en literatura confirma: **no existe paper aplicando Brändén-Huh ni Lorentzian polynomials a regular induced subgraphs**. Las aplicaciones canónicas son: matroid bases (Mason's conjecture), characteristic polynomial of matroids (Heron-Rota-Welsh), independent sets, polytope volumes — ninguna captura regularidad inducida.

## 7. Tampoco aplica vía complejos / polinomios alternativos

Variantes consideradas que también fallan:

- **$d$-regular complex** (fija el degree $d$): mismo problema, subsets no son $d$-regulares.
- **Tutte / matching / chromatic polynomials**: ninguno trackea uniformidad de degrees.
- **Independence polynomial**: log-concavidad probada, pero $\alpha(G) \leq F(G)$ es trivial; no acota F arriba del trivial.
- **Permanent / determinant of principal submatrices**: relevantes para regular bipartite, pero no para induced regular general.

## 8. Veredicto Candidato 2: DESCARTAR

| Aspecto | Estado |
|---|---|
| Idea base | Geometría algebraica + Lorentzian polynomials sobre $R_G(z)$ |
| Precedente | Brändén-Huh 2020 (matroides) ✓ |
| **Obstáculo estructural** | **$\mathcal{R}(G)$ no es matroide ni complejo simplicial. Subsets de regular no son regular. La maquinaria requiere esta clausura.** |
| Veredicto | **Descartado** con razón estructural identificada |

**Distinción con Cand 1**:
- Cand 1 falló por **gap cuantitativo** (near→exact pierde demasiado vía integralidad)
- Cand 2 falla por **falta de estructura algebraica subyacente** (regulares no son matroide)

Ambas razones son estructuralmente identificables y siguen el patrón: las herramientas modernas requieren propiedades que la regularidad inducida **no satisface**.

## 9. Lo SÍ útil del descarte

1. **Confirmación del patrón**: la regularidad inducida es un objeto estructuralmente "raro" — no es matroide, no se cierra bajo subsets, no factoriza, no admite estructura algebraica estándar. Esta rareza es probablemente **la razón fundamental** por la cual #82 lleva 70 años abierto.

2. **Filtro para Cand 3** (entropía): la entropía no requiere estructura matroidal. Pero sí requiere típicamente alguna independencia o estructura producto. Hay que verificar si la regularidad inducida la admite.

3. **Pista positiva para Carril A computacional**: si el objeto no admite estructura algebraica, **la búsqueda generativa (FunSearch)** es la dirección natural — no se basa en estructura, busca por evaluación directa.

---

*Veredicto cerrado 2026-05-02. Razón estructural: $\mathcal{R}(G)$ no es matroide ni complejo simplicial; subsets de regular no son regular en general. Brändén-Huh-Anari maquinaria no aplica. No hay polinomio natural identificado que capture $F(G)$ cuantitativamente.*
