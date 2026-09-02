"""Anatomia POR CELDA de un host ganador del adversario: donde vive la alineacion?
Para N celdas (a,b,J0) al azar computa (via el Julia validado) T por tau y #F, y las cruza con
  - cod_max: max sesgo (H2) firmado entre pares dentro de J0 u {a,b} (casi-gemelos locales)
  - x_bias : |1 - 2|supp(x)|/m| con x = XOR de las filas de J0 (el caracter de la celda)
  - deg_dev: max |deg(v) - (m-1)/2| / m sobre v en J0 u {a,b}
Reporta correlaciones (Spearman) de s = |T|/#F (media sobre tau) con cada una, en el host y en un
gnp de control, y el reparto de la masa sum T^2 - #F por tercios de cod_max.
Uso: python vara_adv_celdas.py host.txt [--n 400] [--seed 1]
"""
import argparse
import os
import random
import subprocess
import sys

import numpy as np

JULIA = "C:/Users/ArielLevy/AppData/Local/Programs/Julia-1.12.6/bin/julia.exe"
AQUI = os.path.dirname(os.path.abspath(__file__))


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.array([[1 if c == '1' else 0 for c in ls[1 + i][:m]] for i in range(m)])
    return np.maximum(A, A.T)


def spearman(x, y):
    rx = np.argsort(np.argsort(x)); ry = np.argsort(np.argsort(y))
    return np.corrcoef(rx, ry)[0, 1]


def analizar(nombre, A, cells, k, w, tmp):
    m = len(A)
    hp = os.path.join(tmp, f"{nombre}_host.txt")
    with open(hp, "w") as f:
        f.write(f"{m}\n")
        for i in range(m):
            f.write("".join(str(x) for x in A[i]) + "\n")
    cp = os.path.join(tmp, f"{nombre}_celdas.txt")
    with open(cp, "w") as f:
        for a, b, J0 in cells:
            f.write(" ".join(str(x) for x in [a, b] + J0) + "\n")
    out = subprocess.run([JULIA, os.path.join(AQUI, "vara_adversario_host.jl"), "validar",
                          "--host", hp, "--celdas", cp, "--k", str(k), "--w", str(w)],
                         capture_output=True, text=True)
    rows = [[int(x) for x in l.split()] for l in out.stdout.strip().splitlines() if l.strip()]
    s, cod, xb, dd, masa, nfs = [], [], [], [], [], []
    for (a, b, J0), r in zip(cells, rows):
        T, nF = r[:4], r[4]
        if nF < 5:
            continue
        s.append(np.mean(np.abs(T)) / nF)
        masa.append(sum(t * t - nF for t in T))
        nfs.append(nF)
        S = J0 + [a, b]
        cod.append(max((m - 2 * int((A[i] != A[j]).sum())) / m for i in S for j in S if i < j))
        x = np.bitwise_xor.reduce(A[J0], axis=0)
        xb.append(abs(1 - 2 * x.sum() / m))
        dd.append(max(abs(A[v].sum() - (m - 1) / 2) / m for v in S))
    s, cod, xb, dd, masa, nfs = map(np.array, (s, cod, xb, dd, masa, nfs))
    lam = masa.sum() / (4 * (nfs ** 2).sum())
    print(f"{nombre:>12}: {len(s)} celdas con #F>=5 | lam={lam:.4f} tasa_lam={max(lam,0)**(1/(2*(k-w))):.3f} | "
          f"rho(s,cod_max)={spearman(s,cod):+.3f}  rho(s,x_bias)={spearman(s,xb):+.3f}  rho(s,deg_dev)={spearman(s,dd):+.3f}")
    q = np.quantile(cod, [1 / 3, 2 / 3])
    for lo, hi, et in ((-9, q[0], "cod_max bajo"), (q[0], q[1], "medio"), (q[1], 9, "alto")):
        sel = (cod > lo) & (cod <= hi)
        l2 = masa[sel].sum() / (4 * (nfs[sel] ** 2).sum()) if sel.any() else 0
        print(f"      {et:>13}: {sel.sum():>3} celdas  cod in ({lo if lo>-9 else '-':>5},{hi if hi<9 else '-':>5}]  lam={l2:+.4f}  s med={np.median(s[sel]):.3f}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("host")
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--w", type=int, default=2)
    a = ap.parse_args()
    A = leer(a.host)
    m = len(A)
    rng = random.Random(a.seed)
    cells = []
    for _ in range(a.n):
        x, y = rng.sample(range(m), 2)
        resto = [v for v in range(m) if v not in (x, y)]
        cells.append((x, y, rng.sample(resto, a.w)))
    tmp = os.path.join(AQUI, "resultados_funsearch", "adv_dicotomia", "celdas_tmp")
    os.makedirs(tmp, exist_ok=True)
    analizar(os.path.basename(a.host).replace("_final.txt", ""), A, cells, a.k, a.w, tmp)
    rng2 = random.Random(a.seed + 99)
    G = np.zeros((m, m), int)
    for i in range(m):
        for j in range(i + 1, m):
            if rng2.random() < 0.5:
                G[i, j] = G[j, i] = 1
    analizar(f"gnp_m{m}_ctrl", G, cells, a.k, a.w, tmp)


if __name__ == "__main__":
    main()
