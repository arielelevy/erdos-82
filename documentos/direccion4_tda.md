# Dirección 4 — TDA / Homología persistente

**Estado**: evaluación 2026-05-02. Descartada con razón estructural identificada.

---

## 1. La idea

En TDA, un grafo se transforma en complejo simplicial (típicamente el **clique complex**: cliques de tamaño $k$ = símplices de dimensión $k-1$). La homología persistente captura cómo aparecen y desaparecen las "features" topológicas (componentes, ciclos, agujeros) bajo una filtración.

**Hipótesis**: subgrafos regulares inducidos podrían tener firma topológica específica — ciclos en $H_1$, agujeros en $H_2$, etc.

## 2. Búsqueda de literatura

**0 papers** aplicando TDA/persistent homology directamente a $F(G)$ o a subgrafos regulares inducidos. La literatura TDA aplicada a grafos es dominada por:
- Clasificación de grafos vía persistence features (FPH, FSF)
- Reeb networks / Mapper algorithm
- Graph neural networks topológicamente informados

Ninguno de estos provee invariante que controle $F(G)$.

## 3. Razón estructural del descarte

**Problema 1: invariantes topológicas vs combinatorial existence**

Las invariantes TDA cuentan **features topológicas globales**: rangos de $H_0(K), H_1(K), \dots$ del complejo $K$ asociado al grafo. Estas son **propiedades agregadas** (cuántos componentes, cuántos ciclos), no propiedades de **existencia de subset específico**.

$F(G)$ es el tamaño máximo de un subset $S \subseteq V$ con propiedad combinatorial muy específica (degrees iguales en $G[S]$). **No existe traducción natural** entre invariantes topológicas y este tipo de existencia combinatorial.

**Problema 2: el clique complex no captura regularidad**

Para $S$ que induce subgrafo $d$-regular en $G$:
- En el clique complex $K(G)$, $S$ no es necesariamente una face (no hay clique inducido)
- $G[S]$ regular puede tener pocas/ninguna clique grande (e.g., 2-regular = unión de ciclos, sin triángulos)
- La firma topológica de $G[S]$ regular varía mucho según $d$ y la estructura

No hay una invariante topológica de $K(G)$ que cuantifique "max tamaño de regular subset".

**Problema 3: TDA es high-hype, low-rigor para grafos combinatoriales**

Esto fue flag explícito en el MAESTRO original: "TDA es área con mucho hype y poca matemática rigurosa para grafos. Los resultados sólidos son escasos."

## 4. Veredicto Dirección 4: DESCARTAR

| Aspecto | Estado |
|---|---|
| Idea base | Persistent homology del clique complex |
| Precedente | TDA aplicado a clasificación de grafos ✓; a $F(G)$ ✗ |
| **Obstáculo estructural** | **Invariantes topológicas son globales agregadas; $F(G)$ es existencia combinatorial específica. No hay traducción natural.** |
| Veredicto | **Descartado** con razón estructural identificada |

---

*Veredicto cerrado 2026-05-02. Razón estructural: invariantes topológicas (rangos de homología) miden features agregadas; $F(G)$ es una existencia combinatorial discreta. No hay invariante TDA conocida que la controle.*
