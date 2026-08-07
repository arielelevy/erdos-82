"""F exacto certificado con OR-Tools CP-SAT. Mismo contrato que exact_F_fast / exact_F_gurobi.

Por que otro backend. Benchmark validado (bench_cpsat.py, 0 discrepancias de veredicto sobre
instancias con F certificado): CP-SAT prueba la infactibilidad completa 2.5x mas rapido que
Gurobi con indicadoras, y encuentra testigos 10-300x mas rapido. La pregunta es factibilidad
combinatoria pura y el clause learning la come; ademas paraleliza gratis y no tiene limite
de licencia.

DIRECCION DEL SOLVER, sin cambios:
  * testigo devuelto -> se VERIFICA a mano: cota inferior valida;
  * INFEASIBLE       -> queda PROBADO F_d < k;
  * corte por tiempo -> indeciso, y el llamador debe descartar el candidato.
Nunca se lee un timeout como "no existe".
"""
import time

from ortools.sat.python import cp_model


def _verificar(adj, n, S, d):
    if not S:
        return False
    mask = 0
    for v in S:
        mask |= 1 << v
    return all((adj[v] & mask).bit_count() == d for v in S)


def at_least(adj, n, d, k, time_limit=60.0, workers=2):
    """('testigo', S) | ('infactible', None) | ('indeciso', None)."""
    degs = [adj[v].bit_count() for v in range(n)]
    if d >= n or k > n or sum(1 for g in degs if g >= d) < k:
        return "infactible", None
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{v}") for v in range(n)]
    for v in range(n):
        nbrs = [u for u in range(n) if adj[v] >> u & 1]
        if len(nbrs) < d:
            m.Add(x[v] == 0)
            continue
        m.Add(sum(x[u] for u in nbrs) == d).OnlyEnforceIf(x[v])
    m.Add(sum(x) >= k)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = workers
    st = solver.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [v for v in range(n) if solver.Value(x[v])]
        if len(S) >= k and _verificar(adj, n, S, d):
            return "testigo", S
        return "indeciso", None
    if st == cp_model.INFEASIBLE:
        return "infactible", None
    return "indeciso", None


def certified_F(adj, n, rng=None, time_limit=60.0, presupuesto=None, lb0=1, workers=2):
    """(F, certificado, grado). Mismo contrato que exact_F_gurobi.certified_F."""
    t0 = time.time()
    dmax = max(adj[v].bit_count() for v in range(n))
    lb, dbest = max(1, lb0), 0
    while True:
        k = lb + 1
        mejora = False
        indeciso = False
        for d in sorted(range(dmax + 1), key=lambda d: abs(d - dmax / 3)):
            if presupuesto is not None and time.time() - t0 > presupuesto:
                return lb, False, dbest
            r, S = at_least(adj, n, d, k, time_limit, workers)
            if r == "testigo":
                lb, dbest, mejora = len(S), d, True
                break
            if r == "indeciso":
                indeciso = True
        if mejora:
            continue
        return lb, (not indeciso), dbest


def exists_regular_at_least(adj, n, k, time_limit=30.0, rng=None, workers=2):
    """True / False / None. False exige infactibilidad certificada en TODOS los grados."""
    dmax = max(adj[v].bit_count() for v in range(n))
    indeciso = False
    for d in sorted(range(dmax + 1), key=lambda d: abs(d - dmax / 3)):
        r, S = at_least(adj, n, d, k, time_limit, workers)
        if r == "testigo":
            return True
        if r == "indeciso":
            indeciso = True
    return None if indeciso else False
