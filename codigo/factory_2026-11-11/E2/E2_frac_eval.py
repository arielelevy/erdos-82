# E2_frac_eval.py — retención FRACCIONAL ρ* de una unión disjunta H = ⊔ q_i × C_i vista como
# cografón escalonado (cada vértice un átomo de peso 1, sin lazo):
#   ρ* = (1/m) max{ Σ_v x_v : x ∈ [0,1]^V, a ≤ Σ_{u~v} x_u ≤ a + s/2 para todo v con x_v > 0 }
# (a real libre, s = Δ − δ, ventana s/2 SIN piso).  Como los grados son internos a cada componente,
# basta una copia por tipo con peso q_i en el objetivo.  MILP (HiGHS): z_v binaria de soporte.
# También acepta hojas 'l' (átomo con lazo) y 'o' (sin lazo) para cografones de grilla.
# uso: python E2_frac_eval.py "q*cotree" ...
import sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds

def parse(s):
    pos = 0
    def node():
        nonlocal pos
        c = s[pos]
        if c in '1ol':
            pos += 1; return ('L', c == 'l')
        assert c in 'UJ' and s[pos+1] == '('
        pos += 2; ch = [node()]
        while s[pos] == ',':
            pos += 1; ch.append(node())
        assert s[pos] == ')'; pos += 1
        return (c, ch)
    t = node(); assert pos == len(s); return t
def build(t):
    if t[0] == 'L': return np.array([[1.0 if t[1] else 0.0]])
    mats = [build(c) for c in t[1]]
    n = sum(len(m) for m in mats)
    A = np.full((n, n), 1.0 if t[0] == 'J' else 0.0)
    off = 0
    for m in mats:
        k = len(m); A[off:off+k, off:off+k] = m; off += k
    return A

comps = []
for arg in sys.argv[1:]:
    q, t = arg.split("*"); comps.append((int(q), build(parse(t))))
N = sum(len(A) for _, A in comps)
m = sum(q * len(A) for q, A in comps)
degs = np.concatenate([A.sum(1) for _, A in comps])
dmin, dmax = degs.min(), degs.max(); s = dmax - dmin; W = s / 2
BIG = float(len(max((A for _, A in comps), key=len)) + W + 1)
# variables: x (N), z (N), a
nv = 2 * N + 1
c = np.zeros(nv); off = 0
Afull = np.zeros((N, N))
for q, A in comps:
    k = len(A); c[off:off+k] = -q; Afull[off:off+k, off:off+k] = A; off += k
rows = []; lb = []; ub = []
for v in range(N):
    r = np.zeros(nv); r[v] = 1; r[N + v] = -1; rows.append(r); lb.append(-np.inf); ub.append(0)          # x ≤ z
    r = np.zeros(nv); r[:N] = Afull[v]; r[2 * N] = -1; r[N + v] = -BIG; rows.append(r); lb.append(-BIG); ub.append(np.inf)   # deg − a ≥ −BIG(1−z)
    r = np.zeros(nv); r[:N] = Afull[v]; r[2 * N] = -1; r[N + v] = BIG; rows.append(r); lb.append(-np.inf); ub.append(W + BIG)  # deg − a ≤ W + BIG(1−z)
integrality = np.concatenate([np.zeros(N), np.ones(N), [0]])
bounds = Bounds(np.concatenate([np.zeros(2 * N), [0]]), np.concatenate([np.ones(2 * N), [dmax]]))
res = milp(c, constraints=LinearConstraint(np.array(rows), lb, ub), integrality=integrality, bounds=bounds,
           options={"mip_rel_gap": 1e-9, "time_limit": 600})
val = -res.fun
print(f"m={m} tipos={len(comps)} δ={dmin:g} Δ={dmax:g} s={s:g} ventana={W:g}  estado={res.status} ({res.message})")
print(f"masa óptima={val:.6f}  ρ*={val/m:.6f}  cota dual={-res.mip_dual_bound/m:.6f}  a={res.x[2*N]:.4f}")
off = 0
for q, A in comps:
    k = len(A); print("   x =", np.round(res.x[off:off+k], 3)); off += k
