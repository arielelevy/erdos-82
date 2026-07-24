# Candidato 3 — Método de entropía para subgrafos regulares

**Estado**: formulación inicial, 2026-05-02. Tras descartar Cand 1 (gap near→exact) y Cand 2 (no matroide), arranco Cand 3.

---

## 1. Lecciones heredadas de Cand 1 y Cand 2

- Cand 1 falló por gap cuantitativo near→exact (AKS 2008 ya optimizó near-regular; integralidad pierde demasiado)
- Cand 2 falló por falta de estructura algebraica ($\mathcal{R}(G)$ no es matroide ni complejo simplicial)

**Filtros que esto impone a Cand 3**:
- No puede pasar por near-regular intermedio (gap insalvable)
- No puede asumir clausura bajo subsets ni estructura matroidal
- Tiene que atacar regular exacto **directamente**

## 2. Idea base

Aplicar el **método de entropía** (Friedgut, Kahn, Madiman-Tetali, Shearer) al conteo de subgrafos regulares inducidos.

**Esquema general del método de entropía**:
- Hay un objeto combinatorio $\mathcal{X}$ a enumerar
- Se define una variable aleatoria $X$ uniforme sobre $\mathcal{X}$
- Por sub-aditividad de entropía (Shearer's lemma o Han's inequality), $H(X)$ se descompone en términos de marginales
- Cota superior sobre marginales ⟹ cota inferior sobre $\log |\mathcal{X}|$

**Aplicaciones canónicas**:
- Loomis-Whitney (cota sobre volúmenes vía proyecciones)
- Brégman-Schrijver (permanente de matrices 0-1)
- Saxton-Thomason container method (cota sobre conjuntos H-free)
- Conlon-Fox-Sudakov (subgrafos en grafos pseudoaleatorios)

## 3. Formulación para #82

**Pregunta**: ¿se puede acotar por abajo $|R_G|$ donde $R_G = \{S \subseteq V : G[S] \text{ regular}\}$, en función de propiedades de G, vía entropía?

Si $|R_G^{\geq k}| := |\{S \in R_G : |S| \geq k\}| \geq 1$ para algún $k > \log n$, entonces $F(G) \geq k$ y refutamos la cota trivial.

**Random object propuesto**: $X = (S, d) \in \binom{V}{k} \times \mathbb{Z}_{\geq 0}$ tal que $G[S]$ es $d$-regular. Random uniforme sobre el dominio de pares válidos.

$$H(X) = H(S, d) \leq \log |\{(S, d) : G[S] \text{ es } d\text{-regular}, |S| = k\}|$$

Por Shearer-style: $H(X) \geq$ suma de marginales $H(X_i | X_{<i})$ apropiados.

**El problema técnico**: la constraint "$G[S]$ es $d$-regular" acopla $|S|$ ecuaciones lineales sobre $\binom{|S|}{2}$ variables de aristas. **No factoriza**, **no es local**.

## 4. El obstáculo estructural

El método de entropía funciona cuando las constraints **factorizan** (o se descomponen submodulareme):
- En containers: constraints son locales (vértices con muchos vecinos en un set)
- En Brégman: cada fila es independiente
- En Loomis-Whitney: proyecciones a hyperplanes coordinados

Para regular induced subgraph: la constraint "todos los vértices tienen mismo degree" es **global, no local, no submodular**. Específicamente:

- Conocer "v tiene degree $d$ en G[S]" no se descompone en bits independientes — depende de TODOS los vecinos de $v$ que están en $S$
- Las constraints sobre distintos vértices se acoplan vía aristas compartidas
- La función "G[S] es regular" es booleana global de las indicadoras de aristas en G[S]

**Esto es estructuralmente análogo a por qué containers fue descartado**: containers maneja restricciones locales, regularidad es global existencial.

## 5. Veredicto preliminar (antes de literatura)

Riesgo alto de descarte por la **misma razón estructural** que descartó containers: la propiedad "regular" es global y no se factoriza para Shearer/sub-aditividad.

**A favor del descarte**:
- Containers (Saxton-Thomason) usa entropía en su prueba — descartado por estructura local
- Madiman-Tetali necesita típicamente factorización
- Brégman-style requiere row-independence

**A favor de explorar más**:
- Hay variantes recientes del método de entropía (e.g., **partition information**, Madiman-Marcus-Tetali) que admiten estructura más general
- **Han's inequality** para entropías condicionales podría dar algo
- Algún encoding del problema podría tener factorización oculta

## 6. Búsqueda de literatura — resultado

**No hay aplicación directa del método de entropía a $F(G)$ ni a contar regulares inducidos**. Las aplicaciones canónicas son:

