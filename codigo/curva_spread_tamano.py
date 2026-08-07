"""La curva de compromiso spread-vs-tamano, y su pendiente log-log.

Reformulacion (nota_reduccion_retencion): un paso que retiene fraccion rho y reduce el
spread por factor theta, iterado, da f(n) >= n^{1 + log rho / log(1/theta)}. La condicion
para resolver #82 es rho > theta, o sea

    pendiente  d log(spread) / d log(tamano)  >  1

a lo largo de la trayectoria optima. Los grafos por tipos dan pendiente EXACTAMENTE 2
(spread ~ w^2 con tamano ~ w). Este script mide la curva real:

    minspread(x) = min { spread(G[S]) : |S| = x }

exacto por CP-SAT, y la pendiente entre puntos consecutivos. Si la pendiente se mantiene
> 1 hasta spread 0 (incluso en grafos adversariales), la reduccion vale y #82 sale.

Direccion del solver: solo optimos certificados entran en la curva.

Uso: python curva_spread_tamano.py --ms 20,24 --muestras 2
"""
import argparse
import json
import math
import os
import random

from ortools.sat.python import cp_model

from half_degree_set import g_np, save
from refute_half import rebuild


def min_spread(adj, m, x, time_limit=30.0, workers=4):
    """(spread minimo con |S| = x, certificado)."""
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    mod = cp_model.CpModel()
    xs = [mod.NewBoolVar(f"x{v}") for v in range(m)]
    lo = mod.NewIntVar(0, m, "lo")
    hi = mod.NewIntVar(0, m, "hi")
    for v in range(m):
        suma = sum(xs[u] for u in nbrs[v]) if nbrs[v] else 0
        mod.Add(suma >= lo).OnlyEnforceIf(xs[v])
        mod.Add(suma <= hi).OnlyEnforceIf(xs[v])
    mod.Add(sum(xs) == x)
    mod.Minimize(hi - lo)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = workers
    st = solver.Solve(mod)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, False
    S = [v for v in range(m) if solver.Value(xs[v])]
    mask = 0
    for v in S:
        mask |= 1 << v
    degs = [(adj[v] & mask).bit_count() for v in S]
    real = max(degs) - min(degs)           # verificacion a mano
    return real, st == cp_model.OPTIMAL


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ms", default="20,24")
    ap.add_argument("--muestras", type=int, default=2)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=30.0)
    ap.add_argument("--out", default="resultados_funsearch/curva_spread_tamano.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    res = []
    for m in [int(x) for x in args.ms.split(",")]:
        instancias = [(f"G({m},1/2)#{i}", g_np(m, 0.5, prng)) for i in range(args.muestras)]
        try:
            d = json.load(open(f"resultados_funsearch/adversarial_retencion_m{m}.json",
                               encoding="utf-8"))
            instancias.append((f"adversarial m={m}", rebuild(m, d["upper"])))
        except Exception:
            pass
        for nombre, adj in instancias:
            print(f"\n{nombre}:", flush=True)
            print(f"{'x':>4} {'x/m':>6} {'minspread':>10} {'pendiente':>10}", flush=True)
            puntos = []
            xs = sorted({m, int(0.9 * m), int(0.8 * m), int(0.707 * m), int(0.6 * m),
                         int(0.5 * m), int(0.4 * m), int(0.3 * m)}, reverse=True)
            for x in xs:
                if x < 3:
                    continue
                s, cert = min_spread(adj, m, x, args.time)
                if s is None or not cert:
                    print(f"{x:4} {x / m:6.3f} {'(indeciso)':>10}", flush=True)
                    continue
                pend = ""
                if puntos and s > 0 and puntos[-1][1] > 0:
                    dls = math.log(puntos[-1][1] / s)
                    dlx = math.log(puntos[-1][0] / x)
                    if dlx > 0:
                        p = dls / dlx
                        pend = f"{p:10.2f}"
                puntos.append((x, s))
                print(f"{x:4} {x / m:6.3f} {s:10} {pend:>10}", flush=True)
                res.append({"grafo": nombre, "m": m, "x": x, "x_sobre_m": round(x / m, 3),
                            "min_spread": s})
                save(args.out, res)
                if s == 0:
                    print(f"     -> spread 0 (REGULAR) a x = {x} = {x / m:.3f}m; "
                          f"F >= {x}", flush=True)
                    break
    print("\nlectura: pendiente > 1 en todo el trayecto ==> la reduccion vale y #82 sale.",
          flush=True)


if __name__ == "__main__":
    main()
