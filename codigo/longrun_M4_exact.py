"""
longrun_M4_exact.py — corrida LARGA (horas) del test decisivo, sin Gurobi.

Prueba de estres en una familia amplia de casi-cliques sinteticos (C-grados variados en
[1, 0.15s]). No modela los nucleos exactos de FK, cuyo centro es universal y cuyo cap derivado
es 10(s-1)/171; para esa familia usar fk_core_m4.py.

Los tests previos no decidieron porque el ILP con 60-90 s no pasa de s ~ 56 y el heuristico de
peeling es mas debil que la cota trivial del clique. Acá se le da MUCHO tiempo al ILP (30 min
por residuo) para empujar el rango alcanzable, y se toma siempre el maximo con la cota del
clique para que un fallo del solver nunca se confunda con decaimiento.

SOLVER: HiGHS, no CBC. Medido en bench_solvers.py, HiGHS halla conjuntos ESTRICTAMENTE mas
grandes con el mismo presupuesto (s=44: 20 vs 17 ; s=56: 24 vs 21). Ojo: CBC reportaba estado
"Optimal" mientras devolvia el valor peor, asi que su flag de optimalidad no sirve como
certificado -- razon adicional para verificar el conjunto devuelto en todos los casos.

Guardado incremental: si se corta, lo hecho queda en longrun_M4_exact.json.
"""
import json
import time
import numpy as np
import pulp

from nearclique_mod4 import near_clique, omega_greedy, clique_mod4_floor

OUT = "resultados_funsearch/longrun_M4_exact.json"
SIZES = [70, 84, 100, 120, 150]
TIME_PER_RESIDUE = 1800.0          # 30 min por residuo => 2 h por instancia
INSTANCES = 1


def M4_exact_lower(G, tlim, floor):
    """Mayor U q-modular para q=4, sobre los 4 residuos. Verificado; nunca bajo el piso."""
    n = G.shape[0]
    best = floor
    best_c = None
    for c in range(4):
        prob = pulp.LpProblem("m4", pulp.LpMaximize)
        x = [pulp.LpVariable("x%d" % v, cat="Binary") for v in range(n)]
        k = [pulp.LpVariable("k%d" % v, lowBound=0, upBound=n // 4 + 1, cat="Integer")
             for v in range(n)]
        prob += pulp.lpSum(x)
        for v in range(n):
            deg = pulp.lpSum(x[u] for u in range(n) if G[v, u])
            prob += deg - 4 * k[v] - c <= n * (1 - x[v])
            prob += c + 4 * k[v] - deg <= n * (1 - x[v])
        prob += pulp.lpSum(x) >= best          # poda: solo interesa mejorar
        prob.solve(pulp.HiGHS(msg=False, timeLimit=tlim))
        try:
            U = [v for v in range(n) if (x[v].value() or 0) > 0.5]
        except Exception:
            continue
        if len(U) > best:
            degs = G[np.ix_(U, U)].sum(1)
            if len(set((degs % 4).tolist())) == 1:      # verificacion
                best = len(U)
                best_c = c
    return best, best_c


if __name__ == "__main__":
    from joblock import single_instance
    single_instance(__file__)
    rng = np.random.default_rng(12345)
    t0 = time.time()
    rows = []
    print("Corrida LARGA: M_4 en casi-cliques sinteticos, %.0f s por residuo"
          % TIME_PER_RESIDUE, flush=True)
    print("MD con c=1 pide M_4 >= 0.250 s ; la cota del clique se usa como piso", flush=True)
    print()
    print("%5s %5s %5s | %6s %9s | %7s %8s %5s | %7s | %s" %
          ("s", "cap", "inst", "omega", "piso cliq", "M_4", "M_4/s", "c", "min", "MD>=0.25"),
          flush=True)
    print("-" * 88, flush=True)
    for s in SIZES:
        for inst in range(INSTANCES):
            G, cap = near_clique(s, 0.15, rng)
            w = omega_greedy(G, tries=200, rng=rng)
            floor = clique_mod4_floor(G, rng)
            m4, c = M4_exact_lower(G, TIME_PER_RESIDUE, floor)
            mins = (time.time() - t0) / 60.0
            print("%5d %5d %5d | %6d %9d | %7d %8.3f %5s | %7.1f | %s" %
                  (s, cap, inst, w, floor, m4, m4 / s, str(c), mins,
                   "OK" if m4 >= s / 4 else "por debajo"), flush=True)
            rows.append({"s": s, "cap": cap, "inst": inst, "omega": int(w),
                         "clique_floor": int(floor), "M4": int(m4), "ratio": m4 / s,
                         "best_residue": c, "minutes": round(mins, 1),
                         "MD_ok": bool(m4 >= s / 4)})
            json.dump(rows, open(OUT, "w"), indent=2)
    print(flush=True)
    print("=== TENDENCIA ===", flush=True)
    for r in rows:
        print("  s=%4d: M_4/s = %.3f  (piso clique %.3f, residuo %s)" %
              (r["s"], r["ratio"], r["clique_floor"] / r["s"], r["best_residue"]), flush=True)
    print(flush=True)
    print("Si M_4/s se mantiene y SUPERA al piso del clique => la rama |L| chico es plausible.",
          flush=True)
    print("Si M_4 == piso del clique en todos => el ILP no halla nada mejor que un clique y el",
          flush=True)
    print("test sigue sin decidir (haria falta Gurobi).", flush=True)
    print("total: %.1f min" % ((time.time() - t0) / 60.0), flush=True)
