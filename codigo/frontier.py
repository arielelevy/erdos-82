"""
frontier.py — empujar la frontera: mejor cota sobre f(n) para n sin valor publicado.

McKay tiene f(n) exacto hasta n=17. Para n>=18 no hay ground truth: lo que hallemos son
COTAS SUPERIORES por búsqueda (pipeline gap_closer -> polish). Corremos varios trials por n;
si muchos convergen al mismo F sin bajar, es evidencia (no prueba) de que es el verdadero f(n).
"""
import sys
import json
import numpy as np
from gap_closer import anneal as gap_anneal
from polish import polish
from solver_ilp import f_ilp_witness

if __name__ == "__main__":
    ns = [int(x) for x in sys.argv[1].split(",")] if len(sys.argv) > 1 else [18, 19, 20]
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    gap_steps = int(sys.argv[3]) if len(sys.argv) > 3 else 100
    pol_steps = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    ilp_t = 4.0
    summary = {}
    for n in ns:
        print(f"\n########## n={n} ({trials} trials) ##########", flush=True)
        results = []
        best = None; g_best = None
        for t in range(trials):
            g, f1 = gap_anneal(n, gap_steps, ilp_t, seed=t, target=1, verbose=False)
            g2, f2 = polish(g, pol_steps, ilp_t, seed=100 + t, target=1)
            results.append(int(f2))
            print(f"  n={n} trial {t}: gap={f1} -> polish={f2}", flush=True)
            if best is None or f2 < best:
                best, g_best = f2, g2
        F, W = f_ilp_witness(g_best, time_limit_per_d=60)
        hits = sum(1 for r in results if r == best)
        summary[n] = {"best_F_upper": int(F), "trials": results, "converged": f"{hits}/{trials}"}
        with open(f"resultados_funsearch/frontier_n{n}.json", "w") as fp:
            json.dump({"n": n, "best_F_upper": int(F), "trials": results,
                       "note": "UPPER BOUND (n>=18 sin ground truth publicado)",
                       "best_graph_upper": np.triu(g_best, 1).astype(int).tolist()}, fp, indent=2)
        with open("resultados_funsearch/frontier_summary.json", "w") as fp:
            json.dump(summary, fp, indent=2)
        print(f"==> n={n}: mejor F (cota sup) = {F}  | trials={results} | converge {hits}/{trials}", flush=True)
    print("\n=== FRONTERA (cotas superiores sobre f(n)) ===", flush=True)
    for n, s in summary.items():
        print(f"  f({n}) <= {s['best_F_upper']}  (trials {s['trials']}, converge {s['converged']})", flush=True)
