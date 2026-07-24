"""
certify_f21.py — Certificar nuevos valores exactos de f(n) buscando testigos con F=6.

Por monotonía (f no decreciente) y f(20)=6: f(n) >= 6 para todo n >= 20.
Luego si hallamos un grafo de n vertices con F=6 VERIFICADO, queda f(n)=6 CERTIFICADO.
Objetivo: n=21,22,23 (nunca se corrio n=21; en n=22 lo mejor hallado fue 7).
Localizar donde f salta de 6 a 7 extiende la tabla de McKay (exacta solo hasta n=17).
"""
import json, sys
import numpy as np
from gap_closer import anneal as gap_anneal
from polish import polish
from solver_ilp import f_ilp_for_degree_witness

def verify_F(G, tlim=90.0):
    md = int(G.sum(1).max()); best = 1
    for d in range(md + 1):
        sz, _ = f_ilp_for_degree_witness(G, d, time_limit=tlim, lower_bound=0)
        best = max(best, sz)
    return best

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
    print(f"==> n={n}: mejor F={best} | VERIFICADO F={Fv}", flush=True)
    if Fv == TARGET:
        print(f"    *** f({n}) = {TARGET} CERTIFICADO (>= por monotonia, <= por este testigo) ***", flush=True)
    else:
        print(f"    (no se hallo testigo F={TARGET}; f({n}) queda en [{TARGET},{Fv}])", flush=True)
    json.dump({"n": n, "best_F_found": int(best), "verified_F": int(Fv),
               "certified": bool(Fv == TARGET),
               "best_graph_upper": np.triu(gbest, 1).astype(int).tolist()},
              open(f"resultados_funsearch/certify_n{n}.json", "w"), indent=2)
