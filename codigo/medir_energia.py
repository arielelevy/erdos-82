"""Energia de colisiones Q_s de las columnas (sublema_i_energia_2026-08-08, seccion 5).

Q_s = P( suma de s columnas iid = suma de otras s iid ), columnas chi_u en {0,1}^k
restringidas a un T aleatorio de tamano k. La dicotomia del Teorema 4: si Q_s esta en el
nivel generico gaussiano

    Q_s^gauss = (4*pi*s)^{-k/2} * det(Sigma)^{-1/2},   Sigma = Cov(chi_u)  (codegrees)

los arcos menores no dominan y (EQ) vale; exceso grande => estructura. Aca se computa
Q_s EXACTO (convolucion de la distribucion de columnas) y el cociente Q_s / Q_s^gauss,
sobre los hosts duros (boot64, spread1 certificados m=32/36) y controles G(m,1/2).

Uso:  python medir_energia.py
"""
import json
import math
import random
from collections import Counter

import numpy as np


def rebuild(m, upper):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def gnp_half(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def convolve(dist_a, dist_b):
    out = Counter()
    for xa, pa in dist_a.items():
        for xb, pb in dist_b.items():
            out[tuple(a + b for a, b in zip(xa, xb))] += pa * pb
    return out


def energia(nombre, adj, m, k, seed):
    rng = random.Random(seed)
    T = sorted(rng.sample(range(m), k))
    W = [u for u in range(m) if u not in T]
    M = len(W)
    cols = [tuple((adj[v] >> u) & 1 for v in T) for u in W]

    X = np.array(cols, dtype=float)
    Sigma = np.cov(X.T, bias=True)
    sign, logdet = np.linalg.slogdet(Sigma)
    lam_min = float(np.linalg.eigvalsh(Sigma).min())

    base = Counter()
    for c in cols:
        base[c] += 1.0 / M
    dist = base
    rec = {"grafo": nombre, "m": m, "k": k, "M": M,
           "logdet_Sigma": round(float(logdet), 3) if sign > 0 else None,
           "lam_min": round(lam_min, 4)}
    for s in (1, 2, 3):
        if s > 1:
            dist = convolve(dist, base)
        Qs = sum(p * p for p in dist.values())
        gauss = ((4 * math.pi * s) ** (-k / 2) * math.exp(-0.5 * logdet)
                 if sign > 0 else float("nan"))
        rec[f"Q{s}"] = float(f"{Qs:.3e}")
        rec[f"Q{s}_sobre_gauss"] = round(Qs / gauss, 2) if gauss == gauss else None
    print(rec, flush=True)
    return rec


def main():
    d = "resultados_funsearch"
    res = []
    for f in ("boot64_d29_s1", "boot64_d30_s1"):
        r = json.load(open(f"{d}/{f}.json", encoding="utf-8"))
        for seed in (1, 2):
            res.append(energia(f + f"_T{seed}", rebuild(r["m"], r["upper"]), r["m"], 8,
                               seed))
    cert = json.load(open(f"{d}/spread1_certified.json", encoding="utf-8"))
    for m in (32, 36):
        cands = sorted((rr for rr in cert if rr["m"] == m and "upper" in rr),
                       key=lambda rr: rr["F"])[:1]
        for rr in cands:
            res.append(energia(f"cert_m{m}_F{rr['F']}", rebuild(m, rr["upper"]), m, 8, 1))
    for m in (36, 64):
        res.append(energia(f"gnp_m{m}", gnp_half(m, 101), m, 8, 1))

    with open(f"{d}/medir_energia.json", "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
