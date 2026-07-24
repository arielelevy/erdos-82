# Dirección 3 — Malliaris-Shelah (lógica matemática / teoría de modelos)

**Estado**: evaluación 2026-05-02. Descartada con razón estructural identificada.

---

## 1. Lo que prueba Malliaris-Shelah 2014 (Trans. AMS 366)

**Theorem 5.18** (verbatim, simplificado):

> Sea $G$ un grafo finito con la **non-$k_*$-order property** (cota uniforme finita sobre el tamaño del sub-half-graph inducido). Para todo $\epsilon > 0$ existe $m = m(\epsilon)$ tal que para todo $A \subseteq G$ suficientemente grande, hay una partición de $A$ en $\leq m$ piezas, donde:
> 1. Las piezas son equitables ($||A_i| - |A_j|| \leq 1$)
> 2. **TODOS los pares $(A_i, A_j)$ son $(\epsilon, \epsilon)$-uniformes** (no hay "pares irregulares")
> 3. Todas las piezas son $\epsilon$-excellent (condición de indivisibilidad)
> 4. Si $\epsilon < 1/(2k_{**})$, entonces $m \leq (3+\epsilon)(8/\epsilon)^{k_{**}}$

**Mejora cuantitativa**: bound $m$ es **exponencial en $1/\epsilon$**, vs Szemerédi clásico que da **torre de exponenciales** (necesario por Gowers).

## 2. La hipótesis: non-k-order / stability

**Half-graph**: bipartito con vértices $\{a_1, \dots, a_n\} \cup \{b_1, \dots, b_n\}$, aristas $a_i \sim b_j$ iff $i < j$. Codifica un orden lineal.

**k-order property**: $G$ contiene un sub-half-graph inducido de tamaño $2k$.

**Non-k-order / k-stable**: $G$ NO contiene half-graphs grandes — i.e., todo sub-half-graph inducido tiene tamaño acotado.

Por **unstable formula theorem (Shelah 1978)**: una teoría es estable iff no tiene la order property. La estabilidad es estructuralmente fundamental en model theory.

## 3. Por qué Malliaris-Shelah NO aplica a #82

**Observación clave del paper** (página 2):
> "in a graph with the non-k-order property the density between sufficiently large ε-regular pairs will be near 0 or 1 to avoid the possible extraction of half-graphs"

Es decir: los grafos estables tienen **densidades bipartitas concentradas en 0 o 1**. NO admiten densidades intermedias en bloques grandes.

**Pero los grafos extremales de #82 son lo opuesto**:

- **C-Ramsey graphs** (Erdős-Szemerédi Theorem 4.1, citado en KSSS): edge density acotada lejos de 0 y 1, $\epsilon_C \leq d(G) \leq 1 - \epsilon_C$.
- **Bollobás-AKS extremal**: densidad intermedia por construcción, modelo random heterogéneo.
- **G(n, 1/2)**: densidad exactamente 1/2.

Estos grafos **contienen half-graphs inducidos arbitrariamente grandes**: por argumento probabilístico simple, $G(n, 1/2)$ contiene un half-graph de tamaño $\Theta(\log n)$ w.h.p. **NO son stable para ningún $k$ fijo**.

**Conclusión**: la hipótesis de Malliaris-Shelah falla en el régimen difícil de #82.

## 4. El segundo problema: aún si aplicara

Aún suponiendo que se identificara una sub-clase de C-Ramsey graphs que sea $k$-stable (improbable), el **output** de Malliaris-Shelah es una **partición de regularidad** con buenos constantes — no un subgrafo regular inducido.

La conexión entre regularidad-partición y subgrafo regular inducido es **indirecta y no provee lower bound directo sobre $F(G)$**:
- Regularidad-partición habla de **densidades de aristas entre piezas**
- $F(G)$ requiere existencia de $S$ con **degrees iguales en $G[S]$**

No hay deducción estándar entre los dos objetos.

## 5. Veredicto Dirección 3: DESCARTAR

| Aspecto | Estado |
|---|---|
| Idea base | Regularidad mejorada (model-theoretic) en grafos estables |
| Precedente | Malliaris-Shelah 2014 ✓ |
| **Obstáculo estructural 1** | **Hipótesis (non-k-order / stable) NO se cumple en C-Ramsey graphs ni en Bollobás-AKS — son random-like, contienen half-graphs grandes** |
| **Obstáculo estructural 2** | **Aún si aplicara, regularidad-partición ≠ subgrafo regular inducido. Output no traslada a F(G)** |
| Veredicto | **Descartado** con razón estructural identificada |

**Patrón estructural confirmado**: Malliaris-Shelah requiere una propiedad (estabilidad / no-half-graph) que es **opuesta** a la random-likeness de los grafos extremales de #82. Las herramientas que mejoran sobre Szemerédi via stability NO ven los grafos relevantes para #82.

## 6. Lo SÍ útil (a pesar del descarte)

1. **Confirmación adicional del patrón**: Malliaris-Shelah es la 8va herramienta moderna que falla en #82, y la razón estructural sigue el mismo patrón ("herramienta requiere propiedad que extremal no tiene"). Refuerza que el toolkit moderno completo no muerde.

2. **Información estructural sobre #82 extremal graphs**: tienen la $k$-order property para $k$ creciente — tienen half-graphs grandes inducidos. No son stable.

3. **Contraste con KSSS**: KSSS opera en C-Ramsey (random-like) y eso lo pone "en territorio" de #82 (aunque pointed wrong-way). Malliaris-Shelah opera en stable graphs (anti-random-like) y eso lo saca completamente del territorio.

---

*Veredicto cerrado 2026-05-02. Razón estructural: extremal graphs de #82 son random-like, contienen half-graphs grandes inducidos, no satisfacen la non-k-order property que Malliaris-Shelah requiere. Además el output (regularidad-partición) no traduce a F(G) lower bound.*
