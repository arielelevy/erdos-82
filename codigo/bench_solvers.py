"""
bench_solvers.py — CBC vs HiGHS en el MIP de M_4. Decide con que solver vale correr.

Contexto: el test que decide la rama |L| chico no escala porque CBC no cierra el MIP de M_4
mas alla de s ~ 56. La pregunta previa a comprar computo: ¿es un problema de solver o de CPU?
Este benchmark lo mide. Si HiGHS cierra donde CBC hace timeout, el cuello era el solver.

Se mide, para el mismo grafo y el mismo limite de tiempo: valor obtenido, si cerro a
optimalidad, y segundos. El valor se VERIFICA 4-modular siempre.
"""
import time
import numpy as np
import pulp

from nearclique_mod4 import near_clique, omega_greedy, clique_mod4_floor

SIZES = [44, 56, 70]
TLIM = 90.0


def build(G, c):
    n = G.shape[0]
    prob = pulp.LpProblem("m4", pulp.LpMaximize)
    x = [pulp.LpVariable("x%d" % v, cat="Binary") for v in range(n)]
    k = [pulp.LpVariable("k%d" % v, lowBound=0, upBound=n // 4 + 1, cat="Integer")
         for v in range(n)]
    prob += pulp.lpSum(x)
    for v in range(n):
        deg = pulp.lpSum(x[u] for u in range(n) if G[v, u])
        prob += deg - 4 * k[v] - c <= n * (1 - x[v])
        prob += c + 4 * k[v] - deg <= n * (1 - x[v])
    return prob, x


def run(G, solver_name, tlim):
    """Devuelve (mejor tamano verificado, cerro_optimo_en_todos_los_residuos, segundos)."""
    n = G.shape[0]
    best = 0
    all_opt = True
    t0 = time.time()
    for c in range(4):
        prob, x = build(G, c)
        if solver_name == "CBC":
            slv = pulp.PULP_CBC_CMD(msg=0, timeLimit=tlim)
        else:
            slv = pulp.HiGHS(msg=False, timeLimit=tlim)
        prob.solve(slv)
        if pulp.LpStatus[prob.status] != "Optimal":
            all_opt = False
        try:
            U = [v for v in range(n) if (x[v].value() or 0) > 0.5]
        except Exception:
            all_opt = False
            continue
        if U:
            degs = G[np.ix_(U, U)].sum(1)
            if len(set((degs % 4).tolist())) == 1 and len(U) > best:   # verificacion
                best = len(U)
    return best, all_opt, time.time() - t0


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    print("CBC vs HiGHS en el MIP de M_4 (limite %.0f s por residuo)" % TLIM, flush=True)
    print()
    print("%5s | %6s %7s %8s %7s | %6s %7s %8s %7s | %s" %
          ("s", "CBC", "opt?", "M_4/s", "seg", "HiGHS", "opt?", "M_4/s", "seg", "ganador"),
          flush=True)
    print("-" * 92, flush=True)
    for s in SIZES:
        G, cap = near_clique(s, 0.15, rng)
        floor = clique_mod4_floor(G, rng)
        c_val, c_opt, c_t = run(G, "CBC", TLIM)
        h_val, h_opt, h_t = run(G, "HiGHS", TLIM)
        c_val = max(c_val, floor)
        h_val = max(h_val, floor)
        if h_val > c_val or (h_val == c_val and h_t < c_t * 0.7):
            win = "HiGHS"
        elif c_val > h_val:
            win = "CBC"
        else:
            win = "empate"
        print("%5d | %6d %7s %8.3f %7.1f | %6d %7s %8.3f %7.1f | %s" %
              (s, c_val, str(c_opt), c_val / s, c_t,
               h_val, str(h_opt), h_val / s, h_t, win), flush=True)
    print(flush=True)
    print("Si HiGHS cierra a optimo donde CBC no, el cuello era el SOLVER, no la CPU:", flush=True)
    print("conviene cambiar de solver antes de comprar computo.", flush=True)
