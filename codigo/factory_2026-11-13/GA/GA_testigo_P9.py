# Frente GA (ola 5): testigo contra P9 tal como esta escrito (secuencia de grados ARBITRARIA en
# {d, d+1, d+2}). Secuencia: un vertice a de grado d+2, un vertice b de grado d, el resto d+1.
# Afirmacion (prueba de dos casos en el informe GA): para TODO grafo con esa secuencia, h1 >= m-1:
#   si a !~ b, S = V - {a} tiene grados en {d, d+1};  si a ~ b, S = V - {b} tiene grados en {d, d+1}.
# Aca: muestras al azar (Havel-Hakimi + 2-swaps) a varios m, chequeo directo de los dos casos, y
# las lineas id<TAB>hex para recertificar h1 por fuerza bruta (GA_bruto.jl).
import random, sys

def havel_hakimi(seq):
    n = len(seq); adj = [set() for _ in range(n)]
    rest = list(seq)
    while True:
        orden = sorted(range(n), key=lambda v: -rest[v])
        v = orden[0]
        if rest[v] == 0:
            break
        k = rest[v]; rest[v] = 0
        for u in orden[1:k + 1]:
            assert rest[u] > 0
            rest[u] -= 1; adj[v].add(u); adj[u].add(v)
    return adj

def swaps(adj, pasos, rng):
    n = len(adj)
    E = [(u, v) for u in range(n) for v in adj[u] if u < v]
    for _ in range(pasos):
        i, j = rng.randrange(len(E)), rng.randrange(len(E))
        a, b = E[i]; c, d = E[j]
        if rng.random() < 0.5:
            c, d = d, c
        if len({a, b, c, d}) < 4 or d in adj[a] or b in adj[c]:
            continue
        adj[a].discard(b); adj[b].discard(a); adj[c].discard(d); adj[d].discard(c)
        adj[a].add(d); adj[d].add(a); adj[c].add(b); adj[b].add(c)
        E[i] = (a, d); E[j] = (c, b)
    return adj

def spread_sin(adj, x):
    g = [len(adj[v] - {x}) for v in range(len(adj)) if v != x]
    return max(g) - min(g)

rng = random.Random(20261113)
out = open(sys.argv[1], 'w') if len(sys.argv) > 1 else None
for m in (12, 16, 20, 24, 40, 100, 400):
    d = m // 2 - 1
    seq = [d + 2, d] + [d + 1] * (m - 2)
    for r in range(5):
        adj = swaps(havel_hakimi(seq), 20 * m * m, rng)
        deg = [len(a) for a in adj]
        assert sorted(deg) == sorted(seq)
        ab = 1 in adj[0]
        x = 1 if ab else 0
        s = spread_sin(adj, x)
        print('m=%d r=%d spread(G)=%d a~b=%s quitar=%s spread(G-x)=%d' % (m, r, max(deg) - min(deg), ab, 'b' if ab else 'a', s))
        assert s <= 1
        if out and m <= 24:
            hx = '.'.join(format(sum(1 << u for u in adj[v]), 'x') for v in range(m))
            out.write('P9cx_m%d_r%d\t%s\n' % (m, r, hx))
print('OK: en todas las muestras h1 >= m-1')
