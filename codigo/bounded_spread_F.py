"""Compra algo la dispersion de grados acotada?  min F sobre grafos con spread <= t.

DE DONDE SALE. Medido en pigeonhole_yield.py: dado el conjunto q-modular maximo U con
spread(U) >= q, la clase de grado exacto mas grande D cumple |D| >= |U|/(spread/q + 1) y
conserva el testigo regular optimo en 11 de 13 casos genuinos. Y para v en D,

    deg_{G[D]}(v) = d - |N(v) cap R|,   R = U \\ D

luego  spread(G[D]) <= |R| = |U| - |D|.  La reduccion que los datos sostienen es entonces

    grafo general  -->  grafo de dispersion de grados acotada

(la recursion greedy de pigeonhole esta refutada: halving geometrico, cae a 2 contra F=7).

LA PREGUNTA. Cuanto vale min F sobre grafos con spread(G) = max deg - min deg <= t?
Hay discontinuidad conocida en el extremo: t=0 es regular, luego F = n. Este script mide
cuan rapido se degrada, por annealing adversarial que minimiza F respetando spread <= t.

FALSADOR: si min F sobre spread <= 2 ya es del orden de log n, la dispersion acotada no
compra nada y la reduccion no sirve. Si se queda muy por encima del piso de Ramsey,
la reduccion tiene valor y vale la pena buscarle una prueba.

Referencias de escala impresas en cada fila: (1/2)log2 n es el piso libre garantizado,
2 log2 n es el orden de Ramsey, n^(2/3) es F(G(n,1/2)) segun KSW.

Salida incremental en resultados_funsearch/bounded_spread_F.json.
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np

OUT = "resultados_funsearch/bounded_spread_F.json"


def popcount_table(n):
    p = np.zeros(1 << n, dtype=np.int16)
    for i in range(1, 1 << n):
        p[i] = p[i >> 1] + (i & 1)
    return p


def F_and_floor(adj, n, pc, S):
    """F, omega, alpha de una pasada vectorizada sobre los 2^n subconjuntos."""
    size = pc
    refx = np.full(1 << n, -1, np.int16)
    okx = np.ones(1 << n, dtype=bool)
    for v in range(n):
        inS = ((S >> v) & 1).astype(bool)
        d = pc[adj[v] & S]
        first = inS & (refx < 0)
        refx[first] = d[first]
        cmp_ = inS & ~first
        okx &= ~(cmp_ & (d != refx))
    nonempty = size > 0
    reg = okx & nonempty
    F = int(size[reg].max())
    om = int(size[reg & (refx == size - 1)].max())
    al = int(size[reg & (refx == 0)].max())
    return F, om, al


def spread_of(adj, n):
    ds = [adj[v].bit_count() for v in range(n)]
    return max(ds) - min(ds)


def random_bounded(n, t, rng, tries=4000):
    """Grafo aleatorio con spread <= t: arranca de un d-regular aproximado."""
    d = max(1, min(n - 1, n // 2))
    adj = [0] * n
    # modelo de configuracion tosco y despues arreglo por toggles
    for _ in range(tries):
        i, j = rng.sample(range(n), 2)
        if adj[i] >> j & 1:
            continue
        di, dj = adj[i].bit_count(), adj[j].bit_count()
        if di < d and dj < d:
            adj[i] |= 1 << j
            adj[j] |= 1 << i
        if spread_of(adj, n) <= t and all(a.bit_count() >= 1 for a in adj):
            pass
    # forzar la restriccion borrando de los mas altos
    for _ in range(tries):
        if spread_of(adj, n) <= t:
            break
        ds = [(adj[v].bit_count(), v) for v in range(n)]
        ds.sort()
        lo_v = ds[0][1]
        hi_v = ds[-1][1]
        cand = [u for u in range(n) if (adj[hi_v] >> u & 1) and u != lo_v]
        if not cand:
            break
        u = rng.choice(cand)
        adj[hi_v] ^= 1 << u
        adj[u] ^= 1 << hi_v
        if not (adj[lo_v] >> u & 1) and u != lo_v:
            adj[lo_v] |= 1 << u
            adj[u] |= 1 << lo_v
    return adj


def anneal(n, t, args, rng, pc, S, results, save):
    adj = random_bounded(n, t, rng)
    sp = spread_of(adj, n)
    if sp > t:
        print(f"  n={n} t={t}: no logre construir inicial con spread<=t (sp={sp}), salteo")
        return None
    F, om, al = F_and_floor(adj, n, pc, S)
    cur = F
    best, best_adj, best_info = F, list(adj), (F, om, al)
    t0 = time.time()
    acept = 0

    for step in range(args.steps):
        T = args.t0 * (args.t1 / args.t0) ** (step / max(1, args.steps - 1))
        i, j = rng.sample(range(n), 2)
        adj[i] ^= 1 << j
        adj[j] ^= 1 << i
        if spread_of(adj, n) > t:
            adj[i] ^= 1 << j
            adj[j] ^= 1 << i
            continue
        F2, om2, al2 = F_and_floor(adj, n, pc, S)
        if F2 <= cur or rng.random() < math.exp(-(F2 - cur) / max(T, 1e-9)):
            cur = F2
            acept += 1
            if F2 < best:
                best, best_adj, best_info = F2, list(adj), (F2, om2, al2)
        else:
            adj[i] ^= 1 << j
            adj[j] ^= 1 << i

    Fb, omb, alb = best_info
    rec = {"n": n, "t": t, "F_min": Fb, "omega": omb, "alpha": alb,
           "piso_libre": max(omb, alb),
           "spread_final": spread_of(best_adj, n),
           "grados": sorted(v.bit_count() for v in best_adj),
           "adj": best_adj, "aceptados": acept, "pasos": args.steps,
           "ref_medio_log2n": round(0.5 * math.log2(n), 2),
           "ref_2log2n": round(2 * math.log2(n), 2),
           "ref_n_2_3": round(n ** (2 / 3), 2),
           "segundos": round(time.time() - t0, 1)}
    results.append(rec)
    save()
    print(f"  n={n:3d} t={t}  F_min={Fb:3d}  piso={max(omb,alb):3d}"
          f"  (w={omb},a={alb})  spread={rec['spread_final']}"
          f"  | .5log2n={rec['ref_medio_log2n']:5.2f}  2log2n={rec['ref_2log2n']:5.2f}"
          f"  n^2/3={rec['ref_n_2_3']:5.2f}  F/n={Fb/n:.3f}")
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", type=int, nargs="+", default=[10, 12, 14, 16])
    ap.add_argument("--ts", type=int, nargs="+", default=[1, 2, 3, 4])
    ap.add_argument("--steps", type=int, default=1500)
    ap.add_argument("--restarts", type=int, default=2)
    ap.add_argument("--t0", type=float, default=3.0)
    ap.add_argument("--t1", type=float, default=0.1)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    results = []
    tstart = time.time()

    def save():
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args),
                       "segundos": round(time.time() - tstart, 1),
                       "resultados": results}, fh, indent=1)

    print("min F por annealing adversarial, respetando spread(G) <= t")
    print("(t=0 es regular y da F=n, no se corre)")
    for n in args.ns:
        pc = popcount_table(n)
        S = np.arange(1 << n, dtype=np.int64)
        print(f"\n=== n={n} ===")
        for t in args.ts:
            mejor = None
            for r in range(args.restarts):
                rec = anneal(n, t, args, rng, pc, S, results, save)
                if rec and (mejor is None or rec["F_min"] < mejor):
                    mejor = rec["F_min"]
            if mejor is not None:
                print(f"  -> n={n} t={t}: MINIMO sobre {args.restarts} restarts = {mejor}")

    save()
    print("\n=== TABLA FINAL: min F hallado ===")
    print("  n    t=1  t=2  t=3  t=4   .5log2n  2log2n")
    for n in args.ns:
        fila = []
        for t in args.ts:
            vals = [r["F_min"] for r in results if r["n"] == n and r["t"] == t]
            fila.append(min(vals) if vals else None)
        print(f"  {n:3d}  " + "  ".join(f"{str(x):>3s}" for x in fila)
              + f"    {0.5*math.log2(n):7.2f} {2*math.log2(n):7.2f}")
    print(f"\nguardado en {args.out}  ({round(time.time() - tstart, 1)} s)")


if __name__ == "__main__":
    main()
