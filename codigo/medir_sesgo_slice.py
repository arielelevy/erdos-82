# El objetivo de R2 en el regimen y << m: |E_{|S|=y}[(-1)^{e_B(S)}]| chico?
# Monte Carlo 400k por punto. Casos: G(m,1/2) (sin gemelos whp), C_m (ciclo, ralo),
# K_m (gemelos totales, control: debe dar 1).
import random, itertools

def sign_expect_mc(adj, m, y, trials, rng):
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

def gnp(m, p, rng):
    adj = [0]*m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < p:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def cycle(m):
    adj = [0]*m
    for u in range(m):
        v = (u+1) % m
        adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def complete(m):
    full = (1 << m) - 1
    return [full ^ (1 << u) for u in range(m)]

if __name__ == '__main__':
    rng = random.Random(82)
    T = 400_000
    se = (1.0/T)**0.5
    print(f"MC {T} muestras/punto, error estandar ~ {se:.4f}")
    for m in (24, 32):
        cases = [('G(m,1/2)', gnp(m, 0.5, rng)), ('C_m', cycle(m)), ('K_m', complete(m))]
        for y in (6, 8, 10):
            row = []
            for name, adj in cases:
                v = sign_expect_mc(adj, m, y, T, rng)
                row.append(f"{name}: {v:+.4f}")
            print(f"m={m} y={y}  " + "   ".join(row))
