"""Rotacion de targets CON VENTANA 1 (la forma (H'')): deg_S(v) en {t_v, t_v+1}.

Correccion de target_rotation_scan: los targets exactos clavados miden fragilidad de paridad
(la que refuto (H')-piso), no la escalera de ventanas. Aca cada vertice elige entre t_v y
t_v + 1 (un bit libre por vertice), que es exactamente la libertad de (H''). En theta = 1
el target es constante r y la pregunta pasa a ser: existe inducido con grados en {r, r+1}
(VENTANA 1) de tamano lineal? — la meseta que a m <= 28 daba 0.48m.

Backend: CP-SAT validado 10/10 (2.5-300x mas rapido); OPTIMAL certifica el maximo.
Verificacion a mano de cada testigo. Timeout se reporta sin certificado.

Uso: python ventana_rotation_scan.py --ns 36,44 --thetas 0,0.4,0.8,1.0 --muestras 3
"""
import argparse
import json
import math
import os
import random
import time

from ortools.sat.python import cp_model

from half_degree_set import g_np, save


def max_window_set(adj, m, targets, time_limit=90.0, workers=2):
    """(|S| max, S, certificado) con deg_S(v) en {t_v, t_v+1} para todo v en S."""
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(m)]
    b = [mod.NewBoolVar(f"b{v}") for v in range(m)]
    for v in range(m):
        if targets[v] > len(nbrs[v]) or targets[v] < 0:
            mod.Add(x[v] == 0)
            continue
        mod.Add(sum(x[u] for u in nbrs[v]) == targets[v] + b[v]).OnlyEnforceIf(x[v])
    mod.Maximize(sum(x))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = workers
    st = solver.Solve(mod)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 0, [], st == cp_model.OPTIMAL
    S = [v for v in range(m) if solver.Value(x[v])]
    mask = 0
    for v in S:
        mask |= 1 << v
    ok = all((adj[v] & mask).bit_count() in (targets[v], targets[v] + 1) for v in S)
    if not ok:
        return 0, [], False
    return len(S), S, st == cp_model.OPTIMAL


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="36,44")
    ap.add_argument("--thetas", default="0,0.4,0.8,1.0")
    ap.add_argument("--muestras", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=90.0)
    ap.add_argument("--out", default="resultados_funsearch/ventana_rotation.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    thetas = [float(t) for t in args.thetas.split(",")]
    res = []
    print(f"{'familia':10} {'m':>3} {'theta':>6} {'r':>3} {'|S|':>4} {'|S|/m':>7} "
          f"{'cert':>5}", flush=True)
    for m in [int(x) for x in args.ns.split(",")]:
        for nombre, gen in (("G(m,1/2)", lambda: g_np(m, 0.5, prng)),
                            ("G(m,1/4)", lambda: g_np(m, 0.25, prng))):
            for s in range(args.muestras):
                adj = gen()
                degs = [adj[v].bit_count() for v in range(m)]
                r = round(sum(degs) / m / 2)
                for theta in thetas:
                    targets = [math.floor((1 - theta) * d / 2 + theta * r) for d in degs]
                    t0 = time.time()
                    sz, S, cert = max_window_set(adj, m, targets, args.time)
                    res.append({"familia": nombre, "m": m, "theta": theta, "r": r,
                                "S_max": sz, "S_sobre_m": sz / m,
                                "certificado": bool(cert),
                                "segundos": round(time.time() - t0, 1)})
                    save(args.out, res)
                    print(f"{nombre:10} {m:3} {theta:6.2f} {r:3} {sz:4} {sz / m:7.3f} "
                          f"{'si' if cert else 'NO':>5}", flush=True)
    print("\nresumen (certificados): media |S|/m por (familia, m, theta)", flush=True)
    agg = {}
    for rec in res:
        if rec["certificado"]:
            agg.setdefault((rec["familia"], rec["m"], rec["theta"]),
                           []).append(rec["S_sobre_m"])
    for (fam, m, t), v in sorted(agg.items()):
        print(f"  {fam:10} m={m} theta={t:.2f}  media = {sum(v) / len(v):.3f}  n={len(v)}",
              flush=True)


if __name__ == "__main__":
    main()
