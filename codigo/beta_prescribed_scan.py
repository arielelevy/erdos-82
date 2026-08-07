"""La curva max|S|(beta): es especial el 1/2 de (H'), o cualquier fraccion sirve?

(H') dice: hay S con |S| >= m/2 - O(1) y deg_S(v) = floor(d_v/2) para todo v en S. La
generalizacion natural es deg_S(v) = floor(beta*d_v). El argumento "el objetivo esta en el
centro" aplicaria a cualquier beta (a tamano beta*m, el grado inducido medio ES beta*d_v),
prediciendo max|S| ~ beta*m para todo beta. Pero eso es FALSO en beta = 0.7 sobre spread-1
denso: alli floor(0.7d) = floor(0.7(d+1)) para d = 10, un S prescripto seria regular de
tamano 0.7m > F certificado = m/2. Luego la curva se quiebra, y la pregunta es DONDE y en
QUE familias:

  * si max|S|(beta)/m = beta solo en beta = 1/2 y cae por debajo en el resto, el 1/2 es
    especial de verdad (la involucion de complemento S <-> V\\S fija el enunciado) y la
    demostracion a buscar es de punto fijo / topologica;
  * si en G(m,1/2) la curva sigue beta en todo el rango y solo spread-1 se quiebra, el
    mecanismo del centro es generico y el quiebre es la propia obstruccion de F.

Direccion del solver: Gurobi con INDICADORAS (x_v = 1 ==> deg_S(v) == t_v), maximizando |S|.
'Optimal' certifica el maximo; timeout se reporta como cota inferior SIN certificado y no se
usa para leer la curva. La solucion devuelta se verifica a mano siempre.

Uso:
  python beta_prescribed_scan.py --ns 20,24,28 --betas 0.3,0.4,0.5,0.6,0.7 --muestras 3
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
from half_degree_set import g_np, spread1, save


def max_beta_set(adj, m, beta, time_limit=120.0):
    """(|S| max, S, certificado) con deg_S(v) = floor(beta*d_v) para todo v en S."""
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    degs = [len(x) for x in nbrs]
    targets = [math.floor(beta * d) for d in degs]
    mod = gp.Model(env=_env())
    mod.Params.Threads = 1
    mod.Params.TimeLimit = time_limit
    x = mod.addVars(m, vtype=GRB.BINARY, name="x")
    for v in range(m):
        if targets[v] > degs[v]:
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
    # verificacion a mano: nunca se confia en el solver
    ok = all((adj[v] & mask).bit_count() == targets[v] for v in S)
    if not ok:
        return 0, [], False
    return len(S), S, mod.Status == GRB.OPTIMAL


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="20,24,28")
    ap.add_argument("--betas", default="0.3,0.4,0.5,0.6,0.7")
    ap.add_argument("--muestras", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=180.0)
    ap.add_argument("--out", default="resultados_funsearch/beta_prescribed_scan.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    prng = random.Random(args.seed)
    betas = [float(b) for b in args.betas.split(",")]
    res = []
    print(f"{'familia':16} {'m':>3} {'beta':>5} {'|S|':>4} {'|S|/m':>7} {'beta*m':>7} "
          f"{'cert':>5}", flush=True)
    for m in [int(x) for x in args.ns.split(",")]:
        familias = [("G(m,1/2)", lambda: g_np(m, 0.5, prng)),
                    ("spread1 denso", lambda: spread1(m, max(2, (m - 3) // 2), rng))]
        for nombre, gen in familias:
            for s in range(args.muestras):
                adj = gen()
                if adj is None:
                    continue
                for beta in betas:
                    t0 = time.time()
                    sz, S, cert = max_beta_set(adj, m, beta, args.time)
                    rec = {"familia": nombre, "m": m, "beta": beta, "S_max": sz,
                           "S_sobre_m": sz / m, "beta_m": beta * m,
                           "deficit": beta * m - sz, "certificado": bool(cert),
                           "grados": sorted(adj[v].bit_count() for v in range(m)),
                           "segundos": round(time.time() - t0, 1)}
                    res.append(rec)
                    save(args.out, res)
                    print(f"{nombre:16} {m:3} {beta:5.2f} {sz:4} {sz / m:7.3f} "
                          f"{beta * m:7.1f} {'si' if cert else 'NO':>5}", flush=True)
    print("\nresumen (solo certificados): media de |S|/m - beta por (familia, beta)", flush=True)
    agg = {}
    for r in res:
        if r["certificado"]:
            agg.setdefault((r["familia"], r["beta"]), []).append(r["S_sobre_m"] - r["beta"])
    for (fam, b), v in sorted(agg.items()):
        print(f"  {fam:16} beta={b:.2f}  media={sum(v) / len(v):+.4f}  n={len(v)}", flush=True)


if __name__ == "__main__":
    main()
