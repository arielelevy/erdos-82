# Frente E. (1) Control del LEMA DE SUBMUESTREO: Y subconjunto, tasa a; S ~ Bernoulli(a) dentro de Y.
#   Enunciado: con prob >= 1 - 1/2 - e^-2 > 0:  spread(H[S]) <= a*spr(H[Y]) + 2t,  |S| >= a|Y| - sqrt|Y|,
#   t = sqrt(Delta(H[Y]) ln(4|Y|)/2).   Se mide la frecuencia empírica de éxito y la desviación máxima / t.
# (2) Control de la DUALIDAD: LP(s/2) = m/2 + R/2, R = min_{sum mu=0} D(mu)+||1-A mu||_1 (scipy/HiGHS), grafos chicos.
import numpy as np, math, sys, itertools
from scipy.optimize import linprog
rng = np.random.default_rng(20261111)

def Hr(G, r):   # P4[rG, K_r[G], K_r[G], rG]
    n = G.shape[0]; N = r*n
    rG = np.kron(np.eye(r, dtype=np.int8), G)
    KrG = np.kron(np.ones((r, r), dtype=np.int8) - np.eye(r, dtype=np.int8), np.ones((n, n), dtype=np.int8)) + rG
    J = np.ones((N, N), dtype=np.int8); Z = np.zeros((N, N), dtype=np.int8)
    return np.block([[rG, J, Z, Z], [J, KrG, J, Z], [Z, J, KrG, J], [Z, Z, J, rG]])
def gnp(n, p):
    U = np.triu((rng.random((n, n)) < p).astype(np.int8), 1); return U + U.T
def Qt(t):      # K_t / I_t con cruce circulante t/2-regular
    B = np.zeros((t, t), dtype=np.int8)
    for i in range(t):
        for j in range(t // 2): B[i, (i + j) % t] = 1
    K = np.ones((t, t), dtype=np.int8) - np.eye(t, dtype=np.int8)
    return np.block([[K, B], [B.T, np.zeros((t, t), dtype=np.int8)]])
def bimodal(n):  # dos G(n/2,p) con densidades distintas
    h = n // 2; A = np.zeros((n, n), dtype=np.int8)
    A[:h, :h] = gnp(h, 0.8); A[h:, h:] = gnp(h, 0.2)
    C = (rng.random((h, h)) < 0.5).astype(np.int8); A[:h, h:] = C; A[h:, :h] = C.T
    return A

def control(name, A, trials=200):
    m = A.shape[0]; A32 = A.astype(np.int32)
    for (ylab, Y) in [("V", np.arange(m)), ("Y=60%azar", np.sort(rng.choice(m, int(0.6*m), replace=False)))]:
        AY = A32[np.ix_(Y, Y)]; dY = AY.sum(1); sig = int(dY.max() - dY.min()); k = len(Y)
        t = math.sqrt(dY.max() * math.log(4*k) / 2)
        for a in (0.5, 0.25, 0.75):
            ok = 0; maxdev = 0.0; worst = -1e9
            for _ in range(trials):
                x = (rng.random(k) < a).astype(np.int32)
                dS = AY @ x
                dev = np.abs(dS - a*dY).max(); maxdev = max(maxdev, dev)
                sel = x.astype(bool)
                spr = dS[sel].max() - dS[sel].min()
                good = (spr <= a*sig + 2*t) and (x.sum() >= a*k - math.sqrt(k))
                ok += good; worst = max(worst, spr - a*sig)
            print(f"{name:22s} m={m:5d} {ylab:10s} a={a:.2f} spr(Y)={sig:5d} t={t:7.1f} exito={ok}/{trials} max|dS-a d|/t={maxdev/t:.3f} max(spr(S)-a*spr(Y))/(2t)={worst/(2*t):.3f}")
            sys.stdout.flush()
            assert ok >= trials * 0.36, "frecuencia de éxito por debajo de la cota probada"

def dual_check(nmax=6, muestras=400):
    tot = 0; maxerr = 0.0
    for n in range(3, nmax + 1):
        pairs = list(itertools.combinations(range(n), 2))
        codes = range(1 << len(pairs)) if n <= 5 else rng.integers(0, 1 << len(pairs), size=muestras)
        for code in codes:
            A = np.zeros((n, n))
            for b, (i, j) in enumerate(pairs):
                if (int(code) >> b) & 1: A[i, j] = A[j, i] = 1
            d = A.sum(1); a = d.min(); bb = d.max(); s = bb - a
            if s < 1: continue
            # primal: max sum p ; 0<=p<=1 ; c <= Ap <= c + s/2 (todo V). variables (p, c)
            cobj = np.concatenate([-np.ones(n), [0]])
            Aub = np.vstack([np.hstack([A, -np.ones((n, 1))]), np.hstack([-A, np.ones((n, 1))])])
            bub = np.concatenate([np.full(n, s/2), np.zeros(n)])
            r1 = linprog(cobj, A_ub=Aub, b_ub=bub, bounds=[(0, 1)]*n + [(None, None)], method="highs")
            # dual: variables mu+ (n), mu- (n), alpha (n), beta (n) >=0 ; A(mu+ - mu-) + alpha - beta = 1 ; sum mu+ = sum mu-
            cd = np.concatenate([bb - d, d - a, np.ones(n), np.ones(n)])
            Aeq = np.vstack([np.hstack([A, -A, np.eye(n), -np.eye(n)]), np.concatenate([np.ones(n), -np.ones(n), np.zeros(2*n)])[None, :]])
            beq = np.concatenate([np.ones(n), [0]])
            r2 = linprog(cd, A_eq=Aeq, b_eq=beq, bounds=[(0, None)]*(4*n), method="highs")
            assert r1.status == 0 and r2.status == 0
            err = abs(-r1.fun - (n/2 + r2.fun/2)); maxerr = max(maxerr, err); tot += 1
            assert err < 1e-7, (n, code, -r1.fun, r2.fun)
    print(f"DUALIDAD LP(s/2)=m/2+R/2: {tot} grafos (exhaustivo n<=5, muestra n=6..{nmax}), error max={maxerr:.2e}")

if __name__ == "__main__":
    dual_check(7)
    control("G(n,1/2)", gnp(2000, 0.5))
    control("bimodal", bimodal(2000))
    control("Q_t circulante t=1000", Qt(1000))
    control("H_r(G) r=10,G(50,.5)", Hr(gnp(50, 0.5), 10))
    control("H_r(G) r=25,G(40,.3)", Hr(gnp(40, 0.3), 25))
    print("OK")
