"""Lema del lado host, (L-marg) S3.2: el TILT del switching explicito.

Switching entre A1 = {R compat: h_i = 1} y A0 = {R compat: h_i = 0} dentro de una rebanada
(q_F, Delta, p_a fijos): R -> R - x + y con x in R n N(i), u in R\\x BAJO no adyacente a x, e y fuera
de R u N(i) con el patron de x sobre F\\x u {a,b} salvo: bit i apagado, bit u prendido. Preserva las
ventanas de las otras anclas, la de todo R\\{x,u}, la de u (bajo->alto), la de y (= la de x),
e(F) y el conteo. Flip de h_i solo. Conteo doble con patrones uniformes (M/2^{k+1} por patron):

    rho_tilde_i := |A1|/|A0|  ~  rho_free_i  *  TILT ,     TILT := (r - l') * p_int / ( l * (1 - p_int) )
    l  = #bajos en R para R in A1 ,  l' = #bajos en R' para R' in A0 (l' = l - 1 por el conteo),
    p_int = densidad interna de G[R] (prob de que u ~ x),  rho_free = (d-j)(r-j)/((j+1)(M-d-r+j+1)).

CRITERIOS, FIJADOS ANTES DE MEDIR
 (L2-1) sobre (celda, ancla, rebanada) con >= 5 cores en A0 y en A1: regresion de
        y = log(rho_tilde/rho_free) contra x = log TILT (con l, l', p_int medidos en la rebanada):
        corr >= 0,5 y pendiente en [0,5, 1,5]  => el tilt del switching explica la desviacion del
        cociente compatible respecto del libre; lo que queda es la uniformidad de patrones.
 (L2-2) |log TILT| mediana en casi-regular/gnp <= 0,3 (el tilt es O(1) y ~1) y en los que alinean
        se reporta (puede ser tambien ~1: la palanca de grados entra por rho_free, no por el tilt).
 (L2-3) control: la mediana de log(rho_tilde/rho_free) sin tilt (sesgo bruto) se reporta; si ya es
        ~0 con dispersion chica, el paso 3.2 es "casi identidad" y el tilt es una correccion.
Uso: python lema_host_tilt.py host.txt [...] [--n 300]
"""
import argparse
import itertools
import math
import os
import random
from collections import defaultdict

import numpy as np


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.array([[1 if c == '1' else 0 for c in ls[1 + i][:m]] for i in range(m)])
    return np.maximum(A, A.T)


def celda(adj, m, a, b, J0, k, w):
    """Por core compatible: (q, delta, pa, [h_i], [X_i], lows_en_R, aristas_internas_R)."""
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
                hs = [1 if D[i] == q + 1 else 0 for i in range(w)]
                xs = [pop(adj[J0[i]] & Rmask) for i in range(w)]
                lows_R = sum(1 for i in range(w, k) if D[i] == q)
                eR = sum(pop(adj[v] & Rmask) for v in combo) // 2
                out.append((q, delta, pa, hs, xs, lows_R, eR))
                break
    return out


def analizar(nombre, A, cells, k, w):
    m = len(A)
    adj = [sum(int(A[u][v]) << v for v in range(m)) for u in range(m)]
    r = k - w
    Y, X, Ybruto, LT = [], [], [], []
    for a, b, J0 in cells:
        rows = celda(adj, m, a, b, J0, k, w)
        if len(rows) < 10:
            continue
        omega = [v for v in range(m) if v not in (a, b) and v not in J0]
        M = len(omega)
        for i in range(w):
            d = sum(int(A[J0[i]][v]) for v in omega)
            slices = defaultdict(list)
            for (q, dl, pa, hs, xs, lows, eR) in rows:
                slices[(q, dl, pa)].append((hs[i], xs[i], lows, eR))
            for key, lst in slices.items():
                a1 = [t for t in lst if t[0] == 1]
                a0 = [t for t in lst if t[0] == 0]
                if len(a1) < 5 or len(a0) < 5:
                    continue
                j = a0[0][1]                       # valor bajo de la ventana del ancla en la rebanada
                num = (d - j) * (r - j)
                den = (j + 1) * (M - d - r + j + 1)
                if num <= 0 or den <= 0:
                    continue
                rho_free = num / den
                rho_t = len(a1) / len(a0)
                l1 = np.mean([t[2] for t in a1])
                l0 = np.mean([t[2] for t in a0])
                pint = np.mean([t[3] for t in lst]) / (r * (r - 1) / 2)
                if l1 <= 0 or (r - l0) <= 0 or pint <= 0 or pint >= 1:
                    continue
                tilt = (r - l0) * pint / (l1 * (1 - pint))
                Y.append(math.log(rho_t / rho_free)); X.append(math.log(tilt)); Ybruto.append(math.log(rho_t / rho_free))
    Y, X = np.array(Y), np.array(X)
    if len(Y) < 10:
        print(f"{nombre:>14}: pocas rebanadas ({len(Y)})"); return
    corr = np.corrcoef(Y, X)[0, 1]
    slope = np.polyfit(X, Y, 1)[0]
    res = Y - X
    print(f"{nombre:>14}: {len(Y):>4} (celda,ancla,rebanada) | (L2-1) corr={corr:+.3f} pend={slope:+.2f} | "
          f"(L2-3) log(rho~/rho_free): med={np.median(Y):+.3f} sd={Y.std():.3f} | (L2-2) |log TILT| med={np.median(np.abs(X)):.3f} | "
          f"residuo tras tilt: med={np.median(res):+.3f} sd={res.std():.3f}")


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
