# E2_mezcla.py — resuelve el juego dual de un archivo dualS_<δ>_<s>.txt y construye mezclas
# enteras (uniones disjuntas de componentes conexas) con cociente h/m bajo.
#   t = max_μ min_C Σ_a μ_a g_C(a)/|C|  =  min_mezcla max_a Σ λ_C g_C(a) / Σ λ_C |C|
# uso: python E2_mezcla.py archivo [maxmult]
import sys, re, os, itertools
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog

f = sys.argv[1]
de, s = [int(y) for y in re.findall(r"\d+", os.path.basename(f))][-2:]
D = s // 2
rows = []; desc = []
for line in open(f, encoding="utf-8"):
    a, b = line.split("|")
    rows.append([int(x) for x in a.split()]); desc.append(b.strip())
R = np.array(rows, dtype=float)
n = R[:, 0]; G = R[:, 1:] / n[:, None]
na = G.shape[1]; lo = min(de - D, 0)
c = np.zeros(na + 1); c[-1] = -1
A = np.hstack([-G, np.ones((G.shape[0], 1))])
res = linprog(c, A_ub=A, b_ub=np.zeros(G.shape[0]), A_eq=[list(np.ones(na)) + [0]], b_eq=[1],
              bounds=[(0, None)] * na + [(None, None)], method="highs")
mu = res.x[:na]; t = res.x[-1]
nu = -res.ineqlin.marginals            # pesos (por vértices) de la mezcla óptima
print(f"δ={de} s={s} D={D} filas={len(rows)} orden_max={int(n.max())} t={t:.6f}")
print("  μ:", ", ".join(f"a={lo+i}:{mu[i]:.4f}" for i in range(na) if mu[i] > 1e-7))
act = [i for i in range(len(rows)) if nu[i] > 1e-9]
for i in act:
    print(f"  peso={nu[i]:.5f} n={rows[i][0]} g={rows[i][1:]}  {desc[i]}")

# mezcla entera: multiplicidades λ_i ∝ ν_i/n_i ; búsqueda exhaustiva de multiplicidades chicas
maxmult = int(sys.argv[2]) if len(sys.argv) > 2 else 6
best = None
if len(act) <= 7 and maxmult > 0:
    for lam in itertools.product(range(0, maxmult + 1), repeat=len(act)):
        if sum(lam) == 0: continue
        m = sum(l * rows[i][0] for l, i in zip(lam, act))
        h = max(sum(l * rows[i][1 + j] for l, i in zip(lam, act)) for j in range(na))
        r = Fraction(h, m)
        if best is None or r < best[0] or (r == best[0] and m < best[1]):
            best = (r, m, h, lam)
    r, m, h, lam = best
    print(f"  mejor mezcla entera (mult ≤ {maxmult}): h/m = {h}/{m} = {float(r):.6f}")
    parts = []
    for l, i in zip(lam, act):
        parts += [desc[i]] * l
    print("  cotree: U(" + ",".join(parts) + ")")
    for l, i in zip(lam, act):
        if l: print(f"     {l} × {desc[i]}   (n={rows[i][0]}, g={rows[i][1:]})")
