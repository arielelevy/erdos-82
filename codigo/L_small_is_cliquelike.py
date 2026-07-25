"""
L_small_is_cliquelike.py — Que grafos activan la rama L-chico, y por que ahi mod 4 es FACIL.

v NO esta en L si TODOS sus vecinos tienen vecindario casi identico al suyo. Eso ocurre en
grafos tipo CLIQUE: en K_n, para u~v se tiene |N(u) menos N(v)| = 1 y |N(u) union N(v)| = n,
ratio 1/n < beta. Luego L = vacio.

Y si la rama L-chico consiste en grafos tipo clique, mod 4 es DIRECTAMENTE facil ahi, SIN
necesitar el analogo circular del Lema 2.1: en un clique de orden s, tomar k ≡ 1 (mod 4)
vertices da grados k-1 ≡ 0 (mod 4), perdiendo <= 3. En una union de cliques se hace por
componente. Eso ROMPE la circularidad del Paso 1.
"""
import numpy as np
from L_vacuous import L_set
from modular_ladder import compute_Mq


def K(n):
    A = np.ones((n, n), dtype=int); np.fill_diagonal(A, 0); return A


def disjoint_cliques(sizes):
    n = sum(sizes); A = np.zeros((n, n), dtype=int); pos = 0
    for s in sizes:
        for i in range(pos, pos + s):
            for j in range(pos, pos + s):
                if i != j: A[i, j] = 1
        pos += s
    return A


def largest_mod4_clique_style(sizes):
    """Construccion explicita: por cada clique tomar el mayor k <= s con k ≡ 1 (mod 4)."""
    tot = 0
    for s in sizes:
        k = 0
        for cand in range(s, 0, -1):
            if cand % 4 == 1: k = cand; break
        tot += k
    return tot


if __name__ == "__main__":
    print("(1) La rama L-chico se activa en grafos tipo CLIQUE (umbral |L|/n <= 1/14 = 0.071)")
    print(f"    {'grafo':26s} {'n':>4} {'|L|/n':>7} | activa rama?")
    cases = [("K_12", K(12)), ("K_30", K(30)),
             ("2 cliques 10+10", disjoint_cliques([10, 10])),
             ("3 cliques 8+8+8", disjoint_cliques([8, 8, 8])),
             ("cliques 12+7+5", disjoint_cliques([12, 7, 5]))]
    for name, G in cases:
        n = G.shape[0]; L = L_set(G)
        print(f"    {name:26s} {n:>4} {len(L)/n:>7.3f} | "
              f"{'SI' if len(L)/n <= 1/14 else 'no'}")
    print()
    print("(2) Y ahi mod 4 es FACIL sin el lema circular: k ≡ 1 (mod 4) por clique")
    print(f"    {'union de cliques':26s} {'n':>4} {'construccion':>13} {'M_4 (ILP)':>10} {'ratio':>7}")
    for sizes in [[10, 10], [8, 8, 8], [12, 7, 5], [13, 9, 5, 5]]:
        G = disjoint_cliques(sizes); n = G.shape[0]
        built = largest_mod4_clique_style(sizes)
        m4 = compute_Mq(G, 4, time_limit=20.0)
        print(f"    {str(sizes):26s} {n:>4} {built:>13} {m4:>10} {built/n:>7.2f}")
    print()
    print("=> En la rama L-chico (grafos tipo clique) la construccion explicita da una")
    print("   fraccion constante con grados ≡ 0 (mod 4). NO hace falta el analogo del")
    print("   Lema 2.1 de FK, luego la CIRCULARIDAD del Paso 1 se evita.")
