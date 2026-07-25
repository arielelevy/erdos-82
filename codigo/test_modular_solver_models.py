"""Regresiones exhaustivas para los modelos ILP modulares y autorreferenciales."""
from itertools import combinations

import numpy as np

from gallai_mod4_truth import clique_floor_mod4, solve_mod4
from selfreference_attack import FEASIBLE, INFEASIBLE, solve
from twin_reduction import gallai_mod2_subset


def brute_selfreference(G, P, W, mode):
    candidates = list(W)
    if mode == "prefiltrado":
        candidates = [w for w in candidates if sum(G[w, u] for u in P) % 4 == 0]
    for size in range(len(candidates) + 1):
        for R_tuple in combinations(candidates, size):
            R = list(R_tuple)
            if any((sum(G[v, u] for u in P) + sum(G[v, u] for u in R)) % 4
                   for v in P):
                continue
            if mode in ("completo", "prefiltrado") and any(
                    (sum(G[v, u] for u in P) + sum(G[v, u] for u in R if u != v)) % 4
                    for v in R):
                continue
            return R
    return None


def brute_mod4(G, residue):
    n = G.shape[0]
    best = 0
    residues = range(4) if residue is None else (residue,)
    for size in range(n + 1):
        for U in combinations(range(n), size):
            if not U:
                best = max(best, size)
                continue
            degs = G[np.ix_(U, U)].sum(1) % 4
            if any(np.all(degs == c) for c in residues):
                best = max(best, size)
    return best


def random_graph(n, rng):
    upper = np.triu((rng.random((n, n)) < 0.5).astype(int), 1)
    return upper + upper.T


def main():
    rng = np.random.default_rng(20260725)

    checked = 0
    for n in range(2, 10):
        for _ in range(12):
            G = random_graph(n, rng)
            perm = rng.permutation(n)
            p = min(max(1, n // 3), 3)
            P = perm[:p].tolist()
            W = perm[p:].tolist()
            for mode in ("soloP", "completo", "prefiltrado"):
                expected = brute_selfreference(G, P, W, mode)
                status, R = solve(G, P, W, mode, time_limit=None)
                assert status != "unknown"
                assert (status == FEASIBLE) == (expected is not None), (
                    n, P, W, mode, status, expected)
                assert (status == INFEASIBLE) == (expected is None)
                if status == FEASIBLE:
                    assert R is not None
                checked += 1
    print("selfreference ILP == fuerza bruta: %d/%d" % (checked, checked), flush=True)

    checked = 0
    for n in range(2, 9):
        for _ in range(8):
            G = random_graph(n, rng)
            for residue in (0, None):
                expected = brute_mod4(G, residue)
                actual, optimal = solve_mod4(
                    G, residue, time_limit=None, floor=0, require_optimal=True)
                assert optimal and actual == expected, (n, residue, actual, expected)
                checked += 1
    print("M4 ILP == fuerza bruta: %d/%d" % (checked, checked), flush=True)

    for w in range(1, 18):
        assert clique_floor_mod4(w, None) == w
        floor0 = clique_floor_mod4(w, 0)
        assert floor0 <= w and floor0 % 4 == 1
    print("pisos de clique: OK", flush=True)

    for n in range(2, 30):
        for _ in range(10):
            G = random_graph(n, rng)
            S = gallai_mod2_subset(G)
            assert S is not None and len(S) >= (n + 1) // 2
            assert np.all(G[np.ix_(S, S)].sum(1) % 2 == 0)
    print("Gallai: M2 >= ceil(n/2), 280/280", flush=True)


if __name__ == "__main__":
    main()
