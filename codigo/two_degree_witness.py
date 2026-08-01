"""Que grado usa el testigo regular en grafos con exactamente 2 grados distintos.

Contexto. (*) dice: un grafo H de orden m cuyo conjunto de grados tiene tamano k cumple
F(H) >= m/g(k). El criterio terminal es k=1 con g(1)=1. El caso k=2 es el primer objetivo
elemental y hay dos casos degenerados ya probados:
  * si no hay aristas entre las dos clases A y B, entonces H[A] es d1-regular y F >= max(a,b);
  * si todos los de A tienen la misma cantidad de vecinos en B, H[A] es regular y F >= a.
Luego el adversario debe hacer el bipartito A-B irregular de los DOS lados.

La reformulacion por borrado total, con T = V \\ S y grado objetivo d1 - s, pide que todo
v en A\\T tenga exactamente s vecinos en T y todo v en B\\T exactamente s+1. Ojo: eso es una
REESCRITURA de F >= |S|, no una relajacion, asi que "testear (**)" es medir F. Lo que si
informa es QUE s usan los testigos optimos:
  * s = 0 es un mecanismo fuerte y chico (todo A-superviviente conserva todos sus vecinos);
  * si los optimos viven en s ~ d1/2, ninguna prueba por mecanismo local chico va a alcanzar.

Este script mide, para cada grafo con exactamente 2 grados distintos:
  F, el grado d* del testigo optimo, s = d1 - d*, y cuanto da el mecanismo s = 0 solo.
Exhaustivo sobre grafos etiquetados hasta m = 7; muestreo mas recocido adversarial arriba.

Guardado incremental en resultados_funsearch/two_degree_witness.json.
"""
import argparse
import json
import math
import os
import time

import numpy as np


class RegularProfile:
    """Para cada grado d, el mayor S inducido d-regular. Vectorizado sobre 2^m."""

    def __init__(self, m):
        self.m = m
        self.subsets = np.arange(1 << m, dtype=np.uint32)
        pc = np.zeros(1 << m, dtype=np.uint8)
        for v in range(m):
            half = 1 << v
            pc[half:2 * half] = pc[:half] + 1
        self.pc = pc
        self.in_s = [((self.subsets >> v) & 1).astype(bool) for v in range(m)]

    def profile(self, adj):
        """dict d -> (tamano maximo, mascara) para cada d con solucion no vacia."""
        m = self.m
        deg = [self.pc[np.bitwise_and(np.uint32(adj[v]), self.subsets)] for v in range(m)]
        out = {}
        for d in range(m):
            ok = np.ones(1 << m, dtype=bool)
            for v in range(m):
                ok &= np.logical_or(~self.in_s[v], deg[v] == d)
            ok[0] = False
            if not ok.any():
                continue
            cand = self.pc[ok]
            k = int(cand.max())
            out[d] = (k, int(self.subsets[ok][int(np.argmax(cand))]))
        return out


def two_classes(adj, m):
    """(d1, d2, a, b) si hay exactamente 2 grados distintos; None si no."""
    ds = sorted({adj[v].bit_count() for v in range(m)})
    if len(ds) != 2:
        return None
    d1, d2 = ds
    a = sum(1 for v in range(m) if adj[v].bit_count() == d1)
    return d1, d2, a, m - a


def cross_edges(adj, m, d1):
    """Aristas entre las dos clases, y si el bipartito es regular de algun lado."""
    A = [v for v in range(m) if adj[v].bit_count() == d1]
    B = [v for v in range(m) if adj[v].bit_count() != d1]
    maskB = 0
    for v in B:
        maskB |= 1 << v
    maskA = 0
    for v in A:
        maskA |= 1 << v
    degA_to_B = {(adj[v] & maskB).bit_count() for v in A}
    degB_to_A = {(adj[v] & maskA).bit_count() for v in B}
    e = sum((adj[v] & maskB).bit_count() for v in A)
    return e, len(degA_to_B) == 1, len(degB_to_A) == 1


def analyse(adj, m, prof):
    info = two_classes(adj, m)
    if info is None:
        return None
    d1, d2, a, b = info
    p = prof.profile(adj)
    if not p:
        return None
    dstar = max(p, key=lambda d: (p[d][0], -d))
    F = p[dstar][0]
    s = d1 - dstar
    s0 = p.get(d1, (0, 0))[0]
    e, regA, regB = cross_edges(adj, m, d1)
    return {"m": m, "d1": d1, "d2": d2, "a": a, "b": b, "F": F, "F_sobre_m": F / m,
            "d_testigo": dstar, "s": s, "s_sobre_d1": (s / d1) if d1 else 0.0,
            "F_con_s0": s0, "s0_alcanza_mitad": s0 >= m / 2,
            "aristas_cruzadas": e, "bipartito_regular_lado_A": regA,
            "bipartito_regular_lado_B": regB,
            "grados": sorted(adj[v].bit_count() for v in range(m))}


