# Verificación independiente del lema de A (consulta c-20261010-a841ea):
# H_r(G) = P4[K_r[G], K_r[G], rG, rG] (B1-A1-A2-B2). Todo S con spread(H[S]) <= floor(s_H/2)
# cumple |S| < 2N+4n. Fuerza bruta exhaustiva sobre todos los S.
import itertools, numpy as np

def grafos(n):
    pares = list(itertools.combinations(range(n), 2))
    vistos = []
    for mask in range(1 << len(pares)):
        A = np.zeros((n, n), dtype=np.int64)
        for i, (u, v) in enumerate(pares):
            if mask >> i & 1:
                A[u, v] = A[v, u] = 1
        yield A

def host(G, r):
    n = len(G); N = r * n
    # bloques: B1=0, A1=1, A2=2, B2=3, cada uno r copias
    M = np.zeros((4 * N, 4 * N), dtype=np.int64)
    def blk(b, c): return slice(b * N + c * n, b * N + (c + 1) * n)
    for b in range(4):
        for c in range(r):
            M[blk(b, c), blk(b, c)] = G
    for b in (1, 2):  # join entre copias dentro de A_i
        for c in range(r):
            for d in range(r):
                if c != d:
                    M[blk(b, c), blk(b, d)] = 1
    for b, c in ((0, 1), (1, 2), (2, 3)):
        M[b * N:(b + 1) * N, c * N:(c + 1) * N] = 1
        M[c * N:(c + 1) * N, b * N:(b + 1) * N] = 1
    return M

def mejor(M):
    m = len(M); d = M.sum(1); D = (d.max() - d.min()) // 2
    best = 0
    idx = np.arange(1 << m, dtype=np.int64)
    for start in range(0, 1 << m, 1 << 20):
        S = idx[start:start + (1 << 20)]
        bits = ((S[:, None] >> np.arange(m)) & 1).astype(np.int64)
        deg = bits @ M
        big = 10 ** 6
        mx = np.where(bits == 1, deg, -big).max(1)
        mn = np.where(bits == 1, deg, big).min(1)
        sz = bits.sum(1)
        ok = (sz > 0) & (mx - mn <= D)
        if ok.any():
            best = max(best, int(sz[ok].max()))
    return best, D

for r, n in ((2, 2), (2, 3), (3, 2)):
    N = r * n
    peor = 0
    for G in grafos(n):
        b, D = mejor(host(G, r))
        cota = 2 * N + 4 * n
        assert b < cota, (r, n, G, b, cota)
        peor = max(peor, b)
    print(f"r={r} n={n} |H|={4*N}: max |S| admisible = {peor}, cota 2N+4n = {2*N+4*n}, retención {peor/(4*N):.4f} < {0.5+1/r:.4f}", flush=True)
