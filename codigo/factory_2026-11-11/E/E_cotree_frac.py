# Frente E. Adversario FRACCIONAL sobre cografos: cotree con L hojas pesadas (clases de gemelos: clique o independiente).
# Retención fraccional exacta  rho*(w) = max_U LP_U / 1, LP_U: max sum x, 0<=x_l<=w_l (l en U), x=0 fuera,
#   c <= deg_l(x) <= c + s/2 para l en U;  deg_l(x) = sum_{j~l} x_j + tipo_l * x_l ;  s = spread de deg(w).
# Es el límite continuo del halving en blow-ups de cografos (error O(L) vértices). Búsqueda local que MINIMIZA rho*.
# Control de poder: la misma búsqueda sobre cocientes NO cografos (P arbitrario) debe bajar hacia 1/2 (familia Q_t / P4).
import numpy as np, sys, time, itertools
from scipy.optimize import linprog
rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
def rho(P, tipo, w):
    L = len(w); M = P + np.diag(tipo)
    deg = M @ w; s = deg.max() - deg.min()
    if s < 1e-9: return 1.0, s
    best = 0.0
    for mask in range(1, 1 << L):
        U = [l for l in range(L) if (mask >> l) & 1]
        if w[U].sum() <= best + 1e-12: continue
        k = len(U); MU = M[np.ix_(U, U)]
        cobj = np.concatenate([-np.ones(k), [0.0]])
        Aub = np.vstack([np.hstack([MU, -np.ones((k, 1))]), np.hstack([-MU, np.ones((k, 1))])])
        bub = np.concatenate([np.full(k, s/2), np.zeros(k)])
        r = linprog(cobj, A_ub=Aub, b_ub=bub, bounds=[(0, w[l]) for l in U] + [(None, None)], method="highs")
        if r.status == 0 and -r.fun > best: best = -r.fun
    return best, s
def cograph_random(L):
    P = np.zeros((L, L))
    for v in range(1, L):
        u = rng.integers(0, v); P[v, :v] = P[u, :v]; P[:v, v] = P[u, :v]
        if rng.random() < 0.5: P[v, u] = P[u, v] = 1
    return P
def general_random(L):
    U = np.triu((rng.random((L, L)) < 0.5).astype(float), 1); return U + U.T
def busca(L, gen, tag, tmax):
    t0 = time.time(); gbest = (9, None)
    while time.time() - t0 < tmax:
        P = gen(L); tipo = (rng.random(L) < 0.5).astype(float); w = rng.dirichlet(np.ones(L))
        cur, s = rho(P, tipo, w)
        if s < 0.05: continue
        for it in range(60):
            w2 = np.abs(w + rng.normal(0, 0.05 / (1 + it/15), L)); w2 /= w2.sum()
            c2, s2 = rho(P, tipo, w2)
            if s2 >= 0.05 and c2 < cur - 1e-9: cur, w, s = c2, w2, s2
        if cur < gbest[0]:
            gbest = (cur, (P.astype(int).tolist(), tipo.astype(int).tolist(), np.round(w, 4).tolist(), round(float(s), 4)))
            print(f"{tag} L={L} t={time.time()-t0:6.0f}s  min rho*={cur:.4f}  (P,tipo,w,s)={gbest[1]}"); sys.stdout.flush()
    print(f"{tag} L={L} FINAL min rho*={gbest[0]:.4f}"); sys.stdout.flush()
if __name__ == "__main__":
    tmax = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    busca(4, general_random, "CONTROL-general", tmax/4)
    busca(5, cograph_random, "COGRAFO", tmax/4)
    busca(6, cograph_random, "COGRAFO", tmax/2)
