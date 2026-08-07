"""Alcanza un GREEDY por cores la retencion 0.707 del halving que encuentra CP-SAT?

Por que importa (nota_reduccion_retencion §3bis + el borde del argumento trivial): la
seleccion ALEATORIA da retencion exactamente 1/2 (escala el spread por p y hay que tomar
p = 1/2), o sea el umbral inutil. La medicion adversarial dice que la verdad es ~0.707.
Luego la demostracion no puede ser probabilistica: tiene que ser constructiva. La familia
natural es el PELADO POR CORES, que ademas tiene teoria clasica:

    banda [a, a+t]:  sacar iterativamente los v con deg_S(v) < a  (monotono: un vertice
    que cae por debajo nunca se recupera, porque sacar solo baja grados) -> a-core;
    luego, mientras haya deg > a+t, sacar uno de grado maximo y recorear.

Si el greedy alcanza (o casi) el optimo exacto de CP-SAT, la demostracion del paso de
halving se apoya en teoria de cores y el camino esta despejado.

Uso: python peeling_halving.py --ms 20,24,28 --muestras 4
"""
import argparse
import json
import math
import os
import random

from adversarial_halving import max_spread_leq, spread_de
from half_degree_set import g_np, save
from refute_half import rebuild


def core_banda(adj, m, a, t):
    """Maximo S por pelado con grados inducidos en [a, a+t]. Devuelve lista de vertices."""
    dentro = [True] * m
    deg = [adj[v].bit_count() for v in range(m)]
    cambio = True
    while cambio:
        cambio = False
        mask = 0
        for v in range(m):
            if dentro[v]:
                mask |= 1 << v
        deg = [(adj[v] & mask).bit_count() if dentro[v] else 0 for v in range(m)]
        # 1) sacar los de grado < a (monotono)
        for v in range(m):
            if dentro[v] and deg[v] < a:
                dentro[v] = False
                cambio = True
        if cambio:
            continue
        # 2) si hay grado > a+t, sacar UNO de grado maximo y recorear
        cand = [v for v in range(m) if dentro[v] and deg[v] > a + t]
        if cand:
            peor = max(cand, key=lambda v: deg[v])
            dentro[peor] = False
            cambio = True
    return [v for v in range(m) if dentro[v]]


def greedy_halving(adj, m, t):
    """Mejor banda: barre a y devuelve (|S| maximo por pelado, a optimo)."""
    mejor, a_opt = 0, None
    for a in range(0, m):
        S = core_banda(adj, m, a, t)
        if not S:
            continue
        mask = 0
        for v in S:
            mask |= 1 << v
        degs = [(adj[v] & mask).bit_count() for v in S]
        if max(degs) - min(degs) > t:      # verificacion a mano
            continue
        if len(S) > mejor:
            mejor, a_opt = len(S), a
    return mejor, a_opt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ms", default="20,24,28")
    ap.add_argument("--muestras", type=int, default=4)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=25.0)
    ap.add_argument("--out", default="resultados_funsearch/peeling_halving.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    res = []
    print(f"{'fuente':16} {'m':>3} {'spread':>6} {'obj':>4} {'greedy':>7} {'exacto':>7} "
          f"{'ret_greedy':>10} {'ret_exacto':>10} {'gap':>5}", flush=True)
    for m in [int(x) for x in args.ms.split(",")]:
        instancias = [("G(m,1/2)", g_np(m, 0.5, prng)) for _ in range(args.muestras)]
        # + el grafo adversarial de la retencion, si existe
        try:
            d = json.load(open(f"resultados_funsearch/adversarial_retencion_m{m}.json",
                               encoding="utf-8"))
            instancias.append(("adversarial", rebuild(m, d["upper"])))
        except Exception:
            pass
        for nombre, adj in instancias:
            s0 = spread_de(adj, m)
            t = s0 // 2
            g, a_opt = greedy_halving(adj, m, t)
            ex, cert = max_spread_leq(adj, m, t, args.time)
            if ex is None:
                continue
            rec = {"fuente": nombre, "m": m, "spread": s0, "objetivo": t,
                   "greedy": g, "exacto": ex, "a_opt": a_opt,
                   "ret_greedy": round(g / m, 4), "ret_exacto": round(ex / m, 4),
                   "gap": ex - g, "certificado": bool(cert)}
            res.append(rec)
            save(args.out, res)
            print(f"{nombre:16} {m:3} {s0:6} {t:4} {g:7} {ex:7} "
                  f"{g / m:10.3f} {ex / m:10.3f} {ex - g:5}", flush=True)
    if res:
        gaps = [r["gap"] for r in res]
        rg = sum(r["ret_greedy"] for r in res) / len(res)
        re_ = sum(r["ret_exacto"] for r in res) / len(res)
        print(f"\ngap medio greedy-vs-exacto: {sum(gaps) / len(gaps):.2f} vertices "
              f"(max {max(gaps)})", flush=True)
        print(f"retencion media: greedy {rg:.3f}  exacto {re_:.3f}  "
              f"(umbral 0.5, techo 0.707)", flush=True)


if __name__ == "__main__":
    main()
