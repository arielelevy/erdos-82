"""run_batch.py — corre SA (F exacto) para varios n y guarda cada resultado."""
import json
from funsearch import anneal_graph, baselines

# (n, steps, ilp_time_per_d)
JOBS = [
    (16, 80, 4.0),
    (18, 80, 4.0),
    (20, 100, 5.0),
    (26, 80, 8.0),
]

summary = []
for n, steps, ilp_t in JOBS:
    print(f"\n########## n={n} ##########", flush=True)
    base = baselines(n, ilp_time_per_d=ilp_t, n_random=3)
    res = anneal_graph(n, steps=steps, ilp_time_per_d=ilp_t, seed=0,
                       out_json=f"resultados_funsearch/best_n{n}_sa.json", verbose=True)
    summary.append({
        "n": n,
        "sa_best_F": res["best_F"],
        "random_min": base["random_G_n_half"]["min"],
        "random_mean": base["random_G_n_half"]["mean"],
        "bollobas_min": base["bollobas_aks"]["min"],
    })
    with open("resultados_funsearch/summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(f"n={n}: SA={res['best_F']}  random_min={base['random_G_n_half']['min']}  "
          f"bollobas_min={base['bollobas_aks']['min']}", flush=True)

print("\n=== RESUMEN ===", flush=True)
for s in summary:
    print(s, flush=True)
