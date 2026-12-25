# Erdős Problem #82 — Herramientas computacionales

Cálculo y análisis de F(G), el tamaño máximo de subgrafo regular inducido.

## Definición

Para un grafo G en n vértices, F(G) = max{|S| : G[S] es regular}.
F(n) = min{F(G) : |V(G)| = n}.

**Conjetura Erdős–Fajtlowicz–Staton (1980)**: F(n) / log n → ∞.

**Ya no está abierta:** Howe, Huffman, Kohlmeyer y Kruer dieron en diciembre de 2026 una prueba formal en Lean, sin
artículo ni revisión por pares (ver el [README principal](../README.es.md)). La cota superior de Dyson–McKay es
`F(n) ≤ (√(2e)+o(1))·√n`.

Lo que sigue describe el código de julio de 2026: sus tiempos, tablas y próximos experimentos son de esa fecha, y
la carpeta tiene muchos más archivos que los listados.

## Archivos

- `erdos82_core.py` — Funciones básicas: f_exact_smart (búsqueda exhaustiva), generadores (Paley, Turán, aleatorio), cotas teóricas
- `heuristica_v2.py` — Heurística de búsqueda local (rápida pero no óptima)
- `solver_ilp.py` — ILP; es exacto sólo cuando el solver cierra, sin timeout
- `experimento_final.py` — Experimento completo con tablas

## Uso rápido

```python
from erdos82_core import random_graph
from solver_ilp import f_ilp

G = random_graph(20, 0.5, seed=42)
f = f_ilp(G, time_limit_per_d=10)
print(f"F(G) = {f}")
```

## Escala de tiempo aproximada (laptop estándar)

| n  | Tiempo ILP por grafo |
|----|----------------------|
| 10 | ~0.5s                |
| 15 | ~2s                  |
| 20 | ~5s                  |
| 25 | ~20s                 |
| 30 | ~50s                 |
| 40 | ~5min                |
| 50 | ~30min               |

Para n > 30 conviene usar cluster o limitar grados (`d_range`) para no probar todos.

## Validación: grafos auto-regulares

| Grafo | F esperado | F medido |
|-------|-----------|----------|
| Paley(13) | 13 | 13 ✓ |
| Paley(17) | 17 | 17 ✓ |
| T(12, 3) | 12 | 12 ✓ |
| T(15, 3) | 15 | 15 ✓ |

## Resultados experimentales en G(n, 1/2)

Mediciones con ILP exacto, 3 muestras por n:

| n  | F medio | F/log n | F/√n | F/n^(2/3) |
|----|---------|---------|------|-----------|
| 10 | 6.00    | 2.61    | 1.90 | 1.29      |
| 14 | 7.33    | 2.78    | 1.96 | 1.26      |
| 18 | 8.00    | 2.77    | 1.89 | 1.16      |
| 22 | 10.33   | 3.34    | 2.20 | 1.30      |

**Observaciones**:

1. **F/log n crece** de 2.6 a 3.3 (en este rango). Consistente con la conjetura F(n)/log n → ∞.
2. **F/n^(2/3) ≈ 1.27 estable**. Coherente con Krivelevich–Sudakov–Wormald (2008): F(G(n,1/2)) = Θ(n^{2/3}).
3. `G(n,1/2)` es un benchmark, no un candidato conocido a minimizar `F(G)`.

## Próximos experimentos sugeridos

1. **Construir Bollobás-extremal explícitamente**: heterogeneous random graph que minimice F. Comparar con AKS bound.
2. **n más grande** (50-100) con cluster: ¿F(n) ~ n^{2/3} o más bajo?
3. **Variantes**: F_{mod k} (grados iguales mod k) — Hunter (2025) propone esto como simplificación.
4. **ML/búsqueda**: usar redes neuronales o algoritmos genéticos para descubrir grafos con F bajo.

## Limitaciones

- El ILP no escala más allá de n ≈ 50 sin recursos serios.
- La heurística (heuristica_v2) es ingenua y subestima F significativamente.
- No tenemos prueba — sólo evidencia computacional.

## Dependencias

```
pip install numpy pulp highspy z3-solver
```

(PuLP usa CBC, viene incluido.)
