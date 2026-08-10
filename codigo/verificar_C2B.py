import itertools, random
import numpy as np

# Verifica: (1) Lema C2-B (biyeccion exacta del switching E u {a,b} -> E u {a',b})
#           (2) identidad de no-vecinos comunes
#           (3) covarianza Cov(deg_S(u),deg_S(v)) ~ (y/4) rho~ - y^2 p^2/m

def ventana1(A, S, a, b):
    """S conjunto (tuple) de tamano y; devuelve True si patron ventana-1 con par deficiente {a,b}."""
    S = list(S)
    deg = {v: sum(A[v][u] for u in S if u != v) for v in S}
    da, db = deg[a], deg[b]
    if da != db:
        return False
    r = da + 1
    for v in S:
        if v in (a, b):
            continue
        if deg[v] != r:
            return False
    return True

def test_biyeccion(m=16, y=5, trials=40, seed=1):
    rng = random.Random(seed)
    fallas = 0
    casos = 0
    tot_pares = 0
    for _ in range(trials):
        A = [[0]*m for _ in range(m)]
        for i in range(m):
            for j in range(i+1, m):
                e = rng.randint(0, 1)
                A[i][j] = A[j][i] = e
        V = range(m)
        # elegir b, y a,a' ambos no adyacentes a b
        for b in V:
            nonadj = [v for v in V if v != b and A[b][v] == 0]
            if len(nonadj) < 2:
                continue
            for a, ap in itertools.combinations(nonadj, 2):
                tot_pares += 1
                if tot_pares % 7 != 0:   # submuestreo para que corra rapido
                    continue
                D = [v for v in V if v not in (a, ap, b) and A[a][v] != A[ap][v]]
                U = [v for v in V if v not in (a, ap, b) and v not in D]
                L, R = set(), set()
                for E in itertools.combinations(U, y-2):
                    if ventana1(A, tuple(E)+(a, b), a, b):
                        L.add(E)
                    if ventana1(A, tuple(E)+(ap, b), ap, b):
                        R.add(E)
                casos += 1
                if L != R:
                    fallas += 1
                    print("FALLA", b, a, ap, sorted(L ^ R)[:3])
    print(f"biyeccion C2-B: casos={casos}  fallas={fallas}")

def test_nonvecinos(m=200, p=0.35, seed=2):
    rng = np.random.default_rng(seed)
    A = (rng.random((m, m)) < p).astype(int)
    A = np.triu(A, 1); A = A + A.T
    d = A.sum(1); pv = d/m
    S = 2*A - 1
    np.fill_diagonal(S, 0)
    peor = 0.0
    for _ in range(300):
        b, bp = rng.integers(0, m, 2)
        if b == bp: continue
        real = sum(1 for v in range(m) if v not in (b, bp) and A[b][v] == 0 and A[bp][v] == 0)
        Dh = int((A[b] != A[bp]).sum())
        beta = 1 - 2*Dh/m
        pred = m*(0.75 - (pv[b]+pv[bp])/2 + beta/4)
        peor = max(peor, abs(real-pred))
    print(f"no-vecinos comunes: max |real - prediccion| = {peor:.1f}  (m={m}, terminos de borde O(1))")

def test_cov(m=400, p=0.5, y=8, seed=3, reps=200000):
    rng = np.random.default_rng(seed)
    A = (rng.random((m, m)) < p).astype(int)
    A = np.triu(A, 1); A = A + A.T
    d = A.sum(1); pv = d/m
    u, v = 0, 1
    degs = []
    for _ in range(reps):
        rest = rng.choice(np.setdiff1d(np.arange(m), [u, v]), y-2, replace=False)
        S = np.concatenate(([u, v], rest))
        degs.append((A[u][S].sum(), A[v][S].sum()))
    degs = np.array(degs, dtype=float)
    cov = np.cov(degs[:, 0], degs[:, 1])[0, 1]
    codeg = int(A[u] @ A[v])
    rho_t = 4*(codeg/m - pv[u]*pv[v])
    pred = (y/4)*rho_t - y*y*pv[u]*pv[v]/m
    print(f"covarianza: medida={cov:+.4f}  prediccion={pred:+.4f}  (sigma^2={y*p*(1-p):.2f})")

if __name__ == "__main__":
    test_biyeccion()
    test_nonvecinos()
    test_cov()
