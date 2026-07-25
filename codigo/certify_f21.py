"""Busca grafos de orden 21, 22 y 23 con F(G)=6.

Un grafo con F(G)=6 sólo demuestra f(n)<=6. Dyson-McKay dan la cota inferior f(n)>=5
en este rango; por tanto la salida es un testigo de 5<=f(n)<=6, no un valor exacto.
"""
import json, sys
import numpy as np
from gap_closer import anneal as gap_anneal
from polish import polish
from solver_ilp import f_ilp_exact

def verify_F(G):
    return f_ilp_exact(G)

TARGET = 6
for n in [21, 22, 23]:
    print(f"\n##### n={n}: buscando testigo con F={TARGET} #####", flush=True)
    best = None; gbest = None
    for trial in range(6):
        g, f1 = gap_anneal(n, 100, 5.0, seed=trial, target=TARGET, verbose=False, cap=400)
        g2, f2 = polish(g, 300, 5.0, seed=100 + trial, target=TARGET, cap=400)
        print(f"  trial {trial}: gap={f1} -> polish={f2}", flush=True)
        if best is None or f2 < best:
            best, gbest = f2, g2
        if best <= TARGET:
            break
    Fv = verify_F(gbest)
    print(f"==> n={n}: mejor F={best} | F(G) exacto={Fv}", flush=True)
    if Fv == TARGET:
        print(f"    testigo de f({n}) <= {TARGET}; con Dyson-McKay: 5 <= f({n}) <= 6", flush=True)
    else:
        print(f"    no se hallo un testigo con F(G)={TARGET}", flush=True)
    json.dump({"n": n, "best_F_found": int(best), "verified_F": int(Fv),
               "upper_bound_witness": bool(Fv == TARGET), "certified": False,
               "best_graph_upper": np.triu(gbest, 1).astype(int).tolist()},
              open(f"resultados_funsearch/certify_n{n}.json", "w"), indent=2)
