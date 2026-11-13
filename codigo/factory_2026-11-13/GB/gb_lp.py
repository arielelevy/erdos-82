"""Gate GB de las herramientas de E (T2, C3, C4, T5, C6 y la dualidad de LP_U).
Instrumento propio: no importa nada de codigo/factory_2026-11-11/E.
LP con scipy.optimize.linprog (HiGHS)."""
import sys, math, itertools, time
import numpy as np
from scipy.optimize import linprog

rng = np.random.default_rng(20261113)


def lp_primal(A, U, W):
    """LP_U(W): max sum p, p in [0,1]^U, c libre, c <= (A_U p)_v <= c + W para v en U."""
    U = list(U); k = len(U)
    AU = A[np.ix_(U, U)].astype(float)
    # variables x = (p_1..p_k, c)
    cost = np.concatenate([-np.ones(k), [0.0]])
    # c - A p <= 0 ;  A p - c <= W
    G1 = np.hstack([-AU, np.ones((k, 1))])
    G2 = np.hstack([AU, -np.ones((k, 1))])
    Aub = np.vstack([G1, G2]); bub = np.concatenate([np.zeros(k), W * np.ones(k)])
    bounds = [(0, 1)] * k + [(None, None)]
    r = linprog(cost, A_ub=Aub, b_ub=bub, bounds=bounds, method="highs")
    assert r.status == 0, r.message
    return -r.fun, r.x[:k]


def lp_dual_R(A, U, W):
    """R_U(W) según E §6, como LP: min (2W-s)Σμ+ + Σ(b-d)μ+ + Σ(d-a)μ- + Σ(α+β)
    s.a. A(μ+ - μ-) + α - β = 1, Σμ+ = Σμ-, todo >= 0."""
    U = list(U); k = len(U)
    AU = A[np.ix_(U, U)].astype(float)
    d = AU.sum(1); a, b = d.min(), d.max(); s = b - a
    cost = np.concatenate([(2 * W - s) + (b - d), (d - a), np.ones(k), np.ones(k)])
    Aeq1 = np.hstack([AU, -AU, np.eye(k), -np.eye(k)])
    Aeq2 = np.concatenate([np.ones(k), -np.ones(k), np.zeros(2 * k)])[None, :]
    Aeq = np.vstack([Aeq1, Aeq2]); beq = np.concatenate([np.ones(k), [0.0]])
    r = linprog(cost, A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * (4 * k), method="highs")
    assert r.status == 0, r.message
    mup, mum = r.x[:k], r.x[k:2 * k]
    return r.fun, mup, mum, d, a, b


def gnp(n, p):
    M = np.triu((rng.random((n, n)) < p).astype(int), 1)
    return M + M.T


def spread_of(A, S):
    S = list(S)
    if not S:
        return 0
    d = A[np.ix_(S, S)].sum(1)
    return int(d.max() - d.min())


def Hr(G, r):
    """H_r(G) = P4[rG, K_r[G], K_r[G], rG]."""
    n = G.shape[0]; N = r * n; m = 4 * N
    A = np.zeros((m, m), dtype=int)
    for part in range(4):
        base = part * N
        for c1 in range(r):
            for c2 in range(r):
                blk = slice(base + c1 * n, base + (c1 + 1) * n), slice(base + c2 * n, base + (c2 + 1) * n)
                if c1 == c2:
                    A[blk] = G
                elif part in (1, 2):
                    A[blk] = 1
    for p1 in range(3):
        A[p1 * N:(p1 + 1) * N, (p1 + 1) * N:(p1 + 2) * N] = 1
        A[(p1 + 1) * N:(p1 + 2) * N, p1 * N:(p1 + 1) * N] = 1
    return A


def bent_Qt(r):
    """Q_t con t = 2^(2r+1): K_t (altos) ∪ I_t (bajos), cruce B_uv = bent(x_u ⊕ x_v) ⊕ y_u ⊕ y_v,
    bent(x) = producto interno de las dos mitades de x (Maiorana–McFarland)."""
    t = 2 ** (2 * r + 1)
    def f(z):
        y = z & 1; x = z >> 1
        lo = x & ((1 << r) - 1); hi = x >> r
        return (bin(lo & hi).count("1") + y) & 1
    m = 2 * t
    A = np.zeros((m, m), dtype=int)
    A[:t, :t] = 1 - np.eye(t, dtype=int)
    for u in range(t):
        for v in range(t):
            if f(u ^ v):
                A[u, t + v] = A[t + v, u] = 1
    return A


