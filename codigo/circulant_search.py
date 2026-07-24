"""
circulant_search.py — Búsqueda exhaustiva de circulantes (Cayley sobre Z_n) con F bajo.

Un circulante C_n(S) tiene i~j sii (i-j mod n) in ±S, S subset de {1..floor(n/2)}.
En n=16 hay 2^8=256 circulantes. Los grafos extremales de Ramsey suelen ser circulantes,
así que probamos TODOS buscando F(G) mínimo. Objetivo: reproducir f(16)=5.
"""
import sys
import numpy as np
from itertools import combinations
from solver_ilp import f_ilp, f_ilp_witness


def circulant(n, S):
    G = np.zeros((n, n), dtype=int)
    Sset = set()
    for s in S:
        Sset.add(s % n)
        Sset.add((-s) % n)
    for i in range(n):
        for j in range(n):
            if i != j and ((i - j) % n) in Sset:
                G[i, j] = 1
    return G


def search(n, ilp_t=4.0, verbose=True):
    half = n // 2
    conns = list(range(1, half + 1))
    best = n + 1
    best_S = None
    results = {}
    total = 1 << len(conns)
    for mask in range(total):
        S = [conns[k] for k in range(len(conns)) if (mask >> k) & 1]
        if not S:
            continue
        G = circulant(n, S)
        f = f_ilp(G, time_limit_per_d=ilp_t, )
        results[tuple(S)] = f
        if f < best:
            best = f
            best_S = S
            if verbose:
                print(f"  nuevo mejor: C_{n}({S})  F={f}", flush=True)
    return best, best_S, results


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    print(f"=== circulantes en n={n} (probando los 2^{n//2 - 1}... conjuntos) ===", flush=True)
    best, best_S, results = search(n)
    print(f"\nMEJOR circulante: C_{n}({best_S})  F={best}", flush=True)
    # cuántos alcanzan cada F
    from collections import Counter
    dist = Counter(results.values())
    print("distribución de F entre circulantes:", dict(sorted(dist.items())), flush=True)
    # verificar el mejor rigurosamente
    if best_S is not None:
        G = circulant(n, best_S)
        F, W = f_ilp_witness(G, time_limit_per_d=30)
        print(f"verificación F(C_{n}({best_S})) = {F}  (testigo |S|={len(W)})", flush=True)
        # guardar
        import json
        up = np.triu(G, 1).astype(int).tolist()
        with open(f"resultados_funsearch/best_circulant_n{n}.json", "w") as fp:
            json.dump({"n": n, "connection_set": best_S, "best_F": int(F),
                       "best_graph_upper": up}, fp, indent=2)
        print(f"guardado resultados_funsearch/best_circulant_n{n}.json", flush=True)
