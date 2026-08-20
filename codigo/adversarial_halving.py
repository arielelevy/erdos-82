"""El experimento DECISIVO de la reduccion por retencion: un solo paso de halving.

La reduccion (nota_reduccion_retencion §2) necesita: todo grafo G tiene un inducido H con
|H| >= r*|G| y spread(H) <= spread(G)/2, con r > 1/2. Iterado log2(n) veces da
f(n) >= n^{1+log2 r}, prediccion del mecanismo r ~ 0.7071; techo condicional 0.841 (gamma=2/3 Medido) — gate 20/08.

⚠ NO confundir con adversarial_retencion.py, que mide la contraccion COMPLETA (a spread 1
de un tiro) — esa version quedo REFUTADA con certificado (m=20: 0.45m). El halving es
mucho mas debil y es lo que la reduccion realmente pide.

Metodo: recocido sobre todos los grafos de orden m (movimiento: voltear una arista),
fitness = ret(G) = max{|S| : spread(G[S]) <= floor(spread(G)/2)} / m, calculado EXACTO por
CP-SAT (variable entera r con ventana {r, ..., r+t}). Se minimiza.

Direccion del solver: solo optimos certificados; timeout descarta el movimiento.

Uso: python adversarial_halving.py --m 24 --pasos 400
"""
import argparse
import math
import os
import random
import time

from ortools.sat.python import cp_model

from half_degree_set import g_np, save


def spread_de(adj, m):
    degs = [adj[v].bit_count() for v in range(m)]
    return max(degs) - min(degs)


def max_spread_leq(adj, m, t, time_limit=30.0, workers=4):
    """(|S| maximo con spread(G[S]) <= t, certificado)."""
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(m)]
    r = mod.NewIntVar(0, m, "r")
    for v in range(m):
        suma = sum(x[u] for u in nbrs[v]) if nbrs[v] else 0
        mod.Add(suma >= r).OnlyEnforceIf(x[v])
        mod.Add(suma <= r + t).OnlyEnforceIf(x[v])
    mod.Maximize(sum(x))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = workers
    st = solver.Solve(mod)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, False
    S = [v for v in range(m) if solver.Value(x[v])]
    mask = 0
    for v in S:
        mask |= 1 << v
    if S:                                   # verificacion a mano
        degs = [(adj[v] & mask).bit_count() for v in S]
        if max(degs) - min(degs) > t:
            return None, False
    return len(S), st == cp_model.OPTIMAL


def retencion_halving(adj, m, time_limit):
    """(ret, spread original, objetivo, certificado)."""
    s0 = spread_de(adj, m)
    obj = s0 // 2
    val, cert = max_spread_leq(adj, m, obj, time_limit)
    if val is None:
        return None, s0, obj, False
    return val / m, s0, obj, cert


def voltear(adj, m, prng):
    i, j = sorted(prng.sample(range(m), 2))
    nuevo = list(adj)
    nuevo[i] ^= 1 << j
    nuevo[j] ^= 1 << i
    return nuevo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=24)
    ap.add_argument("--pasos", type=int, default=400)
    ap.add_argument("--ilp-time", type=float, default=30.0)
    ap.add_argument("--T0", type=float, default=0.08)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    m = args.m
    out = args.out or f"resultados_funsearch/adversarial_halving_m{m}.json"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    prng = random.Random(args.seed)

    adj = g_np(m, 0.5, prng)
    cur, s0, obj, cert = retencion_halving(adj, m, args.ilp_time)
    if not cert:
        print("el inicial no certifico: subir --ilp-time")
        return
    print(f"m={m}: retencion de UN halving (aleatorio) = {cur:.3f}  "
          f"[spread {s0} -> <= {obj}]   umbral 0.500   pred. mecanismo 0.707 / techo cond. 0.841", flush=True)
    mejor, mejor_adj, mejor_info = cur, list(adj), (s0, obj)
    aceptados = descartados = 0
    t0 = time.time()
    for paso in range(args.pasos):
        T = args.T0 * (1 - paso / args.pasos) + 0.005
        cand = voltear(adj, m, prng)
        val, s0c, objc, certc = retencion_halving(cand, m, args.ilp_time)
        if not certc:
            descartados += 1
            continue
        delta = val - cur
        if delta <= 0 or prng.random() < math.exp(-delta / max(T, 1e-9)):
            adj, cur = cand, val
            aceptados += 1
            if cur < mejor:
                mejor, mejor_adj, mejor_info = cur, list(adj), (s0c, objc)
                marca = "   <-- POR DEBAJO DE 0.5" if mejor < 0.5 else ""
                print(f"  paso {paso:4}: NUEVA MINIMA retencion halving = {mejor:.4f}"
                      f"  [spread {s0c} -> {objc}]{marca}", flush=True)
        if paso % 20 == 0:
            save(out, {"m": m, "mejor_retencion_halving": round(mejor, 4),
                       "spread_origen": mejor_info[0], "objetivo": mejor_info[1],
                       "pasos": paso + 1, "aceptados": aceptados,
                       "descartados_timeout": descartados,
                       "upper": [1 if mejor_adj[i] >> j & 1 else 0
                                 for i in range(m) for j in range(i + 1, m)],
                       "segundos": round(time.time() - t0, 1)})
    save(out, {"m": m, "mejor_retencion_halving": round(mejor, 4),
               "spread_origen": mejor_info[0], "objetivo": mejor_info[1],
               "pasos": args.pasos, "aceptados": aceptados,
               "descartados_timeout": descartados,
               "upper": [1 if mejor_adj[i] >> j & 1 else 0
                         for i in range(m) for j in range(i + 1, m)],
               "segundos": round(time.time() - t0, 1)})
    print(f"\nFINAL m={m}: retencion adversarial de un halving = {mejor:.4f}   "
          f"(umbral 0.5; pred. mecanismo 0.707; techo condicional 0.841 — gate 20/08)",
          flush=True)


if __name__ == "__main__":
    main()
