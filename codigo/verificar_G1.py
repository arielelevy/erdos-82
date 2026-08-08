# Verificacion del Lema G1 (sesgo del slice via perfil de diferencias de filas + W1)
# y medicion del contraejemplo al ultimo eslabon del motor Gauss-rango
# ("gemelos-entre-clases => A1 => F lineal" NO vale: A1 pide filas completas).
#
# G1: |E_{|S|=y}[(-1)^{e_B(S)}]|^2 <= 1/M' + (1/M'^2) * sum_{u!=v} min(1, W1(u,v))
#     M' = m-y+1, W1 con M=m-2, Y=y-1, beta_uv = |1 - 2|D'_uv|/(m-2)|,
#     D'_uv = (N_B(u) sym-dif N_B(v)) \ {u,v}.
import itertools, math, random

def w1_bound(M, D, Y):
    beta = abs(1 - 2 * D / M)
    base = max(beta, math.sqrt(2 * Y / M))
    return math.e * math.sqrt(Y) * math.exp(Y * Y / (M - Y)) * base ** Y

def bias_exacto(adj, m, y):
    tot = 0; cnt = 0
    for S in itertools.combinations(range(m), y):
        mask = 0; e = 0
        for v in S:
            e += bin(adj[v] & mask).count('1')
            mask |= 1 << v
        tot += -1 if (e & 1) else 1
        cnt += 1
    return abs(tot) / cnt

def g1_rhs(adj, m, y):
    Mp = m - y + 1
    s = 0.0
    for u in range(m):
        for v in range(u + 1, m):
            D = adj[u] ^ adj[v]
            D &= ~((1 << u) | (1 << v))
            d = bin(D).count('1')
            s += 2 * min(1.0, w1_bound(m - 2, d, y - 1))   # pares ordenados
    return math.sqrt(1.0 / Mp + s / (Mp * Mp))

def gnp(m, p, rng):
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < p:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def cross_complete(m):
    # A0 = [0, m/2); Y = [m/2, 3m/4); bloque cruzante completo A0 x Y; nada mas.
    adj = [0] * m
    for u in range(m // 2):
        for v in range(m // 2, 3 * m // 4):
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def bias_mc(adj, m, y, trials, rng):
    tot = 0
    verts = list(range(m))
    for _ in range(trials):
        S = rng.sample(verts, y)
        mask = 0; e = 0
        for v in S:
            e += bin(adj[v] & mask).count('1')
            mask |= 1 << v
        tot += -1 if (e & 1) else 1
    return tot / trials

if __name__ == '__main__':
    rng = random.Random(82)
    print("== G1: LHS exacto vs RHS (debe valer LHS <= RHS) ==")
    casos = []
    for seed in (1, 2, 3):
        casos.append((f"G(16,1/2) s{seed}", gnp(16, 0.5, random.Random(seed)), 16, 4))
        casos.append((f"G(18,1/2) s{seed}", gnp(18, 0.5, random.Random(seed + 10)), 18, 5))
    casos.append(("G(18,0.2)", gnp(18, 0.2, random.Random(7)), 18, 5))
    casos.append(("cross_completo m=16", cross_complete(16), 16, 4))
    casos.append(("cross_completo m=16 y=5", cross_complete(16), 16, 5))
    viol = 0
    for nombre, adj, m, y in casos:
        lhs = bias_exacto(adj, m, y)
        rhs = g1_rhs(adj, m, y)
        ok = "OK" if lhs <= rhs + 1e-12 else "VIOLA"
        if lhs > rhs + 1e-12:
            viol += 1
        print(f"  {nombre:26s} y={y}: LHS={lhs:.4f}  RHS={rhs:.4f}  {ok}")
    print(f"violaciones: {viol}")

    print("\n== contraejemplo: bloque cruzante completo, sesgo MC (400k) ==")
    T = 400_000
    for m in (24, 32, 40):
        adj = cross_complete(m)
        fila = []
        for y in (5, 6, 8, 10):
            b = bias_mc(adj, m, y, T, rng)
            fila.append(f"y={y}: {b:+.4f}")
        print(f"  m={m}  " + "   ".join(fila))
    print("  (prediccion: ~ +0.5, constante en m — sesgo Theta(1) sin gemelos de fila completa)")
