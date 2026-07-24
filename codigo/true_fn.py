"""
true_fn.py — Parte B de la validación: F(n) verdadero por enumeración exhaustiva.

F(n) = min sobre TODOS los grafos de n vértices de F(G). Sólo factible para n chico
(grafos etiquetados = 2^C(n,2)). Con poda: un grafo sólo interesa si su F es menor que
el mejor mínimo hallado, y "existe subgrafo regular de tamaño >= best_min" suele
verificarse rápido (clique/indep), así que se descartan casi todos los grafos barato.

Compara F(n) exacto contra lo que halla el recocido simulado (funsearch --mode sa).
"""
import sys
from itertools import combinations


def build_adj_bits(edge_mask, pairs, n):
    """adj[v] = bitmask de vecinos de v, dado el edge_mask sobre 'pairs'."""
    adj = [0] * n
    for k, (i, j) in enumerate(pairs):
        if (edge_mask >> k) & 1:
            adj[i] |= (1 << j)
            adj[j] |= (1 << i)
    return adj


def has_regular_of_size(adj, n, size):
    """¿Existe S de tamaño 'size' con G[S] regular?"""
    for S in combinations(range(n), size):
        smask = 0
        for v in S:
            smask |= (1 << v)
        d0 = -1
        ok = True
        for v in S:
            d = bin(adj[v] & smask).count("1")
            if d0 == -1:
                d0 = d
            elif d != d0:
                ok = False
                break
        if ok:
            return True
    return False


def F_of_graph(adj, n, cap):
    """F(G) buscando de tamaño 'cap' hacia abajo (cap = mayor tamaño que interesa)."""
    for size in range(cap, 0, -1):
        if has_regular_of_size(adj, n, size):
            return size
    return 1


def true_Fn(n):
    pairs = list(combinations(range(n), 2))
    m = len(pairs)
    best_min = n            # F(completo)=n; arrancamos alto
    best_mask = (1 << m) - 1
    total = 1 << m
    for mask in range(total):
        adj = build_adj_bits(mask, pairs, n)
        # ¿tiene subgrafo regular de tamaño >= best_min? si sí, F>=best_min: descartar
        if any(has_regular_of_size(adj, n, s) for s in range(best_min, n + 1)):
            continue
        # si no, su F es < best_min: calcular exacto y actualizar
        F = F_of_graph(adj, n, best_min - 1)
        if F < best_min:
            best_min = F
            best_mask = mask
    return best_min, best_mask


if __name__ == "__main__":
    ns = [int(x) for x in sys.argv[1:]] or [4, 5, 6, 7]
    print("=== F(n) verdadero por enumeracion exhaustiva ===")
    for n in ns:
        fn, mask = true_Fn(n)
        print(f"  F({n}) = {fn}", flush=True)
