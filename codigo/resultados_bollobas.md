# Resultados experimentales: F(G) en el extremal Bollobás-AKS

**Fecha**: 2026-04-29
**Setup**: ILP exacto (CBC vía PuLP) computando set independiente máximo y subsets d-regulares.

## Modelo Bollobás-AKS implementado

Random graph donde la probabilidad de la arista v_i v_j es p_i · p_j con
p_i = 1/4 + i/(2n).

Este es el modelo descrito en Alon-Krivelevich-Sudakov [AKS, sección sobre upper bound F(n) ≤ O(n^{1/2} log^{3/4} n)] tal como aparece en las notas de Doug West.

## Datos

ILP exacto sobre el modelo Bollobás-AKS, seed = 42:

| n | α (= F)| ω | √n · log^{3/4} n | F / AKS upper | F / log n |
|---|---|---|---|---|---|
| 50 | 13 | 5 | 19.7 | 0.66 | 3.32 |
| 100 | 20 | 5 | 31.4 | 0.64 | 4.34 |
| 150 | 21 | 5 | 41.0 | 0.51 | 4.19 |
| 200 | 24 | 5 | 49.4 | 0.49 | 4.53 |

## Observaciones

**Observación 1: F(G) = α(G) en este modelo.**

Para todos los grados d > 0 probados (d ∈ {1, 2, 3, 5, 10, 15, 20, 25, 30, 50}), no se encontró subset d-regular más grande que el set independiente (d=0). Esto significa que en el Bollobás-AKS simple, **el set independiente es el subset regular más grande**. No hay estructura regular oculta más allá del trivial.

**Observación 2: F crece como √n, no √n · log^{3/4} n.**

El ratio F/√n se mantiene en el rango 1.70-2.00, sin tendencia clara. El ratio F/(√n · log^{3/4} n) **decrece** de 0.66 a 0.49. Esto sugiere que **el modelo Bollobás-AKS literal no satura la cota AKS upper bound**.

La cota teórica F(n) ≤ O(n^{1/2} log^{3/4} n) requiere probablemente un análisis más sutil del modelo, o un modelo distinto (variantes de Bollobás-AKS con parámetros distintos).

**Observación 3: F(n)/log n crece.**

Datos consistentes con la conjetura F(n)/log n → ∞:
- n=50: F/log n = 3.32
- n=200: F/log n = 4.53
- Crecimiento ~36% en el rango (factor ×4 en n)

Si F ~ c·√n exactamente, entonces F/log n ~ c·√n/log n → ∞. Con n=10^6 daríamos F/log n ≈ c·√(10^6)/14 ≈ 70c. Plausible.

## Comparación con cotas teóricas

| Cota | Valor n=200 | Realidad observada |
|---|---|---|
| Trivial Ramsey: ½ log n | 2.65 | F = 24 (≫ trivial) |
| Teorema 3 (ω = 5 fijo): (4/e)·n^{1/4} | 5.5 | F = 24 (≫ Teorema 3) |
| AKS upper: √n · log^{3/4} n | 49.4 | F = 24 (≈ ½ AKS) |
| Conjetura: F/log n → ∞ | — | Crece de 3.3 a 4.5 |

## Limitaciones del experimento

1. **Una sola seed por n.** Los datos podrían variar con otras realizaciones del modelo random. Para resultado robusto se necesita media sobre 10+ instancias por n.

2. **ILP probando grados muestreados.** Probé d ∈ {0, 1, 2, 3, 5, 10, 15, 20, 25, 30, 50}, no todos. Es posible (improbable) que para algún d no probado haya subset d-regular más grande.

3. **Time limit en ILP.** Para n=200, el ILP en d=0 tomó 30s y resolvió hasta α=24. Para n más grande necesitaríamos cluster o modelo más eficiente.

4. **El modelo Bollobás-AKS literal puede no ser el extremal verdadero.** La cota AKS upper bound de O(n^{1/2} log^{3/4} n) podría requerir un modelo más sofisticado para ser realizada.

## Implicación: el caso difícil del problema #82

**El Bollobás-AKS simple no es el extremal de F(n).** F en este modelo es ~√n, y α es la única estructura regular grande. Para realmente atacar el problema #82 se necesita estudiar grafos donde:
1. ω(G) crece con n (en este modelo ω ≈ 5 constante)
2. Hay estructura regular no-trivial que NO sea set independiente

Este es exactamente el caso difícil identificado por nuestro Teorema 3: **ω(G) ≥ Ω(log n / log log n)**.

## Próximos experimentos sugeridos

1. **Variar el modelo Bollobás**: probar p_i = a + b·i/n con (a, b) distintos. Encontrar parámetros donde F < α (subsets regulares no-triviales).

2. **Modelos con ω creciente**: random graphs G(n, 1/2) ya tienen ω ≈ 2 log n. Medir F directamente y comparar con KSW que predice F = Θ(n^{2/3}).

3. **Construcciones algebraicas**: grafos de Paley perturbados, Cayley graphs, expanders. Pueden tener estructura regular no-trivial.

4. **n más grande**: con cluster, llegar a n = 500 o 1000. El factor log podría aparecer recién en ese rango.

## Reproducibilidad

Código: `/mnt/user-data/outputs/erdos82_tools/`. Seed 42 reproduce exactamente estos números.

```python
from construcciones_extremales import bollobas_aks_graph
from solver_ilp import f_ilp_for_degree
G = bollobas_aks_graph(200, seed=42)
F = f_ilp_for_degree(G, 0, time_limit=30)  # devuelve 24
```
