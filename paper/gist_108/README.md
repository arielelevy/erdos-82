# Certified values of `F` for type-based random graphs, and the parameter-free prediction

Companion data and code for *The lower-bound problem for regular induced subgraphs of
type-based random graphs* (A. E. Levy,
[arXiv:2608.08169](https://arxiv.org/abs/2608.08169), v2, math.CO / math.PR).
Everything here is **self-contained and independently re-verifiable**: the graphs are
stored explicitly, so nothing depends on reproducing a random-number stream.

## Background: the problem of Erdős, Fajtlowicz and Staton

For a graph `G`, `F(G)` is the largest order of a regular **induced** subgraph, and
`f(n) = min{F(G) : |V(G)| = n}`. Erdős–Fajtlowicz–Staton (~1980) asked whether
`f(n)/log n → ∞` — [problem #82 at erdosproblems.com](https://www.erdosproblems.com/82).
Ramsey-type lower bounds are logarithmic (currently `f(n) ≥ 0.519…·log₂ n` via
Campos–Griffiths–Morris–Sahasrabudhe and Gupta–Ndiaye–Norin–Wei); every improvement of the
**upper** bound has come from a type-based random model: Bollobás `n^{1/2+o(1)}`,
Alon–Krivelevich–Sudakov `O(√n log^{3/4} n)`
([arXiv:0710.2106](https://arxiv.org/abs/0710.2106)), and Dyson–McKay
([arXiv:2604.08215](https://arxiv.org/abs/2604.08215)), whose v3 proves
`f(n) ≤ (√(2e)+o(1))·√n`.

## What the paper states (v2 — labels matter)

| | statement | status |
|---|---|---|
| Upper bound | `f(n) ≤ (√(2e)+o(1))·√n` | **theorem of Dyson–McKay** (arXiv:2604.08215, v3), cited |
| Conjecture | **every** model of the family satisfies `F(G) ≥ (√(2e)−o(1))·√n` a.a.s. — so `√(2e)` is optimal for the family | conjecture |
| Conditional theorem | `F(G) ≥ n^{1/2−ε}` a.a.s. | proved **conditionally** on two explicit hypotheses: an inhomogeneous local-limit lower bound (LLT) and a correlation estimate at sublinear overlaps (COR); the complementary overlap range is handled with no correlation input |

(v1 of the paper claimed the first two rows as its own theorems; a detailed critique by
Dyson and McKay showed the proofs were not valid, and v2 relabels everything accordingly.)

The mechanism: at the scale that dominates the integral (`s² = Θ(1)`) the relevant curvature
is the **local** one, `1/(2λ(1−λ))`, not the uniform one; it enters through the exact
quadratic form integrated by determinant. That first-moment computation and the logistic
model of Dyson–McKay v3 identify the **same constant by independent routes** — that
agreement motivates the conjecture, and this dataset is its experimental control.

## What is being tested

For `G` a graph, `F(G)` is the largest order of a **regular induced** subgraph. The type-based
model `G(m, h)`: types `a_i` iid uniform on `[½−h, ½+h]`, edge `ij` present with probability
`(a_i + a_j)/2`. `h = 0` is `G(m, ½)`; large `h` is the Dyson–McKay regime.

The mechanism behind the matching lower bound predicts, with **no free parameter**,

```
F(m, h)  ≍  min( m^{2/3},  sqrt(m/h) ),        the two branches crossing at h = m^{-1/3}
```

the first branch being entropy-limited (Krivelevich–Sudakov–Wormald) and the second
drift-limited. The test is whether the ratio `F / prediction` stays flat **across the change of
binding branch** — which is what a correct parameter-free prediction must do, and what a fitted
one need not.

## Files

| file | contents |
|---|---|
| `transicion_heterogeneidad.json` | one record per measurement: `m`, `h`, sample index, `F`, whether `F` is **certified**, the witness degree, the prediction, the ratio, the induced-degree spread, seconds, and **`grafo_hex`** — the graph itself (bit `k` of the integer is the `k`-th pair `(i<j)` in row-major order) |
| `transicion_heterogeneidad.py` | generator: builds the grid and decides `F` with CP-SAT |
| `verificar_108.py` | **independent verifier**: rebuilds each graph from `grafo_hex` and re-decides `F` in both directions |
| `exact_F_cpsat.py` | the exact-`F` routine (OR-Tools CP-SAT), validated 10/10 against Gurobi and HiGHS |
| `verificar_determinante.py` | the determinant consistency check of the paper's Section 3 (geometric means of `q_i/I` for random regular graphs) |
| `figura_transicion.py` | regenerates the paper's figure and LaTeX table from the JSON |
| `datos_grilla.json` | **superseded** (v1 of the paper): 155 measured points of which 106 certified, on a wider grid; kept for provenance. The current, complete dataset is `transicion_heterogeneidad.json` (108/108 certified) |

## Dataset status — 2026-08-13: **ALL 108 points certified**

Every one of the 108 records now has `certificado: true`: existence of the witness at
`k = F` (hand-checked by popcount) **and** proved infeasibility at `k = F+1` for **every**
degree `d`. The last four points (all `m = 48`, near-regular — the ILP worst case) required
a change of recipe: running them **one at a time with all CP-SAT workers** (portfolio
search shares clauses; UNSAT parallelizes far better than folklore suggests). Each fell in
43–150 minutes after having resisted 22.5 h under the naive 4-in-parallel configuration.

## How `F` is decided, and what "certified" means

`F` is not obtained by maximising. The question asked of the solver is the threshold form
*"is there an induced `d`-regular subgraph of order at least `k`?"* (`Σx ≥ k`, with
`x_v = 1 ⟹ Σ_{u∼v} x_u = d` as an enforced constraint). Then:

- a returned witness is **verified by hand** (all induced degrees equal, by popcount) and gives
  a proved **lower** bound;
- `INFEASIBLE` for **every** degree `d` at `k = F+1` gives a proved **upper** bound;
- a **timeout proves nothing** and is reported as undecided — such points are excluded from the
  comparison rather than read as "no such set exists".

A record is `certificado: true` only when both directions closed. This asymmetry matters: a
weak lower bound looks exactly like a small `F`, and at larger `m` the weakness grows, so a
saturated search imitates a decay. (In this project that artefact was diagnosed three times.)

## Reproducing

```bash
pip install ortools

# verify the published values from the stored graphs (recommended)
python verificar_108.py transicion_heterogeneidad.json --ilp-time 120

# or regenerate the grid from scratch (deterministic given the seed)
python transicion_heterogeneidad.py --ms 28,32,36,40,44,48 \
    --hs 0,0.05,0.12,0.20,0.30,0.40 --muestras 3 --seed 82 \
    --ilp-time 90 --presupuesto 600 --workers 14
```

The verifier re-derives a witness at `k = F`, checks it without the solver, and re-proves
infeasibility at `k = F+1` for every degree. It prints `OK` per point only when both hold.

## Note on provenance

The dataset behind the figure and table of the paper was regenerated with the script and seed
above; the graphs are now stored in the JSON so that the values can be checked without
re-running any random generator. The regenerated grid reproduces the reported behaviour — the
ratio stays flat across the crossover — with cell means differing from the published table by
about `1/prediction ≈ 0.1`, which is the granularity of an integer-valued `F` over three
samples per cell.

## AI assistance

The analysis and the numerical work were developed with substantial assistance from Claude
(Anthropic). Every derivation was checked by hand and against exact computation; the point of
publishing the graphs and the verifier is that no step here needs to be taken on trust.
