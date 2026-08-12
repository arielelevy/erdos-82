"""Refina la grilla de K(p) y reporta EN QUE DIRECCION se mueve.

Motivo (2026-08-12): K_p_gnnw.py usa dos grillas que empujan en direcciones OPUESTAS.
  - la de mu es un MAXIMO  -> grilla gruesa SUBESTIMA K  (conservador)
  - la de lambda es un MINIMO (ymax = min_lam ...) -> grilla gruesa SOBREestima ymax
    y por lo tanto SOBREestima K  (OPTIMISTA)
perfil_capas §5 declara la region R como "aproximacion interior (solo puede mejorar)".
Eso es cierto para mu y FALSO para lambda. Si al afinar K baja, delta* baja con el.
"""
import math
import numpy as np


def G(l):
    return (-0.25 * l + 0.03 * l * l + 0.08 * l ** 3) * np.exp(-l)


def logh(l):
    l = np.asarray(l, dtype=float)
    return -np.where(l <= 1, G(l), l * G(1.0 / l)) + l * np.log(l) - (1 + l) * np.log(1 + l)


def K_of(p, lam, mu, chunk=256):
    lo = logh(lam)
    logx = np.log(p) / (1 - mu) + np.log(1 - mu)
    m = logx < 0
    logx, muv = logx[m], mu[m]
    best = -np.inf
    bmu = None
    for i in range(0, logx.size, chunk):
        lx = logx[i:i + chunk]
        logy = np.minimum(((lo[None, :] - lx[:, None]) / lam[None, :]).min(axis=1), 0.0)
        obj = lx + logy + np.log(muv[i:i + chunk])
        j = int(np.argmax(obj))
        if obj[j] > best:
            best, bmu = obj[j], muv[i:i + chunk][j]
    return 2 * math.log(2) / (-best), bmu


if __name__ == "__main__":
    VARA = 1 / math.log2(3.7992)
    lam_rep = np.array([0.05 * i for i in range(1, 200)])
    mu_rep = np.array([i / 100 for i in range(5, 95)])
    niveles = [
        ("repo      ", lam_rep, mu_rep),
        ("x5        ", np.arange(0.01, 12.0, 0.01), np.arange(0.002, 0.999, 0.002)),
        ("x25       ", np.arange(0.005, 20.0, 0.002), np.arange(0.001, 0.9995, 0.0005)),
        ("x100      ", np.arange(0.002, 30.0, 0.0005), np.arange(0.0002, 0.9999, 0.0002)),
    ]
    print(f"vara GNNW = {VARA:.5f}\n")
    print("nivel        " + "".join(f"{p:>10.3f}" for p in (0.50, 0.55, 0.567, 0.60, 0.625, 0.65)))
    base = {}
    for nom, lam, mu in niveles:
        fila = []
        for p in (0.50, 0.55, 0.567, 0.60, 0.625, 0.65):
            k, _ = K_of(p, lam, mu)
            fila.append(k)
            base.setdefault(p, k)
        print(f"{nom}   " + "".join(f"{v:>10.5f}" for v in fila), flush=True)
    print()
    lam, mu = niveles[-1][1], niveles[-1][2]
    for p in (0.50, 0.55, 0.567, 0.60, 0.625, 0.65):
        k, _ = K_of(p, lam, mu)
        d = k - base[p]
        print(f"  p={p:.3f}: repo {base[p]:.5f} -> fino {k:.5f}  ({d:+.5f})  "
              f"{'OPTIMISTA (K baja)' if d < -1e-6 else 'conservador' if d > 1e-6 else 'estable'}")
    lo, hi = 0.45, 0.98
    for _ in range(50):
        mid = (lo + hi) / 2
        if K_of(mid, lam, mu)[0] < VARA:
            lo = mid
        else:
            hi = mid
    print(f"\ncruce K(p) = vara en p ~ {(lo + hi) / 2:.4f}   (K_p_gnnw.py declara ~0.531)")
