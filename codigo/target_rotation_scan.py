"""Rotacion del target: del centro (H') a la constante (#82), midiendo donde colapsa.

El problema maestro es: dado un target c en R^V, existe S lineal con (A 1_S)_v = c_v para
todo v en S? Dos casos conocidos:

  theta = 0:  c_v = floor(d_v/2)      (el CENTRO)     -> solvable a m/2 exacto (medido)
  theta = 1:  c_v = r constante       (el caso #82)   -> solvable a F_r <= F(G)

Este script interpola  t_v(theta) = floor((1-theta) d_v/2 + theta r)  con r = round(dbar/2)
(la constante mas cercana al centro) y mide max|S|(theta) certificado. La forma de la curva
es la distancia real entre el teorema del centro y el problema abierto:

  * si max|S| se queda lineal hasta theta* > 0, hay un regimen intermedio demostrable
    (targets "casi centrados" con desviacion acotada por vertice) y vale empujar la
    estrategia discrepancia+absorcion mas alla del centro;
  * si colapsa en cuanto theta > 0, el centro es un punto aislado y la ruta a #82 no pasa
    por deformar (H').

La desviacion por vertice es theta*(r - d_v/2) ~ -theta*(d_v - dbar)/2: theta mide cuantas
desviaciones propias se corre cada target. Familias con spread de grados real (G(m,p) y la
heterogenea de cliques) — en casi-regulares la rotacion no mueve nada.

Direccion del solver: Gurobi con indicadoras, 'Optimal' certifica el maximo; timeout se
reporta sin certificado y no entra en la curva. Verificacion a mano de cada testigo.

Uso:
  python target_rotation_scan.py --ns 20,24,28 --thetas 0,0.2,0.4,0.6,0.8,1.0 --muestras 3
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np

import gurobipy as gp
from gurobipy import GRB

from exact_F_gurobi import _env
from half_degree_set import g_np, estrella_mas, save


def max_target_set(adj, m, targets, time_limit=180.0):
    """(|S| max, S, certificado) con deg_S(v) = targets[v] para todo v en S."""
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    mod = gp.Model(env=_env())
    mod.Params.Threads = 1
    mod.Params.TimeLimit = time_limit
    x = mod.addVars(m, vtype=GRB.BINARY, name="x")
    for v in range(m):
        if targets[v] > len(nbrs[v]) or targets[v] < 0:
            mod.addConstr(x[v] == 0)
            continue
        mod.addGenConstrIndicator(x[v], True,
                                  gp.quicksum(x[u] for u in nbrs[v]) == targets[v])
    mod.setObjective(gp.quicksum(x[v] for v in range(m)), GRB.MAXIMIZE)
    mod.optimize()
    if mod.SolCount == 0:
        return 0, [], mod.Status == GRB.OPTIMAL
    S = [v for v in range(m) if x[v].X > 0.5]
    mask = 0
    for v in S:
        mask |= 1 << v
    ok = all((adj[v] & mask).bit_count() == targets[v] for v in S)
    if not ok:
        return 0, [], False
    return len(S), S, mod.Status == GRB.OPTIMAL


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="20,24,28")
    ap.add_argument("--thetas", default="0,0.2,0.4,0.6,0.8,1.0")
    ap.add_argument("--muestras", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=180.0)
    ap.add_argument("--out", default="resultados_funsearch/target_rotation_scan.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    thetas = [float(t) for t in args.thetas.split(",")]
    res = []
    print(f"{'familia':18} {'m':>3} {'theta':>6} {'r':>3} {'|S|':>4} {'|S|/m':>7} "
          f"{'cert':>5} {'spread_d':>8}", flush=True)
    for m in [int(x) for x in args.ns.split(",")]:
        familias = [("G(m,1/2)", lambda: g_np(m, 0.5, prng)),
                    ("G(m,1/4)", lambda: g_np(m, 0.25, prng)),
                    ("cliques distintas", lambda: estrella_mas(m, prng))]
        for nombre, gen in familias:
            for s in range(args.muestras):
                adj = gen()
                degs = [adj[v].bit_count() for v in range(m)]
                dbar = sum(degs) / m
                r = round(dbar / 2)
                spread = max(degs) - min(degs)
                for theta in thetas:
                    targets = [math.floor((1 - theta) * d / 2 + theta * r) for d in degs]
                    t0 = time.time()
                    sz, S, cert = max_target_set(adj, m, targets, args.time)
                    rec = {"familia": nombre, "m": m, "theta": theta, "r": r,
                           "S_max": sz, "S_sobre_m": sz / m, "certificado": bool(cert),
                           "spread_grados": spread, "dbar": round(dbar, 2),
                           "segundos": round(time.time() - t0, 1)}
                    res.append(rec)
                    save(args.out, res)
                    print(f"{nombre:18} {m:3} {theta:6.2f} {r:3} {sz:4} {sz / m:7.3f} "
                          f"{'si' if cert else 'NO':>5} {spread:8}", flush=True)
                if nombre == "cliques distintas":
                    break          # la heterogenea es deterministica: una muestra basta
    print("\nresumen (solo certificados): media de |S|/m por (familia, theta)", flush=True)
    agg = {}
    for rec in res:
        if rec["certificado"]:
            agg.setdefault((rec["familia"], rec["theta"]), []).append(rec["S_sobre_m"])
    for (fam, t), v in sorted(agg.items()):
        print(f"  {fam:18} theta={t:.2f}  media |S|/m = {sum(v) / len(v):.3f}  n={len(v)}",
              flush=True)


if __name__ == "__main__":
    main()
