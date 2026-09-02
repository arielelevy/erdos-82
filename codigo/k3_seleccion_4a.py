"""K3 / (4a): el FACTOR DE SELECCION de la compatibilidad sobre la energia de sesgos.

(4a) (lema_host_casi_regular §7): "la compatibilidad no selecciona j-conjuntos mas que e^{O(j)}":
    Lambda_j := E_{F in F(celda)}[ e_j(F) ] / E_{S uniforme k-set}[ e_j(S) ],   e_j(S) = sum_{J subset S, |J|=j} bias_J^2
con bias_J = (1/m) sum_u prod_{i in J} sigma_ui (crudo, sigma = 1-2A) y la version CENTRADA por columna
(x~_ui = sigma_ui - mean_u sigma_ui, normalizada a varianza 1), que es el objeto de (H2).
Tambien la forma de COLISION: Lambda_col := E_F[P_{u,v}(filas u,v coinciden sobre F)] / E_S[idem]
(= (e_k(S)+1)/2^k con la energia total cruda: es Parseval).

CRITERIOS, FIJADOS ANTES DE MEDIR
 (4a-1) gnp y casi-regular: Lambda_j <= 1,65^j (= e^{0,5 j}) para j = 1..6, en las dos versiones.
 (4a-2) hosts adversarios (v5 m=28/32, alinean; v7frio, no alinea): se reporta; si Lambda_j crece mas
        rapido que e^{0,5j} en los que alinean y no en los otros, la seleccion ES la palanca.
 (4a-3) la forma de colision Lambda_col en [0,7, 1,5] en gnp/casi-regular (la compatibilidad no prefiere
        ni evita las coincidencias de pares de filas sobre F).
Uso: python k3_seleccion_4a.py host.txt [...] [--n 150] [--k 6] [--w 2]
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


def cores(adj, m, a, b, J0, k, w):
    pop = int.bit_count
    resto = [v for v in range(m) if v not in (a, b)]
    libres = [v for v in resto if v not in J0]
    J0mask = sum(1 << v for v in J0)
    out = []
    for combo in itertools.combinations(libres, k - w):
        Fmask = J0mask
        for v in combo:
            Fmask |= 1 << v
        alpha = pop(adj[a] & Fmask); beta = pop(adj[b] & Fmask); delta = alpha - beta
        if delta > 1 or delta < -1:
            continue
        Fv = list(J0) + list(combo)
        D = [pop(adj[u] & Fmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1) for u in Fv]
        cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
        for pa, pb in cand:
            q = alpha + pa
            ok = True; s = 0
            for i in range(k):
                ti = q + 1 - D[i]
                if ti != 0 and ti != 1:
                    ok = False; break
                s += ti
            if ok and s + pa + pb == q + 1:
                out.append(Fv); break
    return out


def energias(sig, F, k):
    """e_j(F) para j=1..k con la matriz sig (m x m, filas u, columnas i)."""
    sub = sig[:, F]                                  # m x k
    e = np.zeros(k + 1)
    for j in range(1, k + 1):
        tot = 0.0
        for J in itertools.combinations(range(k), j):
            tot += (np.prod(sub[:, list(J)], axis=1).mean()) ** 2
        e[j] = tot
    return e


def colision(A, F):
    sub = A[:, F]
    # pares (u,v) con filas iguales sobre F, incluyendo u=v
    keys = {}
    for row in map(tuple, sub):
        keys[row] = keys.get(row, 0) + 1
    m = A.shape[0]
    return sum(c * c for c in keys.values()) / (m * m)


def analizar(nombre, A, cells, k, w, rng):
    m = len(A)
    adj = [sum(int(A[u][v]) << v for v in range(m)) for u in range(m)]
    sig = 1.0 - 2.0 * A
    xt = sig - sig.mean(axis=0, keepdims=True)
    sd = xt.std(axis=0, keepdims=True); sd[sd == 0] = 1.0
    xt = xt / sd
    EF_raw = np.zeros(k + 1); EF_cen = np.zeros(k + 1); nF = 0; col_F = 0.0
    for a, b, J0 in cells:
        for F in cores(adj, m, a, b, J0, k, w):
            EF_raw += energias(sig, F, k); EF_cen += energias(xt, F, k); col_F += colision(A, F); nF += 1
    if nF == 0:
        print(f"{nombre}: sin cores"); return
    EF_raw /= nF; EF_cen /= nF; col_F /= nF
    nS = max(nF, 400)
    ES_raw = np.zeros(k + 1); ES_cen = np.zeros(k + 1); col_S = 0.0
    for _ in range(nS):
        S = rng.sample(range(m), k)
        ES_raw += energias(sig, S, k); ES_cen += energias(xt, S, k); col_S += colision(A, S)
    ES_raw /= nS; ES_cen /= nS; col_S /= nS
    L_raw = EF_raw[1:] / ES_raw[1:]; L_cen = EF_cen[1:] / ES_cen[1:]
    ok1 = all(L_raw[j - 1] <= 1.65 ** j for j in range(1, k + 1)) and all(L_cen[j - 1] <= 1.65 ** j for j in range(1, k + 1))
    print(f"{nombre:>14}: {nF:>6} cores | Lambda_j crudo  j=1..{k}: " + " ".join(f"{x:5.2f}" for x in L_raw)
          + f" | centrado: " + " ".join(f"{x:5.2f}" for x in L_cen)
          + f" | Lambda_col={col_F/col_S:.3f} | (4a-1) {'OK' if ok1 else 'VIOLA'}")
    print(f"{'':>14}  e_j(S unif) crudo: " + " ".join(f"{x:.2e}" for x in ES_raw[1:]) + "  centrado: " + " ".join(f"{x:.2e}" for x in ES_cen[1:]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("hosts", nargs="+")
    ap.add_argument("--n", type=int, default=150)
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
        analizar(os.path.basename(h).replace("_final.txt", "").replace(".txt", ""), leer(h), cells, a.k, a.w, random.Random(a.seed + 5))
    r2 = random.Random(a.seed + 7)
    G = np.zeros((m, m), int)
    for i in range(m):
        for j in range(i + 1, m):
            if r2.random() < 0.5:
                G[i, j] = G[j, i] = 1
    analizar(f"gnp_m{m}_ctrl", G, cells, a.k, a.w, random.Random(a.seed + 5))


if __name__ == "__main__":
    main()
