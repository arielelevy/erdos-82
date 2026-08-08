"""Control de la escala: Q_1 real contra los dos modelos, al crecer k.

Corrige medir_energia.py, que se corrio solo a k=8 y ahi los dos modelos coinciden por
casualidad. Los modelos son:
  * distinctness:  Q_1 = 1/M  (si todas las columnas son distintas, que es lo generico);
  * gaussiano:     Q_1 = (4*pi)^{-k/2} det(Sigma)^{-1/2}   (prediccion CLT local).
Al crecer k, distinctness es PLANO en 1/M y el gaussiano DECAE como const^{-k/2}: si el
gaussiano se desploma por debajo de 1/M, el modelo CLT local no describe el objeto, y el
control de arcos menores por energia (Teorema 4) no dice nada en ese regimen.

Uso:  python energia_vs_k.py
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


def fila(nombre, adj, m, k, seed):
    rng = random.Random(seed)
    T = sorted(rng.sample(range(m), k))
    W = [u for u in range(m) if u not in T]
    M = len(W)
    cols = [tuple((adj[v] >> u) & 1 for v in T) for u in W]
    cnt = Counter(cols)
    Q1 = sum((c / M) ** 2 for c in cnt.values())
    X = np.array(cols, dtype=float)
    Sigma = np.cov(X.T, bias=True)
    sign, logdet = np.linalg.slogdet(Sigma)
    gauss = ((4 * math.pi) ** (-k / 2) * math.exp(-0.5 * logdet)) if sign > 0 else None
    return {"grafo": nombre, "k": k, "M": M, "distintas": len(cnt),
            "Q1": float(f"{Q1:.3e}"), "1_sobre_M": float(f"{1 / M:.3e}"),
            "Q1_sobre_1surM": round(Q1 * M, 3),
            "gauss": float(f"{gauss:.3e}") if gauss else None,
            "Q1_sobre_gauss": round(Q1 / gauss, 3) if gauss else None}


def main():
    d = "resultados_funsearch"
    r = json.load(open(f"{d}/boot64_d29_s1.json", encoding="utf-8"))
    hosts = [("boot64_d29_s1", rebuild(64, r["upper"]), 64),
             ("gnp_m64", gnp_half(64, 101), 64)]
    res = []
    for nombre, adj, m in hosts:
        for k in (4, 6, 8, 10, 12, 14, 16, 20):
            f = fila(nombre, adj, m, k, 1)
            res.append(f)
            print(f, flush=True)
    with open(f"{d}/energia_vs_k.json", "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
