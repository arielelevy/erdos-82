# E2_dual_lp.py — medida dual sobre posiciones de ventana.
# Para (δ,s): max t  s.a.  Σ_a μ_a g_C(a) ≥ t|C| para todo conexo C con grados en [δ,δ+s].
# Por minimax, E3f en uniones con grados en [δ,δ+s] ⟺ t ≥ 3/5.
import sys, glob, os, re
import numpy as np
from scipy.optimize import linprog
d = sys.argv[1]
for f in sorted(glob.glob(os.path.join(d, "dual_*.txt")), key=lambda x: [int(y) for y in re.findall(r"\d+", os.path.basename(x))]):
    de, s = [int(y) for y in re.findall(r"\d+", os.path.basename(f))]
    R = np.loadtxt(f, ndmin=2)
    if R.size == 0: continue
    n = R[:, 0]; G = R[:, 1:] / n[:, None]
    na = G.shape[1]; D = s // 2
    # variables μ (na), t ; max t
    c = np.zeros(na + 1); c[-1] = -1
    A = np.hstack([-G, np.ones((G.shape[0], 1))]); b = np.zeros(G.shape[0])
    res = linprog(c, A_ub=A, b_ub=b, A_eq=[list(np.ones(na)) + [0]], b_eq=[1], bounds=[(0, None)] * na + [(None, None)])
    mu = res.x[:na]; t = res.x[-1]
    sup = ", ".join(f"a={de - D + i}:{mu[i]:.3f}" for i in range(na) if mu[i] > 1e-6)
    # filas activas
    slack = G @ mu - t
    act = np.where(slack < 1e-7)[0]
    print(f"δ={de} s={s} D={D} filas={G.shape[0]} t={t:.4f}  μ: {sup}  activas={len(act)}")
    for i in act[:6]:
        print("     n=%d g=%s" % (int(n[i]), " ".join(str(int(x)) for x in R[i, 1:])))
