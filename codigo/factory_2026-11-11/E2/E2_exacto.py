# E2_exacto.py — certificado en aritmética EXACTA del valor del juego dual para cada archivo
# dualS_<δ>_<s>.txt de un directorio.
#   cota inferior:  t_inf = min_C Σ_a μ_a g_C(a)/|C|        (μ racional, μ ≥ 0, Σμ = 1)
#   cota superior:  t_sup = max_a Σ_C ν_C g_C(a)/|C|        (ν racional, ν ≥ 0, Σν = 1)
# Ambas son válidas para cualquier μ, ν; si coinciden, t = t_inf = t_sup exacto.
# μ, ν salen de resolver exactamente (Fraction) el sistema de la base óptima del LP en flotante;
# si el sistema es singular se racionaliza la solución flotante (las cotas siguen siendo válidas).
import sys, re, os, glob, math
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog

def solve_exact(M, b):
    """Gauss con Fraction; devuelve una solución de M x = b o None."""
    r, c = len(M), len(M[0])
    A = [list(map(Fr, M[i])) + [Fr(b[i])] for i in range(r)]
    piv = []; row = 0
    for col in range(c):
        p = next((i for i in range(row, r) if A[i][col] != 0), None)
        if p is None: continue
        A[row], A[p] = A[p], A[row]
        pv = A[row][col]; A[row] = [x / pv for x in A[row]]
        for i in range(r):
            if i != row and A[i][col] != 0:
                f = A[i][col]; A[i] = [x - f * y for x, y in zip(A[i], A[row])]
        piv.append(col); row += 1
        if row == r: break
    for i in range(row, r):
        if A[i][c] != 0: return None
    x = [Fr(0)] * c
    for i, col in enumerate(piv): x[col] = A[i][c]
    return x

def run(f):
    de, s = [int(y) for y in re.findall(r"\d+", os.path.basename(f))][-2:]
    D = s // 2; lo = min(de - D, 0)
    rows = []; desc = []
    for line in open(f, encoding="utf-8"):
        a, b = line.split("|"); v = [int(x) for x in a.split()]
        rows.append([v[0]] + v[1 - lo:]); desc.append(b.strip())      # se descartan las columnas a < 0 (dominadas por a = 0)
    lo = 0
    R = np.array(rows, dtype=float); n = R[:, 0]; G = R[:, 1:] / n[:, None]; na = G.shape[1]
    c = np.zeros(na + 1); c[-1] = -1
    res = linprog(c, A_ub=np.hstack([-G, np.ones((len(rows), 1))]), b_ub=np.zeros(len(rows)),
                  A_eq=[list(np.ones(na)) + [0]], b_eq=[1], bounds=[(0, None)] * na + [(None, None)], method="highs")
    mu = res.x[:na]; nu = -res.ineqlin.marginals
    S = [j for j in range(na) if mu[j] > 1e-9]; Act = [i for i in range(len(rows)) if nu[i] > 1e-9]
    # primal exacto: incógnitas μ_j (j∈S), t ; ecuaciones: filas activas con igualdad, Σμ = 1
    M = [[Fr(rows[i][1 + j]) for j in S] + [Fr(-rows[i][0])] for i in Act] + [[Fr(1)] * len(S) + [Fr(0)]]
    x = solve_exact(M, [0] * len(Act) + [1])
    if x is None or any(v < 0 for v in x[:-1]):
        x = [Fr(float(mu[j])).limit_denominator(10**6) for j in S]; tot = sum(x); x = [v / tot for v in x] + [None]
    def tinf(vals):
        return min(sum(v * rows[i][1 + j] for v, j in zip(vals, S)) / rows[i][0] for i in range(len(rows)))
    cand = [x[:-1]]
    for dn in (10**4, 10**6, 10**9):
        z = [Fr(float(mu[j])).limit_denominator(dn) for j in S]; tot = sum(z); cand.append([v / tot for v in z])
    best = max(cand, key=tinf)
    muE = dict(zip(S, best)); t_inf = tinf(best)
    # dual exacto: incógnitas w_i = ν_i/|C_i| (i∈Act), t ; ecuaciones: columnas de S con igualdad, Σ w_i|C_i| = 1
    M = [[Fr(rows[i][1 + j]) for i in Act] + [Fr(-1)] for j in S] + [[Fr(rows[i][0]) for i in Act] + [Fr(0)]]
    y = solve_exact(M, [0] * len(S) + [1])
    if y is None or any(v < 0 for v in y[:-1]):
        y = [Fr(float(nu[i] / rows[i][0])).limit_denominator(10**6) for i in Act]
        tot = sum(v * rows[i][0] for v, i in zip(y, Act)); y = [v / tot for v in y] + [None]
    def tsup(vals):
        return max(sum(v * rows[i][1 + j] for v, i in zip(vals, Act)) for j in range(na))
    cand = [y[:-1]]
    for dn in (10**4, 10**6, 10**9):
        z = [Fr(float(nu[i] / rows[i][0])).limit_denominator(dn) for i in Act]
        tot = sum(v * rows[i][0] for v, i in zip(z, Act)); cand.append([v / tot for v in z])
    bestw = min(cand, key=tsup)
    wE = dict(zip(Act, bestw)); t_sup = tsup(bestw)
    ok = "EXACTO" if t_inf == t_sup else "intervalo"
    print(f"δ={de} s={s} D={D} filas={len(rows)} orden_max={int(n.max())} 2(δ+s)={2*(de+s)}  "
          f"t_inf={t_inf} ({float(t_inf):.6f})  t_sup={t_sup} ({float(t_sup):.6f})  {ok}")
    print("   μ: " + ", ".join(f"a={lo+j}:{muE[j]}" for j in S))
    # multiplicidades enteras de la mezcla óptima
    den = 1
    for i in Act:
        den = den * wE[i].denominator // math.gcd(den, wE[i].denominator)
    mult = [int(wE[i] * den) for i in Act]
    g = 0
    for q in mult: g = math.gcd(g, q)
    mult = [q // g for q in mult]
    m = sum(q * rows[i][0] for q, i in zip(mult, Act))
    print(f"   mezcla óptima: orden {m}; " + "; ".join(f"{q}×[{desc[i]}]" for q, i in zip(mult, Act)))
    return (de, s, t_inf, t_sup)

if __name__ == "__main__":
    out = []
    files = sorted(glob.glob(os.path.join(sys.argv[1], "dualS_*.txt")),
                   key=lambda x: [int(y) for y in re.findall(r"\d+", os.path.basename(x))])
    for f in files: out.append(run(f))
    print("\nMINIMO de t_inf:", min(out, key=lambda z: z[2]))