| Aplicación | Referencia | Por qué no transfiere a #82 |
|---|---|---|
| Brégman (permanente) | Schrijver 1978 | Requiere row-independence de la matriz; regularidad acopla filas |
| Kruskal-Katona-tipo | Friedgut 2004, Sah-Sawhney 2023 | Constraint de "shadow" es local; regularidad es global |
| Container method | Saxton-Thomason, Balogh-Morris-Samotij | Ya descartado en evaluación previa por mismo motivo: constraints locales |
| Madiman-Tetali submodular | Madiman-Tetali 2010 | Subsume Han/Shearer pero requiere submodularidad; "G[S] regular" no es submodular sobre $V$ |
| Friedgut hypergraph | Friedgut 2004 | Aplica a d-regular graphs en contexto extremal, no a existencia adversarial |

## 7. El obstáculo estructural: la constraint no factoriza

Para que entropía funcione hay que descomponer:
$$H(X) \geq \sum_{i} \frac{1}{r_i} H(X|_{A_i})$$
(Shearer/Han) donde los $A_i$ cubren las coordenadas con multiplicidad $r_i$.

Para "$G[S]$ regular": las constraints "$\deg_{G[S]}(v) = d$ para todo $v$" se acoplan vía aristas compartidas. Específicamente, dos constraints sobre $u, v$ comparten la indicador de la arista $uv$. **No hay cubrimiento independiente** de las aristas de $G[S]$ por las constraints de los vértices.

Equivalentemente: la propiedad "regular" como booleana sobre $\{0,1\}^{\binom{n}{2}}$ (indicadores de aristas) **no es submodular ni supermodular** — es estrictamente más rara.

## 8. Veredicto Candidato 3: DESCARTAR

| Aspecto | Estado |
|---|---|
| Idea base | Entropía sobre $|R_G^{\geq k}|$ vía Shearer/Han/Madiman-Tetali |
| Precedente | Aplicaciones a otros problemas combinatorios ✓ |
| **Obstáculo estructural** | **Constraint "regular" es global, no factoriza, no es submodular sobre aristas. Las herramientas de entropía requieren alguna forma de descomposición que regularidad no admite.** |
| Veredicto | **Descartado** con razón estructural identificada |

**Distinción con Cand 1 y Cand 2**:
- Cand 1: gap cuantitativo (near→exact)
- Cand 2: no es matroide (no clausura bajo subsets)
- Cand 3: **no factoriza** (constraints no admiten descomposición submodular)

Las tres razones son **estructuralmente distintas pero apuntan al mismo hecho**: la regularidad inducida es un objeto inusualmente intratable para las herramientas modernas estándar.

## 9. Síntesis — qué nos dice el patrón triple

Tras descartar 7 herramientas conocidas + 3 candidatos de "matemática nueva" (Cand 1, 2, 3), el patrón estructural es:

> **La regularidad inducida sobre grafos arbitrarios no admite ninguna de las propiedades estándar que las herramientas modernas explotan**:
> - No tiene clausura bajo subsets (no matroide)
> - No factoriza vía aristas (no submodular)
> - No tiene gap cuantitativo accesible vía relajación (near→exact insalvable)
> - No vive en un régimen estructurado (no jumbled, no denso, no H-free)

Esto es **información estructural fuerte** sobre #82. Sugiere que **una solución a #82 requiere herramienta que no opere por descomposición / factorización / relajación**. Eso prácticamente elimina el toolkit estándar de combinatoria moderna.

## 10. Implicaciones para los caminos restantes

**Carril A computacional (FunSearch)** se vuelve la dirección **estructuralmente preferida**:
- No requiere descomposición — opera por evaluación directa
- No requiere estructura — es búsqueda generativa
- Match con el perfil: AI Developer, Python, Azure innerBI confirmado

**Camino restante en matemática**: alguien tiene que inventar herramienta nueva que opere directamente sobre regularidad inducida sin pasar por descomposición. Eso es trabajo de **comunidad matemática especializada** (Kwan, Sudakov, Mubayi, Verstraëte) — no algo que se hace en una sesión.

## 11. Lo SÍ útil del descarte triple

1. **Mapa estructural de #82 mucho más completo**: ahora sabemos POR QUÉ las herramientas existentes y los candidatos naturales fallan. Eso es contribución **negativa pero rigurosa**.

2. **Argumento para escribir nota arXiv expositiva**: "On the structural intractability of induced regular subgraph problems via standard tools" — survey con teoremas conocidos + análisis de por qué cada uno falla. Posible publicación.

3. **Reorientación clara hacia Carril A**: con los 3 candidatos matemáticos descartados con razón, no hay tentación a "una más". El experimento computacional FunSearch es lo que queda.

---

*Veredicto cerrado 2026-05-02. Razón estructural: la constraint "G[S] regular" no factoriza por aristas; el método de entropía requiere descomposición submodular o cubrimiento independiente que no existe.*