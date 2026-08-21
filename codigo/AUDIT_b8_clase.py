"""Certifica hom = max(omega, alpha) por CP-SAT para los hosts del contraejemplo de B8.

Direccion que importa: probar hom <= 2,5 log2 m pide INFACTIBILIDAD certificada (>= k+1),
no un testigo. Un timeout DESCARTA la afirmacion "en clase" (regla del repo).
"""
import sys
import numpy as np
from ortools.sat.python import cp_model


def gnp_p(m, seed, p):
    r = np.random.default_rng(seed)
    A = (r.random((m, m)) < p)
    A = np.triu(A, 1)
    return (A | A.T).astype(np.int8)


def aks(m, seed):
    r = np.random.default_rng(seed)
    p = 0.25 + np.arange(m) / (2.0 * m)
    A = r.random((m, m)) < (p[:, None] + p[None, :]) / 2.0
    A = np.triu(A, 1)
    return (A | A.T).astype(np.int8)


def existe(A, m, clique, k, limite):
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if bool(A[i][j]) != clique:
                mod.Add(x[i] + x[j] <= 1)
    mod.Add(sum(x) >= k)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = limite
    sol.parameters.num_search_workers = 8
    est = sol.Solve(mod)
    if est == cp_model.INFEASIBLE:
        return "INFEASIBLE", None
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [i for i in range(m) if sol.Value(x[i])]
        for a in range(len(S)):
            for b in range(a + 1, len(S)):
                assert bool(A[S[a]][S[b]]) == clique, "conjunto INVALIDO"
        return "FEASIBLE", S
    return "TIMEOUT", None


def main():
    lim = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
    casos = [("gnp_p45_m256", gnp_p(256, 82, 0.45), 2.5 * 8),
             ("aks_m256", aks(256, 82), 2.5 * 8)]
    for nb, A, umbral in casos:
        m = A.shape[0]
        k = int(umbral) + 1          # queremos INFEASIBLE en >= umbral+1
        for clique in (False, True):
            est, S = existe(A, m, clique, k, lim)
            tipo = "clique" if clique else "indep"
            print(f"{nb:>14} m={m} {tipo} >= {k}: {est}"
                  + (f"  (testigo tam {len(S)})" if S else ""))
            sys.stdout.flush()
        print(f"{nb:>14} umbral 2,5*log2(m) = {umbral}")


if __name__ == "__main__":
    main()
