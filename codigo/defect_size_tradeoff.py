"""Medicion 3: la curva D*(s) — el defecto minimo alcanzable a tamano fijo s.

Para el lema de medio-nucleo: a tamano s = m/2 - t el centro de deg_S(v) se corre en
~t*d_v/m, asi que el defecto D* deberia crecer ~t*p FORZADO (rigidez del centro). Este
script mide D*(s) exacto:

    D*(s) = min { D : existe S, |S| = s, |deg_S(v) - floor(d_v/2)| <= D  para todo v en S }

por ILP con indicadoras y variable entera D minimizada. Preguntas: (a) D*(m/2) = 0 o 1
((H') a tamano exacto); (b) pendiente de D* al bajar s (la prediccion es ~p por vertice
perdido); (c) simetria al SUBIR s por encima de m/2.

Direccion del solver: 'Optimal' certifica D*; timeout se reporta y no se interpreta.
Verificacion a mano de cada testigo.

Uso: python defect_size_tradeoff.py --ns 24,28,32 --muestras 2
"""
import argparse
import json
import os
import random
import time

import numpy as np

import gurobipy as gp
from gurobipy import GRB

from exact_F_gurobi import _env
from half_degree_set import g_np, spread1, save


def min_defect_at_size(adj, m, s, time_limit=240.0):
    """(D*, S, certificado) con |S| = s y defecto max <= D* respecto de floor(d_v/2)."""
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    degs = [len(x) for x in nbrs]
    mod = gp.Model(env=_env())
    mod.Params.Threads = 1
    mod.Params.TimeLimit = time_limit
    x = mod.addVars(m, vtype=GRB.BINARY, name="x")
    D = mod.addVar(vtype=GRB.INTEGER, lb=0, ub=m, name="D")
    for v in range(m):
        t = degs[v] // 2
        expr = gp.quicksum(x[u] for u in nbrs[v])
        mod.addGenConstrIndicator(x[v], True, expr - t <= D)
        mod.addGenConstrIndicator(x[v], True, t - expr <= D)
    mod.addConstr(gp.quicksum(x[v] for v in range(m)) == s)
    mod.setObjective(D, GRB.MINIMIZE)
    mod.optimize()
    if mod.SolCount == 0:
        return None, [], mod.Status == GRB.OPTIMAL
    S = [v for v in range(m) if x[v].X > 0.5]
    mask = 0
    for v in S:
        mask |= 1 << v
    Dstar = round(D.X)
    ok = (len(S) == s and
          all(abs((adj[v] & mask).bit_count() - degs[v] // 2) <= Dstar for v in S))
    if not ok:
        return None, [], False
    return Dstar, S, mod.Status == GRB.OPTIMAL


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="24,28,32")
    ap.add_argument("--muestras", type=int, default=2)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=240.0)
    ap.add_argument("--out", default="resultados_funsearch/defect_size_tradeoff.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    rng = np.random.default_rng(args.seed)
    res = []
    print(f"{'familia':14} {'m':>3} {'s':>4} {'m/2-s':>6} {'D*':>4} {'cert':>5} "
          f"{'p*t (ref)':>9}", flush=True)
    for m in [int(x) for x in args.ns.split(",")]:
        offsets = [-8, -4, -2, -1, 0, 1, 2, 4]
        for nombre, gen in (("G(m,1/2)", lambda: g_np(m, 0.5, prng)),
                            ("spread1 denso", lambda: spread1(m, max(2, (m - 3) // 2), rng))):
            for _ in range(args.muestras):
                adj = gen()
                if adj is None:
                    continue
                degs = [adj[v].bit_count() for v in range(m)]
                p = sum(degs) / (m * (m - 1))
                for off in offsets:
                    s = m // 2 + off
                    if s < 2 or s > m:
                        continue
                    t0 = time.time()
                    Dstar, S, cert = min_defect_at_size(adj, m, s, args.time)
                    rec = {"familia": nombre, "m": m, "s": s, "offset": off,
                           "D_star": Dstar, "certificado": bool(cert),
                           "p": round(p, 3), "ref_pt": round(p * abs(off), 2),
                           "segundos": round(time.time() - t0, 1)}
                    res.append(rec)
                    save(args.out, res)
                    print(f"{nombre:14} {m:3} {s:4} {-off:6} "
                          f"{Dstar if Dstar is not None else -1:4} "
                          f"{'si' if cert else 'NO':>5} {p * abs(off):9.2f}", flush=True)
    print("\nresumen (certificados): D* medio por (familia, offset)", flush=True)
    agg = {}
    for r in res:
        if r["certificado"] and r["D_star"] is not None:
            agg.setdefault((r["familia"], r["offset"]), []).append(r["D_star"])
    for (fam, off), v in sorted(agg.items()):
        print(f"  {fam:14} m/2-s={-off:3}  D* medio = {sum(v) / len(v):.2f}  n={len(v)}",
              flush=True)


if __name__ == "__main__":
    main()
