"""Chequeo rapido de dualidad para el lema de medio-nucleo.

Pregunta: cuando el ILP encuentra S optimo con deg_S(v) = floor(d_v/2) en S, el complemento
queda balanceado para SUS targets (deg_{V\\S}(u) = floor(d_u/2) para u fuera)? La version
dos-lados es Az = 0 (generalmente imposible), asi que se espera que NO — pero la FRACCION de
vertices de afuera que quedan balanceados distingue dos mundos:

  * fraccion ~ 1 - o(1): las soluciones casi se aparean con su complemento (mecanismo de
    involucion, via topologica);
  * fraccion ~ la de un S aleatorio (~1/sqrt(d) por vertice): mecanismo unilateral puro.

Instancias chicas (m = 20, 24), ILP de segundos. Verificacion a mano de todo.
"""
import math
import random

import gurobipy as gp
from gurobipy import GRB

from exact_F_gurobi import _env
from half_degree_set import g_np, spread1
import numpy as np


def max_half_set(adj, m, time_limit=60.0):
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    degs = [len(x) for x in nbrs]
    mod = gp.Model(env=_env())
    mod.Params.Threads = 1
    mod.Params.TimeLimit = time_limit
    x = mod.addVars(m, vtype=GRB.BINARY)
    for v in range(m):
        mod.addGenConstrIndicator(x[v], True,
                                  gp.quicksum(x[u] for u in nbrs[v]) == degs[v] // 2)
    mod.setObjective(gp.quicksum(x[v] for v in range(m)), GRB.MAXIMIZE)
    mod.optimize()
    if mod.SolCount == 0:
        return None, mod.Status == GRB.OPTIMAL
    S = [v for v in range(m) if x[v].X > 0.5]
    return S, mod.Status == GRB.OPTIMAL


def main():
    prng = random.Random(82)
    rng = np.random.default_rng(82)
    print(f"{'familia':14} {'m':>3} {'|S|':>4} {'cert':>5} {'bal_afuera':>10} "
          f"{'|V-S|':>6} {'frac':>6} {'1/sqrt(d) medio':>15}")
    for m in (20, 24):
        for nombre, gen in (("G(m,1/2)", lambda: g_np(m, 0.5, prng)),
                            ("spread1 denso", lambda: spread1(m, max(2, (m - 3) // 2), rng))):
            for _ in range(3):
                adj = gen()
                if adj is None:
                    continue
                S, cert = max_half_set(adj, m)
                if S is None:
                    continue
                mask = 0
                for v in S:
                    mask |= 1 << v
                degs = [adj[v].bit_count() for v in range(m)]
                # verificacion a mano del testigo
                assert all((adj[v] & mask).bit_count() == degs[v] // 2 for v in S)
                fuera = [u for u in range(m) if not mask >> u & 1]
                comask = 0
                for u in fuera:
                    comask |= 1 << u
                bal = sum(1 for u in fuera
                          if (adj[u] & comask).bit_count() == degs[u] // 2)
                ref = sum(1.0 / math.sqrt(max(degs[u], 1)) for u in fuera) / max(len(fuera), 1)
                print(f"{nombre:14} {m:3} {len(S):4} {'si' if cert else 'NO':>5} "
                      f"{bal:10} {len(fuera):6} {bal / max(len(fuera), 1):6.3f} {ref:15.3f}",
                      flush=True)


if __name__ == "__main__":
    main()
