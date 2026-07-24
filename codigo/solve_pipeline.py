"""
solve_pipeline.py — pipeline completo (gap_closer -> polish) repetido K veces.

Testea robustez: ¿cuántos trials independientes alcanzan el objetivo f(n)?
"""
import sys
import json
import numpy as np
from gap_closer import anneal as gap_anneal
from polish import polish
from solver_ilp import f_ilp_witness

if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 17
    target = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    trials = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    gap_steps = int(sys.argv[4]) if len(sys.argv) > 4 else 150
    pol_steps = int(sys.argv[5]) if len(sys.argv) > 5 else 500
    ilp_t = 3.0
    print(f"=== pipeline n={n} objetivo f({n})={target} | {trials} trials ===", flush=True)
    results = []
    best_overall = None; g_best = None
    for t in range(trials):
        print(f"\n--- trial {t} ---", flush=True)
        g, f1 = gap_anneal(n, gap_steps, ilp_t, seed=t, target=target, verbose=False)
        print(f"  gap_closer -> F={f1}", flush=True)
        g2, f2 = polish(g, pol_steps, ilp_t, seed=100 + t, target=target)
        print(f"  polish     -> F={f2}", flush=True)
        results.append(f2)
        if best_overall is None or f2 < best_overall:
            best_overall, g_best = f2, g2
    hits = sum(1 for r in results if r <= target)
    print(f"\n==> n={n}: resultados por trial = {results}", flush=True)
    print(f"==> alcanzaron f({n})={target}: {hits}/{trials}", flush=True)
    if g_best is not None:
        F, W = f_ilp_witness(g_best, time_limit_per_d=60)
        print(f"==> mejor grafo VERIFICADO F={F}", flush=True)
        with open(f"resultados_funsearch/pipeline_n{n}.json", "w") as fp:
            json.dump({"n": n, "best_F": int(F), "trials": results,
                       "best_graph_upper": np.triu(g_best, 1).astype(int).tolist()}, fp, indent=2)
        print(f"guardado resultados_funsearch/pipeline_n{n}.json", flush=True)
