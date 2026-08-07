"""Verificacion numerica del mecanismo DETERMINANTAL (corazon del Teorema A).

La afirmacion (paper §3, Lema 3.3 y consecuencia): con curvaturas locales, la penalizacion
es la forma cuadratica exacta y^T Q_H y con

    Q_H = (1/8)[ (d/a^2 + (k-2-d)/(1-a)^2) I + (1/a^2 - 1/(1-a)^2) A_H ]   sobre y ⊥ 1

y la integral gaussiana se evalua por determinante. Los autovalores son
q_i = (1/8)[d/a^2 + (k-2-d)/(1-a)^2 + (1/a^2 - 1/(1-a)^2) mu_i] con mu_i los de A_H.

Dos cosas a verificar:
 (1) para H TIPICO (regular aleatorio), la media geometrica de los q_i coincide con la
     curvatura IDEAL k/(8 lambda (1-lambda)) salvo o(1) -> el determinante da la mezcla
     ideal para todo H, sin transporte ni estratificacion;
 (2) para el H ADVERSARIAL (union de K_{d,d}, el peor caso espectral), el dano es
     un factor acotado, y el conteo por traza (#{|mu_i| >= eps d} <= 1/(eps^2 lambda))
     lo predice.

Si las dos dan, el mecanismo esta verificado y el Teorema A se apoya en algo solido.
"""
import math
import random

import numpy as np


def regular_aleatorio(k, d, rng, barridos=30):
    """d-regular aleatorio: circulante + intercambios dobles (siempre funciona)."""
    if (k * d) % 2:
        return None
    A = np.zeros((k, k))
    if d % 2 == 0:
        for v in range(k):
            for j in range(1, d // 2 + 1):
                u = (v + j) % k
                A[v, u] = A[u, v] = 1
    else:
        if k % 2:
            return None
        for v in range(k):
            for j in range(1, (d - 1) // 2 + 1):
                u = (v + j) % k
                A[v, u] = A[u, v] = 1
            A[v, (v + k // 2) % k] = A[(v + k // 2) % k, v] = 1
    if A.sum(1).min() != d or A.sum(1).max() != d:
        return None
    E = [(i, j) for i in range(k) for j in range(i + 1, k) if A[i, j]]
    for _ in range(barridos * len(E)):
        (a, b), (c, dd) = rng.sample(E, 2)
        if len({a, b, c, dd}) < 4 or A[a, dd] or A[c, b]:
            continue
        A[a, b] = A[b, a] = 0
        A[c, dd] = A[dd, c] = 0
        A[a, dd] = A[dd, a] = 1
        A[c, b] = A[b, c] = 1
        E.remove((min(a, b), max(a, b)))
        E.remove((min(c, dd), max(c, dd)))
        E.append((min(a, dd), max(a, dd)))
        E.append((min(c, b), max(c, b)))
    return A if A.sum(1).min() == d == A.sum(1).max() else None


def union_kdd(k, d):
    """Union disjunta de K_{d,d}: el peor caso espectral (mu = -d con multiplicidad k/2d)."""
    if k % (2 * d):
        return None
    A = np.zeros((k, k))
    for b in range(k // (2 * d)):
        off = b * 2 * d
        for i in range(d):
            for j in range(d):
                A[off + i, off + d + j] = A[off + d + j, off + i] = 1
    return A


def analiza(A, k, d, a):
    lam = d / (k - 1)
    ce, cn = 1 / (2 * a ** 2), 1 / (2 * (1 - a) ** 2)
    base = 0.25 * (d * 2 * ce + (k - 2 - d) * 2 * cn) / 2   # (1/8)(d/a^2 + (k-2-d)/(1-a)^2)
    coef = 0.125 * (1 / a ** 2 - 1 / (1 - a) ** 2)
    mu = np.linalg.eigvalsh(A)
    # proyectar fuera del vector de unos: para A d-regular, mu = d corresponde a 1
    idx = np.argsort(np.abs(mu - d))
    mu_perp = np.delete(mu, idx[0])
    q = base + coef * mu_perp
    ideal = k / (8 * lam * (1 - lam))
    logmed = np.mean(np.log(q))
    return {
        "media_geom_q": math.exp(logmed),
        "ideal": ideal,
        "ratio": math.exp(logmed) / ideal,
        "q_min": q.min(), "q_max": q.max(),
        "mu_min": mu_perp.min(), "mu_max": mu_perp.max(),
        "grandes": int((np.abs(mu_perp) >= 0.5 * d).sum()),
        "cota_traza": 1 / (0.25 * lam),
    }


def main():
    rng = random.Random(82)
    print("(1) H TIPICO: la media geometrica de los q_i contra la curvatura ideal\n")
    print(f"{'k':>4} {'d':>4} {'lambda':>7} {'media geom':>11} {'ideal':>9} {'ratio':>7}")
    for k, d in ((60, 20), (100, 33), (140, 46), (200, 66), (300, 100)):
        A = regular_aleatorio(k, d, rng)
        if A is None:
            continue
        a = d / (k - 1)                      # el punto silla es abar = lambda
        r = analiza(A, k, d, a)
        print(f"{k:4} {d:4} {d / (k - 1):7.3f} {r['media_geom_q']:11.2f} "
              f"{r['ideal']:9.2f} {r['ratio']:7.4f}")
    print("\n(2) H ADVERSARIAL (union de K_{d,d}): dano acotado y conteo por traza\n")
    print(f"{'k':>4} {'d':>4} {'ratio':>7} {'|mu|>=d/2':>10} {'cota traza':>11} "
          f"{'q_min/ideal':>12}")
    for k, d in ((60, 10), (100, 10), (120, 20), (200, 25), (300, 30)):
        A = union_kdd(k, d)
        if A is None:
            continue
        a = d / (k - 1)
        r = analiza(A, k, d, a)
        print(f"{k:4} {d:4} {r['ratio']:7.4f} {r['grandes']:10} "
              f"{r['cota_traza']:11.1f} {r['q_min'] / r['ideal']:12.4f}")
    print("\nlectura: ratio ~ 1 en (1) => el determinante da la curvatura IDEAL para H")
    print("tipico, sin transporte. En (2) el ratio se aparta poco y el numero de")
    print("direcciones danadas queda por debajo de la cota por traza.")


if __name__ == "__main__":
    main()
