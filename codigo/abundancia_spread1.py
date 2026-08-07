"""Cuantos conjuntos regulares hay en spread 1? La existencia es por abundancia.

La anatomia de los testigos (anatomia_testigos.py) mostro que son GENERICOS: grado medio,
vecindades no mas parecidas que en el host. Luego la existencia no es por construccion sino
por conteo, y la pregunta correcta es cuantos hay.

Prediccion generica del primer momento, para un host de spread 1 y orden m:

    log N_y  ~  y*log(m/y) + y  -  (y/2)*log(2 pi sigma^2),   sigma^2 = y*p*(1-p)

con p = d/m la densidad. Si el conteo EXACTO sigue esa curva, el mecanismo entropico esta
confirmado en la clase donde vive T1, y el teorema a probar es exactamente "la prediccion
generica vale para todo grafo de spread acotado".

Cuenta por enumeracion exhaustiva (m <= 24, y <= 9) y por muestreo con correccion para
tamanos mayores.

Uso: python abundancia_spread1.py --m 20 --ys 4,5,6,7,8
"""
import argparse
import itertools
import json
import math
import os
import random

import numpy as np

from half_degree_set import save
from spread1_certified import spread1_graph


def cuenta_exacta(adj, m, y):
    n = 0
    for comb in itertools.combinations(range(m), y):
        mask = 0
        for v in comb:
            mask |= 1 << v
        d0 = (adj[comb[0]] & mask).bit_count()
        if all((adj[v] & mask).bit_count() == d0 for v in comb[1:]):
            n += 1
    return n


def prediccion(m, y, p):
    if y < 2:
        return 0.0
    logC = math.lgamma(m + 1) - math.lgamma(y + 1) - math.lgamma(m - y + 1)
    sigma2 = max(y * p * (1 - p), 0.25)
    return logC - (y - 1) / 2 * math.log(2 * math.pi * sigma2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=20)
    ap.add_argument("--ys", default="4,5,6,7,8")
    ap.add_argument("--muestras", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="resultados_funsearch/abundancia_spread1.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    m = args.m
    ys = [int(x) for x in args.ys.split(",")]
    res = []
    print(f"{'d':>3} {'y':>3} {'N_y exacto':>11} {'log N':>8} {'pred':>8} {'desvio':>8}",
          flush=True)
    for d in (max(2, (m - 3) // 2), max(2, m // 4)):
        for s in range(args.muestras):
            adj, b = spread1_graph(m, d, rng)
            if adj is None:
                continue
            p = sum(adj[v].bit_count() for v in range(m)) / (m * (m - 1))
            for y in ys:
                N = cuenta_exacta(adj, m, y)
                pred = prediccion(m, y, p)
                lg = math.log(N) if N else float("-inf")
                res.append({"m": m, "d": d, "y": y, "N": N,
                            "log_N": None if N == 0 else round(lg, 2),
                            "pred": round(pred, 2),
                            "desvio": None if N == 0 else round(lg - pred, 2)})
                save(args.out, res)
                print(f"{d:3} {y:3} {N:11} "
                      f"{(f'{lg:8.2f}' if N else '    -inf')} {pred:8.2f} "
                      f"{(f'{lg - pred:8.2f}' if N else '    -inf')}", flush=True)
    ds = [r["desvio"] for r in res if r["desvio"] is not None]
    if ds:
        print(f"\ndesvio medio: {sum(ds) / len(ds):+.2f}  "
              f"rango [{min(ds):+.2f}, {max(ds):+.2f}]  (0 = prediccion generica exacta)",
              flush=True)
        print("lectura: desvio ~ 0 en spread 1 => el mecanismo entropico describe la clase",
              flush=True)


if __name__ == "__main__":
    main()
