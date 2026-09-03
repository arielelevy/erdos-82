"""K3 / (4a-nu) ruta (ii): la COTA DE RAZON por clase atipica, testeada en el host codigo-ventana de A1.

Pregunta (COLAe_A1 §6, COLAe_sintesis §5): para J subset W en el dual del codigo (|bias_J| = 1/2, la clase
atipica que hace fallar (COLA-e)), es  P(W(F) | F contiene J) / P(W(F))  = e^{O(j)} ?  Aca W(F) := G[F] es
ventana-regular (todos los grados internos en {q, q+1} para algun q), k = 6 y 8, sin el par (a,b) (el nucleo de
la propiedad; el predicado completo con (a,b) agrega k+2 bits del mismo genero).

CRITERIOS, FIJADOS ANTES DE MEDIR
 (RZ-1) para J dual (sesgo 1/2), la razon r_J := P(W | F ⊇ J)/P(W) queda en [e^{-0,5 j}, e^{0,5 j}] (j = 4: [0,14, 7,4]).
 (RZ-2) la distribucion de r_J sobre J duales NO se separa de la de J al azar del mismo tamano dentro de W mas que
        un factor 2 en la mediana (si se separa >2x, la clase atipica SI mueve la ventana y hay que cuantificarlo).
 (RZ-3) control: en gnp, r_J sobre J al azar tiene mediana en [0,7, 1,4].
 (RZ-4) escalado k = 6 -> 8: log r_J no crece mas que linealmente en j (j fijo = 4, k crece: razon estable).
Uso: python k3_razon_atipica.py host_cv.txt [--k 6 8] [--nj 25]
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


def ventana(adj, F):
    """G[F] ventana-regular: todos los grados internos en {q, q+1} para algun q."""
    Fmask = 0
    for v in F:
        Fmask |= 1 << v
    degs = [(adj[v] & Fmask).bit_count() for v in F]
    lo = min(degs)
    return max(degs) - lo <= 1


def p_ventana_cond(adj, m, J, k, rng, nmax=60000):
    resto = [v for v in range(m) if v not in J]
    r = k - len(J)
    tot = math.comb(len(resto), r)
    if tot <= nmax:
        combos = itertools.combinations(resto, r)
        n = tot
    else:
        combos = (tuple(rng.sample(resto, r)) for _ in range(nmax))
        n = nmax
    ok = 0
    for c in combos:
        if ventana(adj, list(J) + list(c)):
            ok += 1
    return ok / n


def p_ventana(adj, m, k, rng, n=60000):
    ok = 0
    for _ in range(n):
        if ventana(adj, rng.sample(range(m), k)):
            ok += 1
    return ok / n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("host")
    ap.add_argument("--k", type=int, nargs="+", default=[6, 8])
    ap.add_argument("--nj", type=int, default=25)
    ap.add_argument("--j", type=int, default=4)
    a = ap.parse_args()
    A = leer(a.host); m = len(A); s = m // 2
    adj = [sum(int(A[u][v]) << v for v in range(m)) for u in range(m)]
    sig = 1 - 2 * A
    rng = random.Random(1)
    # J duales: 4-subconjuntos de W = {0..s-1} con |bias| >= 0,4
    W = list(range(s))
    duales, azar = [], []
    for J in itertools.combinations(W, a.j):
        b = abs(np.prod(sig[:, list(J)], axis=1).mean())
        if b >= 0.4:
            duales.append(J)
    print(f"{os.path.basename(a.host)}: m={m} |W|={s}  J duales de tamano {a.j} con |bias|>=0,4: {len(duales)} de {math.comb(s, a.j)}")
    rng.shuffle(duales); duales = duales[:a.nj]
    while len(azar) < a.nj:
        J = tuple(sorted(rng.sample(W, a.j)))
        if abs(np.prod(sig[:, list(J)], axis=1).mean()) < 0.25:
            azar.append(J)
    for k in a.k:
        pw = p_ventana(adj, m, k, rng)
        rd = np.array([p_ventana_cond(adj, m, J, k, rng) / pw for J in duales])
        ra = np.array([p_ventana_cond(adj, m, J, k, rng) / pw for J in azar])
        lim = math.exp(0.5 * a.j)
        ok1 = all((r >= 1 / lim) and (r <= lim) for r in rd)
        sep = np.median(rd) / np.median(ra)
        print(f"  k={k}: P(W)={pw:.4f} | r_J DUALES: med={np.median(rd):.3f} min={rd.min():.3f} max={rd.max():.3f} | "
              f"r_J AZAR: med={np.median(ra):.3f} min={ra.min():.3f} max={ra.max():.3f} | sep med={sep:.2f} | "
              f"(RZ-1) {'OK' if ok1 else 'VIOLA'}  (RZ-2) {'OK' if 0.5 <= sep <= 2 else 'VIOLA'}")


if __name__ == "__main__":
    main()
