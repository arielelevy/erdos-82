"""Lema del lado host, paso 0: DONDE vive la alineacion -- marginal por ancla o correlacion?

Por celda (a,b,J0), sobre los cores compatibles F = J0 u R (k=6, w=2, predicado exacto de
vara_1r_host.py), se registra el bit alto h_i = [deg_F(i)+a_i+b_i == q+1] de cada ancla i.
  b_i     := E_F[(-1)^{h_i}]                      (sesgo MARGINAL del ancla i)
  par     := E_F[(-1)^{h_1+h_2}]                  (el objeto de la vara, w=2)
  prod    := b_1 * b_2                            (lo que daria independencia)
  corr    := par - prod                           (la correlacion entre anclas)
  pred_i  := 1 - 2*p_i,  p_i = |N(i) n Omega| / |Omega|   (prediccion hipergeometrica de 1er orden)

CRITERIOS, FIJADOS ANTES DE MEDIR
 (L0-1) en gnp y casi-regular: corr(b_i, pred_i) sobre anclas >= 0,6 y pendiente en [0,5, 1,5]
        => el sesgo marginal es el termino coherente (1-2p_i), como predice la hipergeometria.
 (L0-2) lam (den^2-ponderado) se descompone: lam_prod := sum #F^2 prod^2 / sum #F^2 contra
        lam := sum #F^2 par^2 / sum #F^2 (mismo objeto que el adversario maximiza, sin
        correccion de piso porque aca #F es exacto). Si en los hosts que ALINEAN
        lam_prod / lam >= 0,7 => la palanca es MARGINAL (grados) y la casi-regularidad sola
        la cierra (paso 1 alcanza). Si <= 0,3 => es CORRELACION entre anclas (lado R) y el
        lema necesita switching/codegrado.
 (L0-3) control: en gnp lam es pequeno y par se reparte entre marginal y correlacion sin
        dominar ninguna (o lam_prod ~ lam si los anclas de gnp ya son casi independientes).
Uso: python lema_host_anclas.py host.txt [--n 300] [--seed 1]   (gnp de control incluido)
"""
import argparse
import itertools
import os
import random

import numpy as np


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.array([[1 if c == '1' else 0 for c in ls[1 + i][:m]] for i in range(m)])
    return np.maximum(A, A.T)


def celda(adj, m, a, b, J0, k, w):
    """Devuelve lista de vectores h (bits altos de las anclas) de los cores compatibles."""
    pop = int.bit_count
    resto = [v for v in range(m) if v not in (a, b)]
    libres = [v for v in resto if v not in J0]
    J0mask = sum(1 << v for v in J0)
    hs = []
    for combo in itertools.combinations(libres, k - w):
        Fmask = J0mask
        for v in combo:
            Fmask |= 1 << v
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
                hs.append([1 if D[i] == q + 1 else 0 for i in range(w)])
                break
    return hs


def analizar(nombre, A, cells, k, w):
    m = len(A)
    adj = [sum(int(A[u][v]) << v for v in range(m)) for u in range(m)]
    B, P, PAR, PROD, NF = [], [], [], [], []
    for a, b, J0 in cells:
        hs = celda(adj, m, a, b, J0, k, w)
        nF = len(hs)
        if nF < 8:
            continue
        H = np.array(hs)
        bi = [np.mean((-1.0) ** H[:, i]) for i in range(w)]
        par = np.mean((-1.0) ** H.sum(1))
        omega = [v for v in range(m) if v not in (a, b) and v not in J0]
        for i in range(w):
            p = sum(A[J0[i]][v] for v in omega) / len(omega)
            B.append(bi[i]); P.append(1 - 2 * p)
        PAR.append(par); PROD.append(np.prod(bi)); NF.append(nF)
    B, P, PAR, PROD, NF = map(np.array, (B, P, PAR, PROD, NF))
    r = np.corrcoef(B, P)[0, 1]
    slope = np.polyfit(P, B, 1)[0]
    w2 = NF.astype(float) ** 2
    lam = (w2 * PAR ** 2).sum() / w2.sum()
    lam_prod = (w2 * PROD ** 2).sum() / w2.sum()
    lam_corr = (w2 * (PAR - PROD) ** 2).sum() / w2.sum()
    e = 1 / (2 * (k - w))
    print(f"{nombre:>14}: {len(NF):>3} celdas | (L0-1) corr(b_i, 1-2p_i)={r:+.3f} pend={slope:+.2f}  "
          f"|b| med={np.median(np.abs(B)):.3f} |1-2p| med={np.median(np.abs(P)):.3f} | "
          f"lam={lam:.4f} (tasa {lam**e:.3f})  lam_prod={lam_prod:.4f}  lam_corr={lam_corr:.4f}  "
          f"lam_prod/lam={lam_prod/lam:.2f}  | |par| med={np.median(np.abs(PAR)):.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hosts", nargs="+")
    ap.add_argument("--n", type=int, default=300)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--w", type=int, default=2)
    a = ap.parse_args()
    A0 = leer(a.hosts[0])
    m = len(A0)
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
