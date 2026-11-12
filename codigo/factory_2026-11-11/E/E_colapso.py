# Frente E. Test adversarial del candidato (COLAPSO) a nivel de grafones escalonados (K partes, densidades en [0,1]):
#   «resistencia a nivel eps  =>  existe Y de masa >= 1/2 - C eps con spread(Y) <= C eps s».
# Para (W, w): rho* = retención fraccional exacta (soportes x LP);  chi_mu = min sobre selecciones fraccionales
# de masa >= mu del spread inducido, dividido por s.  Se busca MINIMIZAR rho* y a la vez MAXIMIZAR chi:
# un punto con rho* ~ 1/2 y chi lejos de 0 refuta el candidato (el grafón se realiza por grafos aleatorios por bloques
# y el Teorema 2 transfiere rho* al halving entero).
# Uso: python E_colapso.py TMAX SEED K
import sys, time, numpy as np
from scipy.optimize import linprog
import E_cotree_frac as M
rng = np.random.default_rng(int(sys.argv[2])); TMAX = float(sys.argv[1]); K = int(sys.argv[3])
def chi(W, w, mass):
    L = len(w); deg = W @ w; s = deg.max() - deg.min(); best = 9.0
    for mask in range(1, 1 << L):
        U = [l for l in range(L) if (mask >> l) & 1]
        if w[U].sum() < mass - 1e-12: continue
        k = len(U); WU = W[np.ix_(U, U)]
        # variables x (k), c, omega ; min omega ; c <= WU x <= c + omega ; sum x >= mass
        cobj = np.concatenate([np.zeros(k), [0.0, 1.0]])
        Aub = np.vstack([np.hstack([WU, -np.ones((k, 1)), -np.ones((k, 1))]), np.hstack([-WU, np.ones((k, 1)), np.zeros((k, 1))]),
                         np.concatenate([-np.ones(k), [0.0, 0.0]])[None, :]])
        bub = np.concatenate([np.zeros(2*k), [-mass]])
        r = linprog(cobj, A_ub=Aub, b_ub=bub, bounds=[(0, w[l]) for l in U] + [(None, None), (0, None)], method="highs")
        if r.status == 0 and r.fun < best: best = r.fun
    return best / s
def evalua(W, w):
    P = W - np.diag(np.diag(W)); r, s = M.rho(P, np.diag(W).copy(), w)
    if s < 0.1: return None
    return r, chi(W, w, 0.45), chi(W, w, 0.40), s
def J(v): return (v[0] - 0.5) - 0.25 * min(v[2], 0.4)
t0 = time.time(); gbest = None
while time.time() - t0 < TMAX:
    U = np.triu(rng.random((K, K))); W = U + np.triu(U, 1).T; w = rng.dirichlet(np.ones(K) * 3)
    v = evalua(W, w)
    if v is None: continue
    for it in range(80):
        sg = 0.08 / (1 + it / 20)
        E = np.triu(rng.normal(0, sg, (K, K))); W2 = np.clip(W + E + np.triu(E, 1).T, 0, 1)
        w2 = np.abs(w + rng.normal(0, sg / 2, K)); w2 /= w2.sum()
        v2 = evalua(W2, w2)
        if v2 is not None and J(v2) < J(v) - 1e-9: W, w, v = W2, w2, v2
    if gbest is None or J(v) < J(gbest[0]):
        gbest = (v, W, w)
        print(f"K={K} t={time.time()-t0:5.0f}s rho*={v[0]:.4f} chi(0.45)={v[1]:.4f} chi(0.40)={v[2]:.4f} s={v[3]:.3f} w={np.round(w,3).tolist()} W={np.round(W,3).tolist()}"); sys.stdout.flush()
print("FINAL", gbest[0])
