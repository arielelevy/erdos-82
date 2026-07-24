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
from typing import Optional


def f_ilp_for_degree(G: np.ndarray, d: int, time_limit: float = 30.0, lower_bound: int = 0) -> int:
    """
    Resuelve max |S| s.t. G[S] es d-regular usando ILP.
    
    Devuelve tamaño óptimo, o lower_bound si no encuentra mejor.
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
    
    solver = pulp.PULP_CBC_CMD(msg=0, timeLimit=time_limit)
    status = prob.solve(solver)
    
    if status == 1:  # Optimal
        return int(sum(int(x[v].value()) for v in range(n)))
    elif status == 0:  # Not solved (timeout)
        # Devolver mejor encontrado
        try:
            val = sum(int(x[v].value() or 0) for v in range(n))
            return max(val, lower_bound)
        except:
            return lower_bound
    else:
        # Infeasible o unbounded — significa que no hay subset d-regular > lower_bound
        return lower_bound


def f_ilp_for_degree_witness(G: np.ndarray, d: int, time_limit: float = 30.0,
                             lower_bound: int = 0):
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
    solver = pulp.PULP_CBC_CMD(msg=0, timeLimit=time_limit)
    status = prob.solve(solver)
    if status in (1, 0):
        try:
            S = [v for v in range(n) if (x[v].value() or 0) > 0.5]
        except Exception:
            S = []
        if len(S) > lower_bound:
            return len(S), S
    return lower_bound, []


def f_ilp_witness(G: np.ndarray, time_limit_per_d: float = 20.0):
    """Devuelve (F(G), S) donde S es un subgrafo regular inducido de tamaño máximo."""
    n = G.shape[0]
    max_deg = int(G.sum(axis=1).max())
    best, best_S = 1, list(range(min(1, n)))
    for d in range(0, max_deg + 1):
        size, S = f_ilp_for_degree_witness(G, d, time_limit=time_limit_per_d, lower_bound=best)
        if size > best:
            best, best_S = size, S
    return best, best_S


def f_ilp(G: np.ndarray, time_limit_per_d: float = 20.0, verbose: bool = False) -> int:
    """
    Calcula F(G) probando todos los grados d posibles.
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
