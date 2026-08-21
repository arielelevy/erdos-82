import numpy as np

# Test: la conclusion de KSSS Lemma 10.1 (cola de Frobenius a rango bajo = Omega(n^2))
# es compatible SIMULTANEAMENTE con B_spec-defl verdadera y con B_spec-defl falsa.
# Una hipotesis compatible con P y con no-P no puede implicar P.

def hom_greedy(A, reps=40, seed=0):
    rng = np.random.default_rng(seed)
    m = A.shape[0]
    best = 0
    for _ in range(reps):
        for target in (1, 0):
            order = rng.permutation(m)
            S = []
            for v in order:
                if all(A[v, u] == target for u in S):
                    S.append(v)
            best = max(best, len(S))
    return best

def modularity(A):
    d = A.sum(1).astype(float)
    two_e = d.sum()
    return A - np.outer(d, d) / two_e

def report(name, A, C_ram=2.5):
    m = A.shape[0]
    X = modularity(A)
    s = np.linalg.svd(X, compute_uv=False)
    frob2 = (X * X).sum()
    hg = hom_greedy(A)
    cap = C_ram * np.log2(m)
    print(f"\n=== {name}  m={m} ===")
    print(f"  hom_greedy = {hg}   (cap {C_ram}*log2 m = {cap:.1f})  "
          f"{'EN clase (greedy)' if hg <= cap else 'FUERA de clase'}")
    print(f"  ||X||_F^2 / m^2 = {frob2/m**2:.4f}")
    bspec_target = np.sqrt(m) * np.log2(m) ** 2   # O(sqrt(m polylog))
    for r in (0, 1, 2, 4, 8, 16):
        tail = (s[r:] ** 2).sum()
        sig = s[r] if r < len(s) else 0.0
        print(f"  r={r:2d}: cola sum_{{i>r}} sigma^2 = {tail/m**2:.4f}*m^2   "
              f"sigma_{{r+1}} = {sig:8.1f} = {sig/m:.4f}*m = {sig/np.sqrt(m):6.2f}*sqrt(m)"
              f"   B_spec-defl(r) {'OK ' if sig <= bspec_target else 'FALLA'}")
    return s

rng = np.random.default_rng(7)

def gnp(m, p=0.5, seed=1):
    r = np.random.default_rng(seed)
    U = (r.random((m, m)) < p).astype(np.int8)
    A = np.triu(U, 1); A = A + A.T
    return A

def communities(m, dens, seed=2):
    """L bloques iguales; densidad interna dens[i], cruce 0.5."""
    r = np.random.default_rng(seed)
    L = len(dens)
    b = m // L
    lab = np.repeat(np.arange(L), b)
    P = np.full((m, m), 0.5)
    for i in range(L):
        P[np.ix_(lab == i, lab == i)] = dens[i]
    U = (r.random((m, m)) < P).astype(np.int8)
    A = np.triu(U, 1); A = A + A.T
    return A

for m in (1024, 2048):
    report("gnp(1/2)", gnp(m))
    report("2com (dens 3/4, 1/2)", communities(m, [0.75, 0.5]))
    report("12com (dens escalonadas)",
           communities(m, [0.30 + 0.04 * i for i in range(12)]))
