"""
structural_dichotomy.py — Cerrar el hueco estructural de la rama de expansion (mod 4).

Para crecer un sistema de 3-estrellas (en lugar del matching de FK) necesitamos, en cada paso,
un vertice u con 3 vecinos INDEPENDIENTES (asi cada uno tiene solo a u entre los cubiertos).

DICOTOMIA: o existe tal u, o para todo u vale alpha(G[N(u)]) <= 2. En el segundo caso el
complemento de G[N(u)] es triangle-free, luego por Ramsey G[N(u)] contiene un CLIQUE grande
(~sqrt(d(u))). Y un clique resuelve mod 4 gratis: un clique de orden k tiene todos los grados
k-1, asi que tomando k ≡ 1 (mod 4) todos los grados son ≡ 0 (mod 4).

=> La estructura necesaria existe, o hay un clique grande que da la conclusion directamente.
Este script mide ambas ramas.
"""
import numpy as np
from itertools import combinations
from erdos82_core import random_graph, paley_graph


def alpha_exact(H):
    m = H.shape[0]
    if m == 0: return 0
    for size in range(min(m, 6), 0, -1):
        for S in combinations(range(m), size):
            sub = H[np.ix_(list(S), list(S))]
            if sub.sum() == 0: return size
    return 1


def omega_greedy(G, tries=60, rng=None):
    rng = rng or np.random.default_rng(0)
    n = G.shape[0]; best = 1
    for _ in range(tries):
        order = rng.permutation(n)
        cl = []
        for v in order:
            if all(G[v, u] for u in cl): cl.append(v)
        best = max(best, len(cl))
    return best


def has_3_independent_neighbors(G, u):
    N = np.where(G[u])[0]
    if len(N) < 3: return False
    H = G[np.ix_(N, N)]
    return alpha_exact(H) >= 3


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("DICOTOMIA: existe u con 3 vecinos independientes, O hay clique grande (=> mod 4 gratis)")
    print()
    print(f"{'grafo':16s} {'n':>4} | {'#u con 3 indep':>15} | {'omega':>6} | {'clique k≡1(4)':>13} | rama")
    print("-" * 76)
    cases = [("G(n,1/2)", random_graph(30, 0.5, seed=1), 30),
             ("G(n,1/2)", random_graph(40, 0.5, seed=2), 40),
             ("G(n,0.8) denso", random_graph(30, 0.8, seed=3), 30),
             ("Paley(29)", paley_graph(29), 29),
             ("Paley(37)", paley_graph(37), 37)]
    for name, G, n in cases:
        cnt = sum(1 for u in range(n) if has_3_independent_neighbors(G, u))
        w = omega_greedy(G, rng=rng)
        k = w - ((w - 1) % 4)          # mayor k <= w con k ≡ 1 mod 4
        branch = "3-estrellas" if cnt > 0 else "clique"
        print(f"{name:16s} {n:>4} | {cnt:>15} | {w:>6} | {k:>13} | {branch}")
    print()
    print("Interpretacion: si #u con 3 indep > 0, la rama de 3-estrellas esta disponible.")
    print("Si fuera 0, todo vecindario tiene alpha<=2 => clique ~sqrt(Delta) => mod 4 gratis")
    print("tomando k ≡ 1 (mod 4) del clique (grados k-1 ≡ 0 mod 4).")
