# verificar_C1_energia.py — Lema C1-E: la demanda de energia de (TD) cierra por B_spec.
# (1) mu2 := E_{v!=v'}[corr^2] <= lam_max(SS^T)/m^2  (Frobenius <= lam_max * traza), S = 2A-J
# (2) perfil por capas: F2(t) <= mu2/t^2 (Chebyshev) — mata la zona expuesta de C1
# (3) piso En-K: E_w = sum_{|J|=w} S_J^2 <= C(m,w)*m*(1+lam/m) aprox, w=2,3 (m=20 exhaustivo)
import numpy as np, itertools
from math import comb

rng = np.random.default_rng(82)

def G(m, p):
    U = rng.random((m, m)) < p
    A = np.triu(U, 1)
    return (A + A.T).astype(int)

def union_cliques(m, k):
    A = np.zeros((m, m), int); b = m // k
    for i in range(k):
        A[i*b:(i+1)*b, i*b:(i+1)*b] = 1
    np.fill_diagonal(A, 0)
    return A

def blowup_twins(base_m, g, p=.5):
    A = np.kron(G(base_m, p), np.ones((g, g), int))
    np.fill_diagonal(A, 0)
    return A

def stats(nombre, A):
    m = len(A)
    S = (2*A - 1).astype(float)          # diagonal -1: convencion, ruido O(1/m)
    M = S @ S.T
    corr = M / m
    np.fill_diagonal(corr, 0)
    mu2 = (corr**2).sum() / (m*(m-1))
    lam = np.linalg.eigvalsh(M).max()    # ||S||_op^2
    cota = lam / m**2                    # Lema C1-E: mu2 <= lam/m^2
    pbar = A.sum() / (m*(m-1))
    Bspec = lam / (4*m)                  # ||A-J/2||^2/m si p=1/2
    ok = "OK" if mu2 <= cota + 1e-12 else "VIOLA"
    print(f"{nombre:22s} m={m} p={pbar:.3f} mu2={mu2:.5f} cota={cota:.5f} ratio={mu2/cota:.3f} Bhat={Bspec:.2f} {ok}")
    ac = np.abs(corr[np.triu_indices(m, 1)])
    for t in (0.5, 0.25, 0.125, 0.0625):
        F = ((ac >= t) & (ac < 2*t)).mean()
        chb = min(1, mu2 / t**2)
        tag = "OK" if F <= chb + 1e-12 else "VIOLA"
        print(f"    capa t={t:<7} F2={F:.5f}  Cheb={chb:.5f}  {tag}")

for nombre, A in [("G(200,1/2)", G(200, .5)), ("G(200,0.3)", G(200, .3)),
                  ("union-5-cliques", union_cliques(200, 5)),
                  ("blowup-gemelos 20x10", blowup_twins(20, 10))]:
    stats(nombre, A)

print("\npiso En-K (m=20, exhaustivo):")
for nombre, A in [("G(20,1/2)", G(20, .5)), ("union-4-cliques", union_cliques(20, 4))]:
    m = 20; S = (2*A - 1)
    lam = np.linalg.eigvalsh((S @ S.T).astype(float)).max()
    for w in (2, 3):
        E = 0
        for J in itertools.combinations(range(m), w):
            E += int(S[:, list(J)].prod(axis=1).sum())**2
        piso = comb(m, w) * m
        print(f"  {nombre:18s} w={w}: E_w/(C(m,w)m) = {E/piso:7.2f}   vs 1+lam/m = {1+lam/m:7.2f}")
