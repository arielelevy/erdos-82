"""
solver_ilp.py — Cálculo de F(G) usando programación entera lineal (PuLP).

Para cada grado d candidato:
  Variables: x_v ∈ {0,1} para v ∈ V
  Restricción: si x_v = 1 entonces sum_u G[v,u] x_u = d
  (Lin: M(1-x_v) + sum_u G[v,u] x_u >= d, sum_u G[v,u] x_u <= d + M(1-x_v))
  Objetivo: max sum x_v

Devuelve max sobre d del tamaño óptimo.
"""

import numpy as np
import pulp


def _cbc(time_limit):
    """CBC sin limite si time_limit es None."""
    if time_limit is None:
        return pulp.PULP_CBC_CMD(msg=0)
    return pulp.PULP_CBC_CMD(msg=0, timeLimit=time_limit)


def _closed(prob):
    """Optimal/Infeasible reales; prob.status solo no distingue timeout con incumbent."""
    return prob.sol_status in (pulp.LpSolutionOptimal, pulp.LpSolutionInfeasible)


def _regular_witness(G, d, x):
    """Extrae y verifica un incumbent entero; una relajacion nunca se acepta."""
    if any(v.value() is None for v in x):
        return []
    S = [v for v in range(len(x)) if x[v].value() > 0.5]
    if not S:
        return []
    degs = G[np.ix_(S, S)].sum(1)
    return S if np.all(degs == d) else []


def f_ilp_for_degree(G: np.ndarray, d: int, time_limit: float | None = 30.0,
                     lower_bound: int = 0, require_optimal: bool = False) -> int:
    """
    Resuelve max |S| s.t. G[S] es d-regular usando ILP.
    
    Devuelve una cota inferior verificada. Es óptima sólo si require_optimal=True o no hubo
    límite y el solver cerró.
    """
    n = G.shape[0]
    M = n  # Big-M
    
    prob = pulp.LpProblem(f"reg_{d}", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x_{v}", cat='Binary') for v in range(n)]
    
    prob += pulp.lpSum(x)  # objetivo
    
    # Cada vértice v "activo" debe tener exactamente d vecinos activos
    for v in range(n):
        deg_in_S = pulp.lpSum(x[u] for u in range(n) if G[v, u])
        # Si x_v = 1: deg_in_S = d
        # Si x_v = 0: deg_in_S libre
        prob += deg_in_S - d <= M * (1 - x[v])
        prob += d - deg_in_S <= M * (1 - x[v])
    
    # Cota inferior conocida (poda)
    if lower_bound > 0:
        prob += pulp.lpSum(x) >= lower_bound + 1
    
    prob.solve(_cbc(time_limit))
    if require_optimal and not _closed(prob):
        raise RuntimeError(
            "CBC no cerro el grado %d: status=%s, solution=%s" %
            (d, pulp.LpStatus[prob.status], pulp.LpSolution[prob.sol_status]))
    S = _regular_witness(G, d, x)
    return max(len(S), lower_bound)


def f_ilp_for_degree_witness(G: np.ndarray, d: int, time_limit: float | None = 30.0,
                             lower_bound: int = 0, require_optimal: bool = False):
    """
    Como f_ilp_for_degree pero devuelve (tamaño, set_de_vertices) del mayor
    subgrafo d-regular hallado. set_de_vertices=[] si no supera lower_bound.
    """
    n = G.shape[0]
    M = n
    prob = pulp.LpProblem(f"reg_{d}", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x_{v}", cat='Binary') for v in range(n)]
    prob += pulp.lpSum(x)
    for v in range(n):
        deg_in_S = pulp.lpSum(x[u] for u in range(n) if G[v, u])
        prob += deg_in_S - d <= M * (1 - x[v])
        prob += d - deg_in_S <= M * (1 - x[v])
    if lower_bound > 0:
        prob += pulp.lpSum(x) >= lower_bound + 1
    prob.solve(_cbc(time_limit))
    if require_optimal and not _closed(prob):
        raise RuntimeError(
            "CBC no cerro el grado %d: status=%s, solution=%s" %
            (d, pulp.LpStatus[prob.status], pulp.LpSolution[prob.sol_status]))
    S = _regular_witness(G, d, x)
    if len(S) > lower_bound:
        return len(S), S
    return lower_bound, []


def f_ilp_witness(G: np.ndarray, time_limit_per_d: float = 20.0):
    """Devuelve el mejor testigo hallado; con límite puede ser menor que F(G)."""
    n = G.shape[0]
    max_deg = int(G.sum(axis=1).max())
    best, best_S = 1, list(range(min(1, n)))
    for d in range(0, max_deg + 1):
        size, S = f_ilp_for_degree_witness(G, d, time_limit=time_limit_per_d, lower_bound=best)
        if size > best:
            best, best_S = size, S
    return best, best_S


def f_ilp_exact(G: np.ndarray):
    """Calcula F(G) exactamente: CBC debe cerrar cada grado, sin limite de tiempo."""
    n = G.shape[0]
    max_deg = int(G.sum(axis=1).max()) if n else 0
    best = 1 if n else 0
    for d in range(max_deg + 1):
        size, _ = f_ilp_for_degree_witness(
            G, d, time_limit=None, lower_bound=best, require_optimal=True)
        best = max(best, size)
    return best


def f_ilp_witness_exact(G: np.ndarray):
    """Como f_ilp_exact, conservando un testigo maximo verificado."""
    n = G.shape[0]
    max_deg = int(G.sum(axis=1).max()) if n else 0
    best, best_S = (1, [0]) if n else (0, [])
    for d in range(max_deg + 1):
        size, S = f_ilp_for_degree_witness(
            G, d, time_limit=None, lower_bound=best, require_optimal=True)
        if size > best:
            best, best_S = size, S
    return best, best_S


def f_ilp(G: np.ndarray, time_limit_per_d: float = 20.0, verbose: bool = False) -> int:
    """
    Busca testigos para todos los grados. Con límite devuelve una cota inferior de F(G).
    """
    n = G.shape[0]
    max_deg = int(G.sum(axis=1).max())
    
    best = 1
    for d in range(0, max_deg + 1):
        size = f_ilp_for_degree(G, d, time_limit=time_limit_per_d, lower_bound=best)
        if verbose:
            print(f"    d={d}: size={size}")
        if size > best:
            best = size
    return best


if __name__ == "__main__":
    from erdos82_core import f_exact_smart, random_graph, paley_graph
    import time
    
    print("=== Validación ILP vs exacto ===\n")
    for n in [10, 14, 18]:
        for seed in [1, 2, 3]:
            G = random_graph(n, 0.5, seed=seed)
            t0 = time.time()
            f_ex = f_exact_smart(G)
            t_ex = time.time() - t0
            t0 = time.time()
            f_il = f_ilp(G, time_limit_per_d=10)
            t_il = time.time() - t0
            ok = "✓" if f_il == f_ex else f"✗ (gap={f_ex-f_il})"
            print(f"  n={n}, seed={seed}: exacto={f_ex} ({t_ex:.1f}s), ILP={f_il} ({t_il:.1f}s) {ok}")
    
    print("\n=== ILP en grafos medianos ===\n")
    for n in [25, 35, 50]:
        for seed in [1, 2, 3]:
            G = random_graph(n, 0.5, seed=seed)
            t0 = time.time()
            f = f_ilp(G, time_limit_per_d=15)
            print(f"  n={n}, seed={seed}: F = {f} (t={time.time()-t0:.1f}s)")
