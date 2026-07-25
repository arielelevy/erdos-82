"""Pruebas exactas del lector graph6 y del extensor incremental."""
import numpy as np

from extend_rge7 import add_vertex, extend_one, graph6_decode, graph6_encode


def all_subsets_regular_max(G):
    n = G.shape[0]
    best = 0
    for mask in range(1 << n):
        S = [v for v in range(n) if mask >> v & 1]
        if not S:
            continue
        degs = G[np.ix_(S, S)].sum(1)
        if len(set(degs.tolist())) == 1:
            best = max(best, len(S))
    return best


def main():
    rng = np.random.default_rng(8271)
    for n in range(1, 12):
        for _ in range(20):
            upper = np.triu((rng.random((n, n)) < 0.5).astype(np.int8), 1)
            G = upper + upper.T
            assert np.array_equal(graph6_decode(graph6_encode(G)), G)
    print("graph6 roundtrip: 220/220", flush=True)

    # Para hosts chicos en R_{>=k}, comparar el extensor contra las 2^n vecindades.
    checked = 0
    for n in range(3, 8):
        k = 4
        for _ in range(12):
            upper = np.triu((rng.random((n, n)) < 0.5).astype(np.int8), 1)
            G = upper + upper.T
            if all_subsets_regular_max(G) >= k:
                continue
            brute = None
            for mask in range(1 << n):
                nb = [(mask >> v) & 1 for v in range(n)]
                H = add_vertex(G, nb)
                if all_subsets_regular_max(H) < k:
                    brute = H
                    break
            actual, _ = extend_one(G, min_size=k)
            assert (actual is not None) == (brute is not None)
            if actual is not None:
                assert all_subsets_regular_max(actual) < k
            checked += 1
    print("extensor == fuerza bruta: %d/%d" % (checked, checked), flush=True)


if __name__ == "__main__":
    main()
