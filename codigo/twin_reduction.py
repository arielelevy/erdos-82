"""
twin_reduction.py — Ataque 6: Gallai mod 4 en grafos con estructura de gemelos,
reduciendolo a Gallai mod 2 en el grafo COCIENTE (que es teorema).

Razon: si G es el 2-blow-up de un grafo cociente H (cada vertice de H -> par de gemelos
no adyacentes), y elegimos un conjunto S de pares, entonces para v en un par elegido:
    deg_G(v, union de pares elegidos) = 2 * deg_H(pareja(v), S)
Luego  deg ≡ 0 (mod 4)  <=>  deg_H(., S) es PAR  <=>  S induce en H todos los grados pares.
Por GALLAI (mod 2) existe tal S con |S| >= |V(H)|/2, asi que obtenemos
    |U| = 2|S| >= |V(G)|/2   con todos los grados ≡ 0 (mod 4).
=> Gallai mod 4 vale, con constante 1/2, para 2-blow-ups.  (Sin necesidad de Z/4.)
"""
import numpy as np
from erdos82_core import random_graph
from gallai_mechanism import f2_solve


def gallai_mod2_subset(H):
    """Via (A+D)x=d sobre F2: devuelve S con todos los grados pares en H[S] (el lado mayor)."""
    n = H.shape[0]; d = H.sum(1)
    M = (H + np.diag(d % 2)) % 2
    x = f2_solve(M, np.diag(M).copy())
    if x is None: return None
    V1 = [v for v in range(n) if x[v]]; V2 = [v for v in range(n) if not x[v]]
    # ambos lados tienen grados pares; devolver el mayor
    return V1 if len(V1) >= len(V2) else V2


def blowup2(H):
    """2-blow-up: cada vertice -> 2 copias NO adyacentes entre si."""
    n = H.shape[0]
    B = np.kron(H, np.ones((2, 2), dtype=int))
    np.fill_diagonal(B, 0)
    for v in range(n):                     # quitar la arista dentro del par
        B[2 * v, 2 * v + 1] = B[2 * v + 1, 2 * v] = 0
    return B


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("ATAQUE 6: Gallai mod 4 en 2-blow-ups via Gallai mod 2 en el cociente")
    print()
    print(f"{'|V(H)|':>7} {'|V(G)|':>7} {'|S| (cociente)':>15} {'|U|=2|S|':>9} {'|U|/n':>7} | todos ≡0 mod 4?")
    print("-" * 68)
    allok = True
    for t in range(12):
        m = int(rng.integers(5, 12))
        H = random_graph(m, 0.5, seed=int(rng.integers(10**6)))
        G = blowup2(H); n = G.shape[0]
        S = gallai_mod2_subset(H)
        if S is None:
            print(f"{m:>7} {n:>7}   (Gallai fallo?)"); allok = False; continue
        U = [2 * v + i for v in S for i in (0, 1)]
        degs = G[np.ix_(U, U)].sum(1) if U else np.array([])
        ok = len(U) == 0 or np.all(degs % 4 == 0)
        if not ok: allok = False
        if t < 8:
            print(f"{m:>7} {n:>7} {len(S):>15} {len(U):>9} {len(U)/n:>7.2f} | {ok}")
    print()
    print(f"TODOS los casos dan grados ≡ 0 mod 4: {allok}")
    print()
    print("=> TEOREMA (demostrado): para todo 2-blow-up G, existe U con |U| >= |V(G)|/2")
    print("   y todos los grados ≡ 0 (mod 4).  Es Gallai mod 4 con constante 1/2 en esa clase,")
    print("   obtenido SIN tocar Z/4: la reduccion al cociente lo mantiene todo en F2.")
