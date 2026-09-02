"""K3 / (CONTEO-PRECISO): la COLA de la energia e(S) = sum_{J subset S, |J|>=2} bias~_J^2 (centrada) sobre
k-conjuntos S uniformes. Las dos rutas de prueba (Fourier de patrones; CLT local k-dim) se rompen en la
misma cola: Markov con (H2) da P(e >= t) <= E[e]/t, polinomial, y hace falta mas.

CRITERIOS, FIJADOS ANTES DE MEDIR
 (T-1) concentracion: cv(e) = sd/media <= 1 en gnp y casi-regular a k=6 y k=8 (m=48, 256).
 (T-2) cola: fraccion de S con e(S) >= 4*media <= 2 % (lo que daria una cola sub-exponencial;
       Markov solo garantiza 25 %).
 (T-3) el 4o momento: E[e^2]/E[e]^2 <= 3 (si ~1+cv^2 con cv<=1).
 (T-4) hosts estructurados (perfil rango 1 eta=0,15 re-centrado por pares; bloques 0,50/0,544): igual lectura;
       si su cola es pesada (>= 10 % sobre 4*media), la cola ES el problema real de (CONTEO-PRECISO).
Uso: python k3_cola_energia.py  (genera sus hosts; --n 3000)
"""
import argparse
import itertools
import random

import numpy as np


def gnp(m, seed, p=0.5):
    rng = np.random.default_rng(seed)
    A = (rng.random((m, m)) < p).astype(int)
    A = np.triu(A, 1); return A + A.T


def perfil(m, seed, eta):
    rng = np.random.default_rng(seed)
    f = 0.5 + eta * (2 * np.arange(m) / (m - 1) - 1); fb = f.mean()
    P = np.clip(np.outer(f, f) / fb, 0, 1)
    A = (rng.random((m, m)) < P).astype(int)
    A = np.triu(A, 1); return A + A.T


def bloques(m, seed):
    rng = np.random.default_rng(seed)
    p = np.where(np.arange(m) < m // 2, 0.50, 0.544)
    P = (p[:, None] + p[None, :]) / 2
    A = (rng.random((m, m)) < P).astype(int)
    A = np.triu(A, 1); return A + A.T


def centrada_pares(A):
    """x~_uv = (A_uv - q^_uv)/sqrt(q^(1-q^)), q^_uv = f_u f_v / fbar (el estimador de HG12)."""
    m = len(A)
    f = A.sum(1) / m; fb = f.mean()
    Q = np.clip(np.outer(f, f) / fb, 1e-6, 1 - 1e-6)
    X = (A - Q) / np.sqrt(Q * (1 - Q))
    np.fill_diagonal(X, 0.0)
    return X


def energia(X, S):
    sub = X[:, S]
    k = len(S)
    tot = 0.0
    for j in range(2, k + 1):
        for J in itertools.combinations(range(k), j):
            tot += np.prod(sub[:, list(J)], axis=1).mean() ** 2
    return tot


def analizar(nombre, A, k, n, seed):
    m = len(A)
    X = centrada_pares(A)
    B = np.linalg.norm(X, 2) ** 2 / m
    rng = random.Random(seed)
    es = np.array([energia(X, rng.sample(range(m), k)) for _ in range(n)])
    mu, sd = es.mean(), es.std()
    frac4 = (es >= 4 * mu).mean()
    m2 = (es ** 2).mean() / mu ** 2
    pred = (2 ** k) * B / m
    print(f"{nombre:>16} m={m:>3} k={k} B_spec={B:5.2f} | E[e]={mu:.4f} (2^k B/m = {pred:.3f}) cv={sd/mu:.2f} "
          f"E[e^2]/E[e]^2={m2:.2f} max/med={es.max()/mu:5.1f} frac>=4med={frac4:.3f} | "
          f"(T-1){'OK' if sd/mu<=1 else 'X'} (T-2){'OK' if frac4<=0.02 else 'X'} (T-3){'OK' if m2<=3 else 'X'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=3000)
    a = ap.parse_args()
    for m, k in ((48, 6), (256, 8)):
        analizar("gnp", gnp(m, 1), k, a.n, 1)
        analizar("perfil0.15", perfil(m, 2, 0.15), k, a.n, 1)
        analizar("bloques", bloques(m, 3), k, a.n, 1)
        analizar("gnp p=0.6", gnp(m, 4, 0.6), k, a.n, 1)


if __name__ == "__main__":
    main()
