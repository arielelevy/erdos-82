"""
L_vacuous.py — ¿La rama L-chico (la que tiene la circularidad) es VACIA en hosts Ramsey?

FK define, con beta = 1/20:
    L(G;beta) = { v : existe u ~ v con |N(u) menos N(v)| >= beta * |N(u) union N(v)| }
y su Lema 2.5 se aplica cuando |L| <= delta*n (delta = 1/14), es decir cuando CASI NINGUN vertice
tiene un vecino de vecindario sustancialmente distinto (grafo localmente casi blow-up).

En un host tipo Ramsey/aleatorio, dos vertices ADYACENTES tienen vecindarios muy distintos:
|N(u) menos N(v)| ~ n/4  y  |N(u) union N(v)| ~ 3n/4  => ratio ~ 1/3 >> beta = 1/20.
Luego TODO vertice estaria en L y la rama L-chico nunca se dispara.
Si eso se confirma, la circularidad del Paso 1 es IRRELEVANTE en el regimen que importa.
"""
import numpy as np
from erdos82_core import random_graph, paley_graph


def L_set(G, beta=1/20.0):
    n = G.shape[0]
    Ns = [set(np.where(G[v])[0].tolist()) for v in range(n)]
    L = []
    for v in range(n):
        for u in Ns[v]:                       # u ~ v
            diff = len(Ns[u] - Ns[v])
            uni = len(Ns[u] | Ns[v])
            if uni > 0 and diff >= beta * uni:
                L.append(v); break
    return L


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("|L(G;1/20)| / n  en hosts Ramsey-like.  Rama L-chico se activa si |L|/n <= 1/14 = 0.071")
    print()
    print(f"{'grafo':18s} {'n':>4} | {'|L|':>5} {'|L|/n':>7} | rama L-chico?")
    print("-" * 54)
    cases = [("Paley(13)", paley_graph(13)), ("Paley(17)", paley_graph(17)),
             ("Paley(29)", paley_graph(29)), ("Paley(37)", paley_graph(37)),
             ("Paley(53)", paley_graph(53)), ("Paley(61)", paley_graph(61))]
    for n in [30, 50, 80]:
        cases.append((f"G({n},1/2)", random_graph(n, 0.5, seed=int(rng.integers(10**6)))))
    for n in [50, 80]:
        cases.append((f"G({n},0.3)", random_graph(n, 0.3, seed=int(rng.integers(10**6)))))
    for name, G in cases:
        n = G.shape[0]; L = L_set(G)
        act = "SE ACTIVA" if len(L) / n <= 1/14 else "vacia (no se activa)"
        print(f"{name:18s} {n:>4} | {len(L):>5} {len(L)/n:>7.3f} | {act}")
    print()
    print("Contraste: grafos que SI activan la rama (blow-ups, donde Prop C ya funciona)")
    for m, t in [(6, 3), (8, 3)]:
        H = random_graph(m, 0.5, seed=int(rng.integers(10**6)))
        B = np.kron(H, np.ones((t, t), dtype=int)); np.fill_diagonal(B, 0)
        for v in range(m):
            for a in range(t):
                for b in range(t):
                    if a != b: B[t*v+a, t*v+b] = 0
        n = B.shape[0]; L = L_set(B)
        act = "SE ACTIVA" if len(L)/n <= 1/14 else "vacia"
        print(f"{'blowup t=%d de H_%d'%(t,m):18s} {n:>4} | {len(L):>5} {len(L)/n:>7.3f} | {act}")