def upper_to_adj(code, m):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if code >> k & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def exhaustive(m, prof, report=200000):
    """Todos los grafos etiquetados de orden m con exactamente 2 grados distintos."""
    total = 1 << (m * (m - 1) // 2)
    stats = {"n_grafos": 0, "min_F_sobre_m": 2.0, "peor": None,
             "hist_s": {}, "s0_alcanza_mitad": 0, "cruce_cero": 0,
             "bip_regular_algun_lado": 0}
    t0 = time.time()
    for code in range(total):
        adj = upper_to_adj(code, m)
        r = analyse(adj, m, prof)
        if r is None:
            continue
        stats["n_grafos"] += 1
        stats["hist_s"][r["s"]] = stats["hist_s"].get(r["s"], 0) + 1
        stats["s0_alcanza_mitad"] += int(r["s0_alcanza_mitad"])
        stats["cruce_cero"] += int(r["aristas_cruzadas"] == 0)
        stats["bip_regular_algun_lado"] += int(r["bipartito_regular_lado_A"]
                                               or r["bipartito_regular_lado_B"])
        if r["F_sobre_m"] < stats["min_F_sobre_m"]:
            stats["min_F_sobre_m"] = r["F_sobre_m"]
            stats["peor"] = r
        if code % report == 0 and code:
            el = time.time() - t0
            print(f"    {code}/{total}  min F/m={stats['min_F_sobre_m']:.3f}"
                  f"  {el:.0f}s", flush=True)
    stats["segundos"] = round(time.time() - t0, 1)
    return stats


def random_upper(m, rng):
    """Grafo aleatorio por moneda por par. No usar rng.integers(0, 1<<C(m,2)):
    en m=12 hay 66 pares y 1<<66 se pasa de int64 (ValueError, crash silencioso)."""
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def anneal_min(m, steps, restarts, seed, prof):
    """Recocido adversarial: minimizar F manteniendo exactamente 2 grados distintos."""
    rng = np.random.default_rng(seed)
    pairs = [(i, j) for i in range(m) for j in range(i + 1, m)]
    best = None
    for rep in range(restarts):
        adj, r = None, None
        for _ in range(6000):
            cand = random_upper(m, rng)
            rr = analyse(cand, m, prof)
            if rr:
                adj, r = cand, rr
                break
        if r is None:
            continue
        cur = r["F"]
        loc, loc_r = cur, r
        T0, Tend = max(2.0, 0.12 * m), 0.3
        ratio = (Tend / T0) ** (1.0 / max(1, steps))
        T = T0
        for st in range(steps):
            trial = list(adj)
            for _ in range(1 + int(rng.random() < 0.5)):
                i, j = pairs[int(rng.integers(len(pairs)))]
                trial[i] ^= 1 << j
                trial[j] ^= 1 << i
            rr = analyse(trial, m, prof)
            if rr is None:
                continue
            if rr["F"] <= cur or rng.random() < math.exp(-(rr["F"] - cur) / max(T, 1e-9)):
                adj, cur = trial, rr["F"]
                if cur < loc:
                    loc, loc_r = cur, rr
            T *= ratio
        if best is None or loc_r["F"] < best["F"]:
            best = loc_r
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exhaustive-max", type=int, default=7)
    ap.add_argument("--anneal-max", type=int, default=14)
    ap.add_argument("--pasos", type=int, default=1500)
    ap.add_argument("--reinicios", type=int, default=4)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="resultados_funsearch/two_degree_witness.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    res = {"exhaustivo": {}, "recocido": {}}

    for m in range(4, args.exhaustive_max + 1):
        print(f"=== exhaustivo m={m} ===", flush=True)
        prof = RegularProfile(m)
        st = exhaustive(m, prof)
        res["exhaustivo"][m] = st
        tot = max(1, st["n_grafos"])
        print(f"  m={m}: {st['n_grafos']} grafos con 2 grados; min F/m={st['min_F_sobre_m']:.3f}"
              f"; hist s={dict(sorted(st['hist_s'].items()))}"
              f"; s=0 alcanza m/2 en {100 * st['s0_alcanza_mitad'] / tot:.1f}%"
              f"; cruce cero {100 * st['cruce_cero'] / tot:.1f}%"
              f"; bipartito regular de algun lado {100 * st['bip_regular_algun_lado'] / tot:.1f}%",
              flush=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1)

    for m in range(args.exhaustive_max + 1, args.anneal_max + 1):
        print(f"=== recocido m={m} ===", flush=True)
        prof = RegularProfile(m)
        b = anneal_min(m, args.pasos, args.reinicios, args.seed, prof)
        res["recocido"][m] = b
        if b:
            print(f"  m={m}: min F={b['F']} F/m={b['F_sobre_m']:.3f} s={b['s']}"
                  f" (s/d1={b['s_sobre_d1']:.2f}) F_con_s0={b['F_con_s0']}"
                  f" grados={b['grados']}", flush=True)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1)
    print(f"guardado en {args.out}", flush=True)


if __name__ == "__main__":
    main()
