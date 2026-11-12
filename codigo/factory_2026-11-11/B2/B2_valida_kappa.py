# Control cruzado de kappa*: programa fraccional por Charnes-Cooper con HiGHS, por soporte.
#   min om  s.a.  sum x' = 1, 0 <= x' <= tau*w, 0 <= tau <= 1/mu0, (Qx')_i - (Qx')_j <= om   (x' = x/masa, tau = 1/masa)
import sys, numpy as np
from scipy.optimize import linprog
import B2_core as C
def kappa(w, Q, mu0):
    K = len(w); s = C.spread(w, Q); best = np.inf
    for m in range(1, 1 << K):
        U = [i for i in range(K) if (m >> i) & 1]
        if w[U].sum() < mu0 - 1e-12: continue
        k = len(U); QU = Q[np.ix_(U, U)]
        c = np.zeros(k + 3); c[-1] = 1.0                      # x'(k), tau, cc, om
        A = np.vstack([np.hstack([QU, np.zeros((k, 1)), -np.ones((k, 1)), -np.ones((k, 1))]),
                       np.hstack([-QU, np.zeros((k, 1)), np.ones((k, 1)), np.zeros((k, 1))]),
                       np.hstack([np.eye(k), -w[U][:, None], np.zeros((k, 2))])])
        b = np.zeros(3 * k)
        Aeq = np.concatenate([np.ones(k), [0, 0, 0]])[None, :]
        r = linprog(c, A_ub=A, b_ub=b, A_eq=Aeq, b_eq=[1.0], bounds=[(0, None)] * k + [(0, 1 / mu0), (None, None), (0, None)], method="highs")
        if r.status == 0: best = min(best, r.fun)
    return best / s
if __name__ == "__main__":
    mx = 0; n = 0
    for line in open(sys.argv[1]):
        p = line.strip().split(";")
        if len(p) != 6: continue
        K = int(p[0]); w = np.array([float(t) for t in p[1].split(",")]); Q = np.array([float(t) for t in p[2].split(",")]).reshape(K, K)
        mu0 = float(p[3]); e = max(abs(float(p[4]) - kappa(w, Q, mu0)), abs(float(p[5]) - kappa(w, Q, 0.5))); mx = max(mx, e); n += 1
        if e > 1e-6: print("DIFERENCIA", K, e, p[3], p[4], kappa(w, Q, mu0))
    print(f"instancias={n} max|julia - highs|={mx:.2e}")
