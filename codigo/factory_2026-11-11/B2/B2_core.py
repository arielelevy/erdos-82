# Frente B2 (COLAPSO). Nucleo: grafon escalonado (w, Q) con K partes.
#   w = masas (suma 1), Q = matriz simetrica real (densidades; el modelo [0,1] es el caso Q en [0,1]).
#   Seleccion x en [0,w]; grado fraccional de la parte i: (Qx)_i (incluye Q_ii x_i).
#   s = rango(Qw).  ventana(x) = max_{supp x}(Qx) - min_{supp x}(Qx).
#   rho*(w,Q)   = max{ sum x : ventana(x) <= s/2 }                      (retencion fraccional del halving)
#   chi_mu(w,Q) = min{ ventana(x) : sum x >= mu } / s                   (spread relativo minimo a masa >= mu)
# Observacion: sumar una constante a Q no cambia ninguna ventana, y multiplicar Q por una constante tampoco cambia
# rho* ni chi. Luego el modelo de densidades en [0,1] con spread chico (P = 1/2 + delta Q) es el modelo Q real.
# Dos instrumentos independientes: (a) enumeracion de soportes + LP (HiGHS), (b) un MILP con indicadores de soporte.
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds

def spread(w, Q):
    d = Q @ w
    return d.max() - d.min()

def _lp_rho_U(w, Q, U, W):
    k = len(U); QU = Q[np.ix_(U, U)]
    c = np.concatenate([-np.ones(k), [0.0]])
    A = np.vstack([np.hstack([QU, -np.ones((k, 1))]), np.hstack([-QU, np.ones((k, 1))])])
    b = np.concatenate([np.full(k, W), np.zeros(k)])
    r = linprog(c, A_ub=A, b_ub=b, bounds=[(0, w[i]) for i in U] + [(None, None)], method="highs")
    return (-r.fun, r.x[:k]) if r.status == 0 else (0.0, None)

def rho_enum(w, Q, frac=0.5, ret_x=False):
    """rho* por enumeracion de soportes (ventana <= frac*s)."""
    K = len(w); s = spread(w, Q); best = 0.0; bx = None
    masks = sorted(range(1, 1 << K), key=lambda m: -sum(w[i] for i in range(K) if (m >> i) & 1))
    for m in masks:
        U = [i for i in range(K) if (m >> i) & 1]
        if w[U].sum() <= best + 1e-12: break
        v, x = _lp_rho_U(w, Q, U, frac * s)
        if v > best:
            best = v; bx = np.zeros(K); bx[U] = x
    return (best, bx) if ret_x else best

def chi_enum(w, Q, mu, ret_x=False):
    K = len(w); s = spread(w, Q); best = np.inf; bx = None
    for m in range(1, 1 << K):
        U = [i for i in range(K) if (m >> i) & 1]
        if w[U].sum() < mu - 1e-12: continue
        k = len(U); QU = Q[np.ix_(U, U)]
        c = np.concatenate([np.zeros(k), [0.0, 1.0]])
        A = np.vstack([np.hstack([QU, -np.ones((k, 1)), -np.ones((k, 1))]),
                       np.hstack([-QU, np.ones((k, 1)), np.zeros((k, 1))]),
                       np.concatenate([-np.ones(k), [0.0, 0.0]])[None, :]])
        b = np.concatenate([np.zeros(2 * k), [-mu]])
        r = linprog(c, A_ub=A, b_ub=b, bounds=[(0, w[i]) for i in U] + [(None, None), (0, None)], method="highs")
        if r.status == 0 and r.fun < best:
            best = r.fun; bx = np.zeros(K); bx[U] = r.x[:k]
    return (best / s, bx) if ret_x else best / s

def _bigM(w, Q):
    return 2.0 * float(np.max(np.abs(Q) @ w)) + 1e-9

def rho_milp(w, Q, frac=0.5, ret_x=False):
    K = len(w); s = spread(w, Q); W = frac * s; M = _bigM(w, Q)
    # variables: x(K), z(K), c
    n = 2 * K + 1
    cost = np.zeros(n); cost[:K] = -1.0
    I = np.eye(K); Z = np.zeros((K, K)); o = np.ones((K, 1))
    A = np.vstack([np.hstack([I, -np.diag(w), 0 * o]),          # x_i - w_i z_i <= 0
                   np.hstack([Q, M * I, -o]),                    # (Qx)_i - c + M z_i <= W + M
                   np.hstack([-Q, M * I, o])])                   # c - (Qx)_i + M z_i <= M
    ub = np.concatenate([np.zeros(K), np.full(K, W + M), np.full(K, M)])
    lo = np.concatenate([np.zeros(2 * K), [-np.inf]]); hi = np.concatenate([w, np.ones(K), [np.inf]])
    integ = np.concatenate([np.zeros(K), np.ones(K), [0]])
    r = milp(cost, constraints=LinearConstraint(A, -np.inf, ub), bounds=Bounds(lo, hi), integrality=integ,
             options={"mip_rel_gap": 0.0})
    if r.x is None: return (np.nan, None) if ret_x else np.nan
    return (-r.fun, r.x[:K]) if ret_x else -r.fun

def chi_milp(w, Q, mu, ret_x=False):
    K = len(w); s = spread(w, Q); M = _bigM(w, Q)
    # variables: x(K), z(K), c, omega
    n = 2 * K + 2
    cost = np.zeros(n); cost[-1] = 1.0
    I = np.eye(K); o = np.ones((K, 1)); zc = np.zeros((K, 1))
    A = np.vstack([np.hstack([I, -np.diag(w), zc, zc]),
                   np.hstack([Q, M * I, -o, -o]),                # (Qx)_i - c - omega + M z_i <= M
                   np.hstack([-Q, M * I, o, zc]),                # c - (Qx)_i + M z_i <= M
                   np.concatenate([-np.ones(K), np.zeros(K), [0, 0]])[None, :]])
    ub = np.concatenate([np.zeros(K), np.full(K, M), np.full(K, M), [-mu]])
    lo = np.concatenate([np.zeros(2 * K), [-np.inf, 0]]); hi = np.concatenate([w, np.ones(K), [np.inf, np.inf]])
    integ = np.concatenate([np.zeros(K), np.ones(K), [0, 0]])
    r = milp(cost, constraints=LinearConstraint(A, -np.inf, ub), bounds=Bounds(lo, hi), integrality=integ,
             options={"mip_rel_gap": 0.0})
    if r.x is None: return (np.nan, None) if ret_x else np.nan
    return (r.fun / s, r.x[:K]) if ret_x else r.fun / s

def ventana(Q, x, tol=1e-12):
    U = x > tol
    g = Q @ x
    return g[U].max() - g[U].min()

if __name__ == "__main__":
    import time
    rng = np.random.default_rng(1)
    for K in (3, 4, 5, 6, 8):
        errs = []; t1 = t2 = 0.0
        for rep in range(12 if K < 8 else 4):
            A = rng.random((K, K)); Q = np.triu(A) + np.triu(A, 1).T; w = rng.dirichlet(np.ones(K) * 3)
            t = time.time(); a1 = rho_enum(w, Q); a2 = chi_enum(w, Q, 0.45); t1 += time.time() - t
            t = time.time(); b1 = rho_milp(w, Q); b2 = chi_milp(w, Q, 0.45); t2 += time.time() - t
            errs.append(max(abs(a1 - b1), abs(a2 - b2)))
        print(f"K={K} max|enum-milp|={max(errs):.2e}  t_enum={t1:.2f}s t_milp={t2:.2f}s", flush=True)
