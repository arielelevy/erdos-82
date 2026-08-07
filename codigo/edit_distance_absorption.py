"""Medicion 2: distancia de edicion entre un conjunto defecto<=1 y uno defecto 0.

Decide si la fase B (absorcion local) del lema de medio-nucleo es viable. Si un conjunto
S1 optimo con defecto <= 1 esta a distancia de edicion O(#defectuosos) de algun conjunto
S* con defecto 0, entonces la absorcion local existe y vale formalizarla. Si la distancia
es Theta(m), las soluciones exactas NO estan cerca de las aproximadas — la pared t/d = 0.5
tambien aplica al remate y la fase B hay que reemplazarla por redondeo entero integrado al
proceso (lattice walk), no por cirugia posterior.

Protocolo por instancia:
  1. S1 = argmax |S| con defecto <= 1 (ILP, certificado);
  2. S* = argmin |S xor S1| sobre conjuntos con defecto 0 y |S| >= |S1| - 2 (ILP);
  3. reportar dist = |S xor S1| contra nd = #{v en S1 : defecto = 1}.

Direccion del solver: solo se interpretan optimos certificados. Verificacion a mano.

Uso: python edit_distance_absorption.py --ns 24,28,32 --muestras 2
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


def _modelo_defecto(adj, m, defecto_max):
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    degs = [len(x) for x in nbrs]
    mod = gp.Model(env=_env())
    mod.Params.Threads = 1
    x = mod.addVars(m, vtype=GRB.BINARY, name="x")
    for v in range(m):
        t = degs[v] // 2
        expr = gp.quicksum(x[u] for u in nbrs[v])
        if defecto_max == 0:
            mod.addGenConstrIndicator(x[v], True, expr == t)
        else:
            mod.addGenConstrIndicator(x[v], True, expr - t <= defecto_max)
            mod.addGenConstrIndicator(x[v], True, t - expr <= defecto_max)
    return mod, x, degs


def max_set_defecto(adj, m, defecto_max, time_limit):
    mod, x, degs = _modelo_defecto(adj, m, defecto_max)
    mod.Params.TimeLimit = time_limit
    mod.setObjective(gp.quicksum(x[v] for v in range(m)), GRB.MAXIMIZE)
    mod.optimize()
    if mod.SolCount == 0:
        return None, mod.Status == GRB.OPTIMAL
    S = [v for v in range(m) if x[v].X > 0.5]
    return S, mod.Status == GRB.OPTIMAL


def defecto0_mas_cercano(adj, m, S1, time_limit):
    """min |S xor S1| sobre S con defecto 0 y |S| >= |S1| - 2."""
    mod, x, degs = _modelo_defecto(adj, m, 0)
    mod.Params.TimeLimit = time_limit
    en1 = set(S1)
    mod.addConstr(gp.quicksum(x[v] for v in range(m)) >= len(S1) - 2)
    dist = gp.quicksum((1 - x[v]) if v in en1 else x[v] for v in range(m))
    mod.setObjective(dist, GRB.MINIMIZE)
    mod.optimize()
    if mod.SolCount == 0:
        return None, None, mod.Status == GRB.OPTIMAL
    S = [v for v in range(m) if x[v].X > 0.5]
    d = len(set(S) ^ en1)
    return S, d, mod.Status == GRB.OPTIMAL


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="24,28,32")
    ap.add_argument("--muestras", type=int, default=2)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=300.0)
    ap.add_argument("--out", default="resultados_funsearch/edit_distance_absorption.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    rng = np.random.default_rng(args.seed)
    res = []
    print(f"{'familia':14} {'m':>3} {'|S1|':>4} {'nd':>4} {'|S*|':>4} {'dist':>5} "
          f"{'cert':>5}", flush=True)
    for m in [int(x) for x in args.ns.split(",")]:
        for nombre, gen in (("G(m,1/2)", lambda: g_np(m, 0.5, prng)),
                            ("spread1 denso", lambda: spread1(m, max(2, (m - 3) // 2), rng))):
            for _ in range(args.muestras):
                adj = gen()
                if adj is None:
                    continue
                degs = [adj[v].bit_count() for v in range(m)]
                S1, cert1 = max_set_defecto(adj, m, 1, args.time)
                if S1 is None:
                    continue
                mask1 = 0
                for v in S1:
                    mask1 |= 1 << v
                nd = sum(1 for v in S1
                         if (adj[v] & mask1).bit_count() != degs[v] // 2)
                S, d, cert2 = defecto0_mas_cercano(adj, m, S1, args.time)
                if S is not None:
                    mask = 0
                    for v in S:
                        mask |= 1 << v
                    assert all((adj[v] & mask).bit_count() == degs[v] // 2 for v in S)
                rec = {"familia": nombre, "m": m, "S1": len(S1), "defectuosos": nd,
                       "S_star": len(S) if S else None, "dist_edicion": d,
                       "cert": bool(cert1 and cert2)}
                res.append(rec)
                save(args.out, res)
                print(f"{nombre:14} {m:3} {len(S1):4} {nd:4} "
                      f"{len(S) if S else -1:4} {d if d is not None else -1:5} "
                      f"{'si' if cert1 and cert2 else 'NO':>5}", flush=True)
    print("\nlectura: dist ~ O(nd) => absorcion viable; dist ~ m => fase B por cirugia "
          "muerta, integrar el redondeo al proceso", flush=True)


if __name__ == "__main__":
    main()
