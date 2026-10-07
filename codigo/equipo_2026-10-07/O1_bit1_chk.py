# Verificación independiente (fuerza bruta, sin eliminación gaussiana) del testigo de O1_bit1.py
adj = [6, 213, 243, 240, 110, 28, 158, 78]; n = 8; U0 = 0b1011111
pc = lambda x: bin(x).count("1")
V = [v for v in range(n) if U0 >> v & 1]
assert all(adj[v] >> v & 1 == 0 for v in range(n))
assert all((adj[u] >> v & 1) == (adj[v] >> u & 1) for u in range(n) for v in range(n))
assert all(pc(adj[v] & U0) % 2 == 0 for v in V), "U0 no es par"
subs = []
for t in range(1, 1 << len(V)):
    S = sum(1 << V[i] for i in range(len(V)) if t >> i & 1)
    if all(pc(adj[v] & S) % 2 == 0 for v in V if S >> v & 1):
        subs.append(S)
for v in V:
    others = [u for u in V if u != v]
    eqs = [S for S in subs if S >> v & 1]
    sols = 0
    for g in range(1 << (len(others) + 1)):
        lam = g >> len(others) & 1
        if all((pc(adj[v] & S) // 2) % 2 ==
               (sum(g >> i & 1 for i, u in enumerate(others) if S >> u & 1) + lam) % 2 for S in eqs):
            sols += 1
    print("v", v, "#S", len(eqs), "soluciones lineales:", sols,
          [(bin(S), pc(adj[v] & S)) for S in eqs])
