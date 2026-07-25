import numpy as np
from erdos82_core import random_graph

# GALLAI, derivado: queremos particion V1|V2 con ambos lados de grados pares.
# x = indicador de V1. Si x_v=1 -> deg_{V1}(v) par ; si x_v=0 -> deg_{V2}(v)=d_v-deg_{V1}(v) par.
# Ambas se resumen en:  (Ax)_v = (1+x_v)*d_v  sobre F2  =>  (A + D) x = d,  D=diag(d mod 2).
# LEMA CLAVE: si M es simetrica sobre F2 y delta=diag(M), entonces Mx=delta SIEMPRE tiene solucion.
# Razon:  z^T M z = sum_i M_ii z_i^2 + 2*sum_{i<j} M_ij z_i z_j  =  z^T delta   sobre F2 (el 2 muere).
# Si Mz=0 entonces z^T M z=0, luego z^T delta=0 para todo z in ker(M) => delta perp ker(M) => delta in Im(M).

def f2_solve(M, b):
    M = (M % 2).astype(int).copy(); b = (b % 2).astype(int).copy()
    n = M.shape[0]; aug = np.hstack([M, b.reshape(-1, 1)]) % 2
    piv = []; r = 0
    for c in range(n):
        p = None
        for i in range(r, n):
            if aug[i, c]: p = i; break
        if p is None: continue
        aug[[r, p]] = aug[[p, r]]
        for i in range(n):
            if i != r and aug[i, c]: aug[i] = (aug[i] + aug[r]) % 2
        piv.append(c); r += 1
    for i in range(r, n):
        if aug[i, n] == 1: return None          # inconsistente
    x = np.zeros(n, dtype=int)
    for i, c in enumerate(piv): x[c] = aug[i, n]
    return x

print("1) LEMA: M simetrica sobre F2, delta=diag(M) => Mx=delta siempre soluble")
print("2) IDENTIDAD que lo hace funcionar: z^T M z = z^T delta  (mod 2)")
print("3) Y sobre Z/4 la identidad ADQUIERE un termino: z^T M z = z^T delta + 2*Q(z)")
print()
rng = np.random.default_rng(0)
bad_solve = 0; bad_id2 = 0; z4_fails = 0; tot = 0
for t in range(300):
    n = int(rng.integers(5, 14))
    G = random_graph(n, 0.5, seed=int(rng.integers(10**6)))
    d = G.sum(1)
    M = (G + np.diag(d % 2)) % 2                 # A + D
    delta = np.diag(M).copy()
    tot += 1
    # (1) solubilidad
    x = f2_solve(M, delta)
    if x is None: bad_solve += 1; continue
    # (2) identidad sobre F2 para z al azar
    z = rng.integers(0, 2, n)
    if (z @ M @ z) % 2 != (z @ delta) % 2: bad_id2 += 1
    # (3) sobre Z/4: z^T M z  vs  z^T delta ; deben diferir en 2*Q(z)
    Mz4 = (G + np.diag(d)) % 4
    lhs = (z @ Mz4 @ z) % 4
    Q = sum(Mz4[i, j] * z[i] * z[j] for i in range(n) for j in range(n) if i < j) % 2
    rhs = (z @ np.diag(Mz4).copy() + 2 * Q) % 4
    if lhs != rhs: z4_fails += 1
print(f"  (1) Mx=delta soluble: {tot-bad_solve}/{tot}  (fallos: {bad_solve})")
print(f"  (2) identidad F2  z^T M z = z^T delta: fallos = {bad_id2}")
print(f"  (3) sobre Z/4  z^T M z = z^T delta + 2Q(z): fallos = {z4_fails}")
print()
print("Verificamos ademas que la x hallada da la particion de Gallai:")
ok = 0; tried = 0
for t in range(60):
    n = int(rng.integers(6, 13)); G = random_graph(n, 0.5, seed=int(rng.integers(10**6)))
    d = G.sum(1); M = (G + np.diag(d % 2)) % 2
    x = f2_solve(M, np.diag(M).copy())
    if x is None: continue
    tried += 1
    V1 = [v for v in range(n) if x[v]]; V2 = [v for v in range(n) if not x[v]]
    e1 = (len(V1) == 0) or np.all(G[np.ix_(V1, V1)].sum(1) % 2 == 0)
    e2 = (len(V2) == 0) or np.all(G[np.ix_(V2, V2)].sum(1) % 2 == 0)
    if e1 and e2: ok += 1
print(f"  particiones con AMBOS lados de grados pares: {ok}/{tried}")
