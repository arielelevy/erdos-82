"""Lema del lado host, (L-marg): el sesgo MARGINAL de un ancla es el cociente de dos puntos de la
hipergeometrica en el valor CLAVADO?

Para el ancla i de una celda, sobre los cores compatibles: X_i = |N(i) n R| toma dos valores {j_i, j_i+1}
(ventana). Prediccion de primer orden (familia libre: R uniforme de tamano r en Omega):
     rho_i = P(X = j+1)/P(X = j) = (d_i - j)(r - j) / ((j+1)(M - d_i - r + j + 1)),  d_i = |N(i) n Omega|, M = |Omega|
     b_pred_i = (1 - rho_i)/(1 + rho_i)          (E[(-1)^{h}] con h = [X = j+1])
Como j_i puede variar con F (q_F cambia), se promedia la prediccion sobre los F compatibles con el j
observado en cada F. Se compara con b_med_i = E_F[(-1)^{h_i}].

CRITERIOS, FIJADOS ANTES DE MEDIR
 (L1-1) en los hosts que ALINEAN: corr(b_med, b_pred) >= 0,7 y pendiente en [0,7, 1,3]
        => el sesgo marginal ES la hipergeometria en el valor clavado (con d_i y j_i reales): la parte
        (L-marg) del lema se reduce a controlar DONDE cae el valor clavado respecto de la media r*d_i/M,
        y eso es exactamente lo que la casi-regularidad + densidad en rango acotan.
 (L1-2) ademas se reporta la desviacion estandarizada z_i = (j_i - r d_i/M)/sqrt(r d_i/M (1-d_i/M)) del valor
        clavado: en gnp/casi-regular |z| mediana <= 1; en los que alinean se espera |z| grande.
 (L1-3) si (L1-1) FALLA (corr < 0,4): el lado R corre el valor clavado o la ventana de forma que la
        hipergeometria libre no ve => (L-marg) necesita el condicionamiento por la familia compatible.
Uso: python lema_host_marginal.py host.txt [...] [--n 300] [--seed 1]
"""
import argparse
import itertools
import math
import os
import random

import numpy as np


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.array([[1 if c == '1' else 0 for c in ls[1 + i][:m]] for i in range(m)])
    return np.maximum(A, A.T)


def celda(adj, m, a, b, J0, k, w):
    """(h_i, X_i) por ancla y por core compatible."""
    pop = int.bit_count
    resto = [v for v in range(m) if v not in (a, b)]
    libres = [v for v in resto if v not in J0]
    J0mask = sum(1 << v for v in J0)
    out = []
    for combo in itertools.combinations(libres, k - w):
        Rmask = 0
        for v in combo:
            Rmask |= 1 << v
        Fmask = J0mask | Rmask
        alpha = pop(adj[a] & Fmask)
        beta = pop(adj[b] & Fmask)
        delta = alpha - beta
        if delta > 1 or delta < -1:
            continue
        Fv = list(J0) + list(combo)
        D = [pop(adj[u] & Fmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1) for u in Fv]
        cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
        for pa, pb in cand:
            q = alpha + pa
            ok = True
            s = 0
            for i in range(k):
                ti = q + 1 - D[i]
                if ti != 0 and ti != 1:
                    ok = False
                    break
                s += ti
            if ok and s + pa + pb == q + 1:
                out.append([(1 if D[i] == q + 1 else 0, pop(adj[J0[i]] & Rmask)) for i in range(w)])
                break
    return out


def analizar(nombre, A, cells, k, w):
    m = len(A)
    adj = [sum(int(A[u][v]) << v for v in range(m)) for u in range(m)]
    r = k - w
    bm, bp, zs, nfs = [], [], [], []
    for a, b, J0 in cells:
        rows = celda(adj, m, a, b, J0, k, w)
        nF = len(rows)
        if nF < 8:
            continue
        omega = [v for v in range(m) if v not in (a, b) and v not in J0]
        M = len(omega)
        for i in range(w):
            d = sum(int(A[J0[i]][v]) for v in omega)
            hs = np.array([row[i][0] for row in rows])
            xs = np.array([row[i][1] for row in rows])
            js = xs - hs                      # el valor bajo de la ventana de ese core
            preds = []
            for j in js:
                num = (d - j) * (r - j)
                den = (j + 1) * (M - d - r + j + 1)
                rho = num / den if den > 0 and num >= 0 else (float("inf") if den <= 0 else 0.0)
                preds.append((1 - rho) / (1 + rho) if math.isfinite(rho) else -1.0)
            bm.append(np.mean((-1.0) ** hs))
            bp.append(np.mean(preds))
            mu = r * d / M
            sd = math.sqrt(max(r * d / M * (1 - d / M), 1e-9))
            zs.append((np.median(js) + 0.5 - mu) / sd)
            nfs.append(nF)
    bm, bp, zs, nfs = map(np.array, (bm, bp, zs, nfs))
    if len(bm) < 8:
        print(f"{nombre:>14}: pocas celdas"); return
    corr = np.corrcoef(bm, bp)[0, 1]
    slope = np.polyfit(bp, bm, 1)[0]
    print(f"{nombre:>14}: {len(bm):>3} anclas | (L1-1) corr(b_med,b_pred)={corr:+.3f} pend={slope:+.2f} | "
          f"|b_med| med={np.median(np.abs(bm)):.3f} |b_pred| med={np.median(np.abs(bp)):.3f} | "
          f"(L1-2) |z| med={np.median(np.abs(zs)):.2f} p90={np.quantile(np.abs(zs),0.9):.2f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hosts", nargs="+")
    ap.add_argument("--n", type=int, default=300)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--w", type=int, default=2)
    a = ap.parse_args()
    m = len(leer(a.hosts[0]))
    rng = random.Random(a.seed)
    cells = []
    for _ in range(a.n):
        x, y = rng.sample(range(m), 2)
        resto = [v for v in range(m) if v not in (x, y)]
        cells.append((x, y, rng.sample(resto, a.w)))
    for h in a.hosts:
        analizar(os.path.basename(h).replace("_final.txt", "").replace(".txt", ""), leer(h), cells, a.k, a.w)
    rng2 = random.Random(a.seed + 7)
    G = np.zeros((m, m), int)
    for i in range(m):
        for j in range(i + 1, m):
            if rng2.random() < 0.5:
                G[i, j] = G[j, i] = 1
    analizar(f"gnp_m{m}_ctrl", G, cells, a.k, a.w)


if __name__ == "__main__":
    main()
