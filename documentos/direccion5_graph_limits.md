# Dirección 5 — Graph limits / Geometría algebraica

**Estado**: evaluación 2026-05-02. Descartada con razón estructural identificada.

---

## 1. La idea

En el límite $n \to \infty$, secuencias de grafos densos convergen a **graphons**: funciones simétricas medibles $W: [0,1]^2 \to [0,1]$ (Lovász-Szegedy 2006). $F(G)$ extiende a un funcional $F(W)$ en este espacio.

**Hipótesis**: el funcional $F$ tiene propiedades analíticas (continuidad, semi-continuidad, convexidad) que permitan herramientas de optimización en espacios funcionales.

## 2. Búsqueda de literatura

**Encontrado relevante**: Lovász-Szegedy 2010 ("Regularity partitions and the topology of graphons", arXiv:1002.4377) — graphons con sub-bigraph inducido excluido tienen métrica compacta, dimensión de packing finita y regularity partitions polinomial.

**No encontrado**: extensión específica de $F$ (existencia de subset regular inducido) a graphons. **0 papers** en esa dirección.

## 3. Razones estructurales del descarte

**Problema 1: $F$ no extiende naturalmente a graphons**

$F(G)$ es entero, definido para grafos finitos. Para extender a graphons:
- "Subset regular": $U \subseteq [0,1]$ con $\deg_W(x|U) := \int_U W(x, y)\, dy$ constante en $U$
- $F(W) := \sup\{\mu(U) : \deg_W(\cdot | U) \text{ constante en } U\}$

**Problema fundamental**: para casi todo graphon "interesante", la condición $\deg_W(x|U) = c$ para todo $x \in U$ es una **ecuación funcional**. Genéricamente, soluciones $U$ existen vía teorema del valor intermedio o por construcción explícita.

**Caso ejemplo**: $W(x, y) = x \cdot y$ (graphon multiplicativo, modelo Bollobás-AKS continuo). Para $U = [a, b]$ fijo, $\deg_W(x|U) = x \cdot \int_a^b y\, dy = x(b^2-a^2)/2$, **lineal en $x$**, no constante. Para que sea constante en $U$, hay que forzar — solo se logra en intervalos donde $x$ es constante (puntos), o tomar $U$ medida cero.

Es decir: **en el continuo, $F$ extendido tiene comportamiento muy distinto al discreto**. La condición de regularidad puede ser trivialmente satisfecha (medida cero) o trivialmente imposible.

**Problema 2: la traducción discreto ↔ continuo pierde información**

Aún definiendo $F$ apropiadamente en graphons, traducir bounds del continuo al discreto requiere argumentos de **concentración de medida** o **sampling** que típicamente pierden factores de $n$ o $\log n$. Para #82, donde necesitamos solo $\omega(\log n)$, esos factores son fatales.

**Problema 3: graphons capturan grafos densos**

La teoría de Lovász-Szegedy es para grafos **densos** ($\Omega(n^2)$ aristas). Los grafos extremales de #82 (Bollobás-AKS) tienen densidad media — están en el régimen graphon. Pero la teoría de graphons fundamentalmente trata propiedades de **densidades de subgrafos** (homomorphism counts), no propiedades de existencia de subsets con estructura específica.

**Conexión con D4 (TDA)**: ambas direcciones intentan traducir un objeto combinatorial discreto ($F(G)$) a un setting analítico (topológico o funcional). Ambas fallan por la misma razón: $F$ es **discreta y existencial**, no se traduce naturalmente.

## 4. Veredicto Dirección 5: DESCARTAR

| Aspecto | Estado |
|---|---|
| Idea base | Extender $F$ a funcional en graphon space |
| Precedente | Graph limits para subgraph density ✓; para $F$ ✗ |
| **Obstáculo estructural** | **$F$ es entero/existencial; graphons capturan densidades. La extensión natural es trivial o no traduce. Pérdida en el round-trip discreto↔continuo es fatal.** |
| Veredicto | **Descartado** con razón estructural identificada |

---

*Veredicto cerrado 2026-05-02. Razón estructural: $F(G)$ es discreto-existencial, graphons miden densidades de subgrafos; no hay extensión natural de $F$ que preserve la información combinatorial.*