def main():
    out = []
    def pr(*x):
        print(*x, flush=True)

    # 1. dualidad primal/dual de LP_U(W) en casos aleatorios
    t0 = time.time(); maxerr = 0.0; ncases = 0; worst = None
    for trial in range(1500):
        n = int(rng.integers(3, 26)); p = float(rng.choice([0.2, 0.5, 0.8]))
        A = gnp(n, p)
        k = int(rng.integers(2, n + 1)); U = sorted(rng.choice(n, size=k, replace=False))
        dU = A[np.ix_(U, U)].sum(1); sU = int(dU.max() - dU.min())
        W = float(rng.choice([0.0, rng.uniform(0, sU + 1), sU / 2, math.floor(sU / 2), float(sU)]))
        P, _ = lp_primal(A, U, W)
        R, *_ = lp_dual_R(A, U, W)
        err = abs(P - (k / 2 + R / 2)); ncases += 1
        if err > maxerr:
            maxerr = err; worst = (n, k, W)
    pr(f"[dualidad] {ncases} casos (n=3..25, U y W al azar): max |LP_U - (k/2+R_U/2)| = {maxerr:.2e} en {worst}  ({time.time()-t0:.1f}s)")

    # 2. h_D <= OPT* = max_U LP_U, y OPT* >= LP_V, exhaustivo sobre U en grafos chicos
    viol = 0; cases = 0; gap_star = []
    for trial in range(60):
        n = int(rng.integers(4, 8)); A = gnp(n, float(rng.choice([0.3, 0.5, 0.7])))
        d = A.sum(1); s = int(d.max() - d.min())
        if s < 2:
            continue
        for D in range(0, s):
            opt = 0.0
            for k in range(1, n + 1):
                for U in itertools.combinations(range(n), k):
                    v, _ = lp_primal(A, U, D); opt = max(opt, v)
            hD = max(len(S) for k in range(0, n + 1) for S in itertools.combinations(range(n), k) if spread_of(A, S) <= D)
            lpv, _ = lp_primal(A, range(n), D)
            cases += 1
            if hD > opt + 1e-9 or lpv > opt + 1e-9:
                viol += 1
    pr(f"[sandwich chico] {cases} pares (G,D), n=4..7: violaciones de h_D <= OPT* o LP_V <= OPT*: {viol}")

    # 3. números de la tabla de E §6: estrella K_{1,39}, Q_t bent t = 8, 32
    m = 40; A = np.zeros((m, m), dtype=int); A[0, 1:] = 1; A[1:, 0] = 1
    d = A.sum(1); s = int(d.max() - d.min())
    R, mup, mum, *_ = lp_dual_R(A, range(m), s / 2); P, _ = lp_primal(A, range(m), s / 2)
    pr(f"[tabla E §6] estrella K_1,39: s={s} LP_V/m={P/m:.4f} R_V/m={R/m:.4f} (autor: 0.5250, 0.0500)")
    for r_, auth in ((1, 0.1250), (2, 0.0312)):
        A = bent_Qt(r_); m = A.shape[0]; d = A.sum(1); s = int(d.max() - d.min())
        R, mup, mum, d_, a_, b_ = lp_dual_R(A, range(m), s / 2); P, _ = lp_primal(A, range(m), s / 2)
        Mm = mup.sum(); cvec = (A @ (mup - mum)) / Mm
        dev = np.abs(cvec - 1 / Mm).sum() / m / (s / m)
        cross = A[:m // 2, m // 2:].sum(1)
        pr(f"[tabla E §6] Q_t bent t={m//2}: m={m} s={s} cruce regular={len(set(cross))==1} ({cross[0]}) "
           f"LP_V/m={P/m:.4f} R_V/m={R/m:.4f} (autor {auth}) sM/m={s*Mm/m:.3f} desv L1 rel={dev:.4f}")
        # C6 (1)-(3) sobre el óptimo
        rho = R / m
        D_ = ((b_ - d_) * mup).sum() + ((d_ - a_) * mum).sum()
        ok1 = (1 - rho) * m - 1e-9 <= s * Mm <= (1 + rho) * m + 1e-9
        ok2 = D_ / Mm <= rho * s / (1 - rho) + 1e-9
        ok3 = np.abs(cvec - 1 / Mm).sum() / m <= rho * s / ((1 - rho) * m) + 1e-9
        pr(f"     C6 (1)(2)(3): {ok1} {ok2} {ok3}")

    # 4. C6 en grafos aleatorios: todas las desigualdades cuando R_V(s/2) <= rho m, rho<1
    bad = 0; tested = 0
    for trial in range(400):
        n = int(rng.integers(5, 40)); A = gnp(n, float(rng.choice([0.1, 0.3, 0.5, 0.9])))
        d = A.sum(1); s = int(d.max() - d.min())
        if s < 1:
            continue
        R, mup, mum, d_, a_, b_ = lp_dual_R(A, range(n), s / 2)
        rho = R / n
        if rho >= 1:
            continue
        tested += 1
        Mm = mup.sum(); D_ = ((b_ - d_) * mup).sum() + ((d_ - a_) * mum).sum()
        cvec = (A @ (mup - mum)) / Mm
        ok = ((1 - rho) * n - 1e-7 <= s * Mm <= (1 + rho) * n + 1e-7 and
              D_ / Mm <= rho * s / (1 - rho) + 1e-7 and
              np.abs(cvec - 1 / Mm).sum() / n <= rho * s / ((1 - rho) * n) + 1e-7 and
              s / ((1 + rho) * n) - 1e-7 <= 1 / Mm <= s / ((1 - rho) * n) + 1e-7)
        bad += (not ok)
    pr(f"[C6 aleatorio] {tested} grafos con R_V/m<1: violaciones {bad}")

    # 5. L1 por muestreo y T2/C3/C4 en H_r(I_n), donde h_D es exacto (C2 T1 (2): max(2N, 2D+2n))
    for (n, r) in ((10, 25), (10, 50)):
        G = np.zeros((n, n), dtype=int); A = Hr(G, r); m = A.shape[0]; N = r * n
        d = A.sum(1); a, b = d.min(), d.max(); s = int(b - a)
        t = math.sqrt(b * math.log(4 * m) / 2); tau = (4 * t + 1) / s
        Dh = s // 2; hD = max(2 * N, 2 * Dh + 2 * n)
        pr(f"[H_r(I_n)] n={n} r={r} m={m} s={s} (fórmula 2N-n={2*N-n}) Δ={b} t={t:.1f} tau={tau:.3f} s>4t+1: {s>4*t+1} h=h_(s/2)={hD}")
        lb = (1 - tau) * m / 2 - math.sqrt(m)
        pr(f"    C3: (1-tau)m/2 - sqrt m = {lb:.1f} <= h = {hD}: {lb <= hD}")
        lpv, _ = lp_primal(A, range(m), s / 2)
        lhs = (1 - tau) * lpv - math.sqrt(m)
        pr(f"    T2 con LP_V<=OPT*: (1-tau)LP_V(s/2) - sqrt m = {lhs:.1f} <= h = {hD}: {lhs <= hD}  (LP_V/m={lpv/m:.4f})")
        # L1: muestreo uniforme con a = (floor(s/2) - 2t)/s
        aa = (Dh - 2 * t) / s; succ = 0; trials = 200; maxdev = 0
        for _ in range(trials):
            X = rng.random(m) < aa; S = np.flatnonzero(X)
            sp = spread_of(A, S)
            ok = (len(S) >= aa * m - math.sqrt(m)) and (sp <= aa * s + 2 * t)
            succ += ok
            dS = A[np.ix_(S, S)].sum(1)
            z = aa * A[np.ix_(S, range(m))].sum(1)
            maxdev = max(maxdev, np.abs(dS - z).max() / t)
        pr(f"    L1 uniforme a={aa:.3f}: éxito conjunto {succ}/{trials} (cota probada > 0.36); max |d_S - z|/t = {maxdev:.2f}")
        # C4: la resistencia a nivel eps con eps tal que h < (1+eps)m/2
        eps = 2 * (hD + 1) / m - 1 + 1e-9
        bound = (s / m) * (1 - tau) / (1 + eps + 2 / math.sqrt(m))
        worst = 9
        for _ in range(300):
            k = int(rng.integers(math.ceil((1 + eps) * m / 2), m + 1))
            Y = rng.choice(m, size=k, replace=False)
            worst = min(worst, spread_of(A, Y) / k / bound)
        # Y estructurados: copias enteras de las puntas/centros
        for j in itertools.product(range(0, r + 1, 5), repeat=4):
            k = n * sum(j)
            if k < (1 + eps) * m / 2:
                continue
            Y = np.concatenate([np.arange(p_ * N, p_ * N + j[p_] * n) for p_ in range(4)])
            worst = min(worst, spread_of(A, Y) / k / bound)
        pr(f"    C4 (eps={eps:.4f}): min Psi(Y)/cota sobre Y muestreados y por copias = {worst:.4f} (debe ser > 1)")


if __name__ == "__main__":
    main()
