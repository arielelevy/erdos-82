# Frente E. Certificado dual (medidas de contraste) del Teorema 5 / Corolario 6.
#  R_U(W) = min_{sum mu=0} (2W - s_U) M(mu) + D_U(mu) + ||1_U - A_U mu||_1 ,  LP_U(W) = |U|/2 + R_U(W)/2.
# (1) control de la fórmula general con U y W arbitrarios en grafos chicos (primal vs dual, HiGHS);
# (2) tabla R_V(s/2)/m en familias: resistentes (H_r(G), Q_t bent) contra controles (G(n,1/2), bimodal, (J v J) u kJ);
# (3) en H_r(G): soporte de mu+ / mu- y dispersión del contraste c(v) = pi+(N(v)) - pi-(N(v)).
import numpy as np, itertools, sys
from scipy.optimize import linprog
from E_redondeo import Hr, gnp, bimodal
from E_Qt_bent import build
rng = np.random.default_rng(7)
def primal(A, W):
    n = A.shape[0]
    cobj = np.concatenate([-np.ones(n), [0]])
    Aub = np.vstack([np.hstack([A, -np.ones((n, 1))]), np.hstack([-A, np.ones((n, 1))])])
    bub = np.concatenate([np.full(n, W), np.zeros(n)])
    r = linprog(cobj, A_ub=Aub, b_ub=bub, bounds=[(0, 1)]*n + [(None, None)], method="highs")
    assert r.status == 0; return -r.fun
def dual(A, W):
    n = A.shape[0]; d = A.sum(1); a = d.min(); b = d.max(); sU = b - a
    cd = np.concatenate([2*W - sU + b - d, d - a, np.ones(n), np.ones(n)])
    Aeq = np.vstack([np.hstack([A, -A, np.eye(n), -np.eye(n)]), np.concatenate([np.ones(n), -np.ones(n), np.zeros(2*n)])[None, :]])
    beq = np.concatenate([np.ones(n), [0]])
    r = linprog(cd, A_eq=Aeq, b_eq=beq, bounds=[(0, None)]*(4*n), method="highs")
    assert r.status == 0
    mu = r.x[:n] - r.x[n:2*n]
    return r.fun, mu
def control_general():
    tot = 0; mx = 0
    for n in range(4, 9):
        for _ in range(150):
            A = gnp(n, rng.uniform(0.2, 0.8)).astype(float); d = A.sum(1); s = d.max() - d.min()
            if s < 1: continue
            k = rng.integers(2, n+1); U = np.sort(rng.choice(n, k, replace=False)); AU = A[np.ix_(U, U)]
            for W in (s/2, np.floor(s/2), s/3):
                p = primal(AU, W); R, _ = dual(AU, W)
                err = abs(p - (k/2 + R/2)); mx = max(mx, err); tot += 1
                assert err < 1e-7, (n, U, W, p, R)
    print(f"(1) dualidad general LP_U(W)=|U|/2+R_U(W)/2: {tot} casos (U y W arbitrarios), error max {mx:.2e}")
def fila(name, A):
    A = A.astype(float); m = A.shape[0]; d = A.sum(1); s = d.max() - d.min()
    R, mu = dual(A, s/2); M = np.abs(mu).sum()/2
    Dm = ((d.max() - d)*np.clip(mu, 0, None)).sum() + ((d - d.min())*np.clip(-mu, 0, None)).sum()
    c = A @ mu / M if M > 1e-9 else np.zeros(m)
    print(f"{name:28s} m={m:4d} s={int(s):4d}  LP_V/m={(m/2+R/2)/m:.4f}  R/m={R/m:.4f}  sM/m={s*M/m:.3f}  D/R={Dm/max(R,1e-12):.2f}  contraste c(v): media={c.mean():.4f} (s/m={s/m:.4f}) desv.L1 rel={np.abs(c*M-1).mean():.4f}")
    sys.stdout.flush(); return mu
def JJkJ(J, k):
    n = J.shape[0]; O = np.ones((n, n), dtype=np.int8); Z = np.zeros((n, n), dtype=np.int8)
    blocks = [[Z]*(k+2) for _ in range(k+2)]
    for i in range(k+2): blocks[i][i] = J
    blocks[0][1] = O; blocks[1][0] = O
    return np.block(blocks)
if __name__ == "__main__":
    control_general()
    print("(2)/(3) tabla")
    for r in (2, 3, 4, 6, 8):
        G = gnp(5, 0.5); mu = fila(f"H_r(G) r={r} G(5,.5)", Hr(G, r))
        N = r*5
        if r == 4:
            print("     soporte mu+ (centros = índices N..3N-1):", int((mu[N:3*N] > 1e-9).sum()), "de", int((mu > 1e-9).sum()), "| soporte mu- (puntas):", int((mu[:N] < -1e-9).sum() + (mu[3*N:] < -1e-9).sum()), "de", int((mu < -1e-9).sum()))
    for rr in (1, 2, 3): t, B, A = build(rr); fila(f"Q_t bent t={t}", A)
    fila("G(64,1/2)", gnp(64, 0.5)); fila("G(128,1/2)", gnp(128, 0.5)); fila("bimodal 64", bimodal(64)); fila("bimodal 128", bimodal(128))
    J = gnp(8, 0.5); fila("(J v J) u 4J, |J|=8", JJkJ(J, 4))
    star = np.zeros((40, 40), dtype=np.int8); star[0, 1:] = 1; star[1:, 0] = 1; fila("estrella K_1,39", star)
