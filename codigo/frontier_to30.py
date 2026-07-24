"""
frontier_to30.py — empujar la frontera hasta n=30.

n=22,24: pipeline bueno (gap_closer+polish, conteo con cap) -> valores ajustados.
n=26,28,30: SA simple exacto (funsearch.anneal_graph) -> cotas superiores (posible +1),
            porque el conteo C(n,F) explota. TODOS son cotas superiores sin ground truth
            (McKay llega a n=17). Guarda incrementalmente en frontier_to30_summary.json.
"""
import json
import os
import numpy as np
from gap_closer import anneal as gap_anneal
from polish import polish
from funsearch import anneal_graph
from solver_ilp import f_ilp_witness


def already_done(n):
    """Resumible: saltear n ya guardado."""
    return os.path.exists(f"resultados_funsearch/frontier_n{n}.json")

PIPELINE = {18: (3, 100, 300), 19: (3, 100, 300), 20: (2, 70, 220),
            22: (2, 70, 220), 24: (2, 60, 180)}   # n: (trials, gap_steps, pol_steps)
PLAIN    = {26: (1, 90), 28: (1, 70), 30: (1, 60)}  # n: (trials, steps)
CAP = 400
ILP_T = 6.0

summary = {}

def save():
    with open("resultados_funsearch/frontier_to30_summary.json", "w") as f:
        json.dump(summary, f, indent=2)

# --- pipeline bueno (22, 24) ---
for n, (trials, gs, ps) in PIPELINE.items():
    if already_done(n):
        with open(f"resultados_funsearch/frontier_n{n}.json") as f:
            summary[n] = json.load(f); save()
        print(f"(saltando n={n}, ya hecho: f({n}) <= {summary[n]['best_F_upper']})", flush=True)
        continue
    print(f"\n######### n={n} pipeline ({trials} trials) #########", flush=True)
    best = None; g_best = None; res = []
    for t in range(trials):
        g, f1 = gap_anneal(n, gs, ILP_T, seed=t, target=1, verbose=False, cap=CAP)
        g2, f2 = polish(g, ps, ILP_T, seed=100 + t, target=1, cap=CAP)
        res.append(int(f2))
        print(f"  n={n} trial {t}: gap={f1} -> polish={f2}", flush=True)
        if best is None or f2 < best:
            best, g_best = f2, g2
    F, _ = f_ilp_witness(g_best, time_limit_per_d=60)
    summary[n] = {"best_F_upper": int(F), "trials": res, "method": "pipeline"}
    with open(f"resultados_funsearch/frontier_n{n}.json", "w") as f:
        json.dump({"n": n, "best_F_upper": int(F), "trials": res, "method": "pipeline",
                   "best_graph_upper": np.triu(g_best, 1).astype(int).tolist()}, f, indent=2)
    save()
    print(f"==> n={n}: f({n}) <= {F}  trials={res}", flush=True)

# --- SA simple (26, 28, 30) ---
for n, (trials, steps) in PLAIN.items():
    if already_done(n):
        with open(f"resultados_funsearch/frontier_n{n}.json") as f:
            summary[n] = json.load(f); save()
        print(f"(saltando n={n}, ya hecho: f({n}) <= {summary[n]['best_F_upper']})", flush=True)
        continue
    print(f"\n######### n={n} SA simple ({trials} trials) #########", flush=True)
    best = None; g_best = None; res = []
    for t in range(trials):
        r = anneal_graph(n, steps=steps, ilp_time_per_d=ILP_T, seed=t,
                         out_json=None, verbose=False)
        f = r["best_F"]
        up = np.array(r["best_graph_upper"], dtype=int); g = up + up.T
        res.append(int(f))
        print(f"  n={n} trial {t}: SA={f}", flush=True)
        if best is None or f < best:
            best, g_best = f, g
    F, _ = f_ilp_witness(g_best, time_limit_per_d=90)
    summary[n] = {"best_F_upper": int(F), "trials": res, "method": "plain_SA"}
    with open(f"resultados_funsearch/frontier_n{n}.json", "w") as f:
        json.dump({"n": n, "best_F_upper": int(F), "trials": res, "method": "plain_SA",
                   "best_graph_upper": np.triu(g_best, 1).astype(int).tolist()}, f, indent=2)
    save()
    print(f"==> n={n}: f({n}) <= {F}  trials={res}", flush=True)

print("\n=== FRONTERA hasta n=30 (cotas superiores sobre f(n)) ===", flush=True)
for n in sorted(summary):
    s = summary[n]
    print(f"  f({n}) <= {s['best_F_upper']}  ({s['method']}, trials {s['trials']})", flush=True)
