"""
gap_closer.py — SA con energía (F, #testigos) para cerrar el gap en n chico.

Problema: F(G) es entero con mesetas enormes; el SA no ve gradiente. Romper un subgrafo
regular de tamaño F genera otro, así que F no baja.

Solución: energía lexicográfica (F(G), c) donde c = nº de subconjuntos regulares de
tamaño F(G). Minimizar c hasta 0 hace que F baje solo. Eso convierte la meseta en descenso.
Además los flips se dirigen a vértices que aparecen en muchos testigos.

Objetivo historico: hallar grafos de orden 16 con F(G) pequeno. Dyson-McKay dan f(16)=4.
"""
import sys
import json
import numpy as np
from itertools import combinations
from solver_ilp import f_ilp
from erdos82_core import random_graph
from construcciones_extremales import bollobas_aks_graph


def adj_bits(G):
    n = G.shape[0]
    return [int("".join("1" if G[v, u] else "0" for u in range(n))[::-1], 2) for v in range(n)]


def count_regular_of_size(G, k, cap=None):
    """nº de subconjuntos de tamaño k con G[S] regular, y participación por vértice.
    Si cap se da, corta al alcanzar 'cap' testigos (evita explosión en n grande)."""
    n = G.shape[0]
    bits = adj_bits(G)
    cnt = 0
    part = np.zeros(n, dtype=int)
    for S in combinations(range(n), k):
        smask = 0
        for v in S:
            smask |= (1 << v)
        d0 = -1
        ok = True
        for v in S:
            d = bin(bits[v] & smask).count("1")
            if d0 < 0:
                d0 = d
            elif d != d0:
                ok = False
                break
        if ok:
            cnt += 1
            for v in S:
                part[v] += 1
            if cap is not None and cnt >= cap:
                break
    return cnt, part


def energy(G, ilp_t, cap=None):
    F = f_ilp(G, time_limit_per_d=ilp_t)
    c, part = count_regular_of_size(G, F, cap=cap)
    return F, c, part


def flip(G, i, j):
    G[i, j] ^= 1
    G[j, i] = G[i, j]


def anneal(n, steps, ilp_t, seed, target=None, verbose=True, cap=None):
    rng = np.random.default_rng(seed)
    # semilla: mejor de varios aleatorios irregulares
    seeds = [random_graph(n, p=float(rng.uniform(0.4, 0.6)), seed=int(rng.integers(0, 1e9)))
             for _ in range(6)]
    seeds.append(bollobas_aks_graph(n, seed=int(rng.integers(0, 1e9))))
    cur = min(seeds, key=lambda g: energy(g, ilp_t, cap)[:2])
    cF, cC, cPart = energy(cur, ilp_t, cap)
    best = cur.copy(); bestF = cF
    T0, Tend = 3.0, 0.2
    ratio = (Tend / T0) ** (1 / max(1, steps))
    T = T0
    for step in range(steps):
        H = cur.copy()
        # dirigir: elegir un vértice con alta participación en testigos
        if cPart.sum() > 0 and rng.random() < 0.8:
            probs = cPart / cPart.sum()
            i = int(rng.choice(n, p=probs))
        else:
            i = int(rng.integers(n))
        j = int(rng.integers(n))
        while j == i:
            j = int(rng.integers(n))
        flip(H, i, j)
        # a veces un flip extra al azar
        if rng.random() < 0.3:
            a, b = int(rng.integers(n)), int(rng.integers(n))
            if a != b:
                flip(H, a, b)
        hF, hC, hPart = energy(H, ilp_t, cap)
        # comparación lexicográfica (F, C); Boltzmann sobre el "costo" combinado
        d_cost = (hF - cF) * 1000 + (hC - cC)  # F domina
        if d_cost <= 0 or rng.random() < np.exp(-d_cost / max(T * 50, 1e-9)):
            cur, cF, cC, cPart = H, hF, hC, hPart
            if cF < bestF:
                bestF = cF; best = cur.copy()
                if verbose:
                    print(f"  step {step}: NUEVO MEJOR F={bestF}", flush=True)
                if target is not None and bestF <= target:
                    print(f"  *** ALCANZADO objetivo F={bestF} en step {step} ***", flush=True)
                    return best, bestF
        T *= ratio
        if verbose and step % max(1, steps // 25) == 0:
            print(f"step {step:4d} | curF={cF} curC={cC} | bestF={bestF} | T={T:.2f}", flush=True)
    return best, bestF


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    target = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    steps = int(sys.argv[4]) if len(sys.argv) > 4 else 300
    print(f"=== gap_closer n={n} objetivo F<={target} ({restarts} reinicios x {steps} pasos) ===", flush=True)
    overall = None; overall_g = None
    for r in range(restarts):
        g, f = anneal(n, steps, ilp_t=4.0, seed=r, target=target, verbose=(r == 0))
        print(f" reinicio {r}: F={f}", flush=True)
        if overall is None or f < overall:
            overall = f; overall_g = g
        if overall <= target:
            print(f"==> OBJETIVO ALCANZADO en reinicio {r}: F={overall}", flush=True)
            break
    print(f"\n==> gap_closer n={n}: mejor F={overall} (objetivo {target})", flush=True)
    if overall_g is not None:
        up = np.triu(overall_g, 1).astype(int).tolist()
        with open(f"resultados_funsearch/gapcloser_n{n}.json", "w") as fp:
            json.dump({"n": n, "best_F": int(overall), "target": target,
                       "best_graph_upper": up}, fp, indent=2)
        print(f"guardado resultados_funsearch/gapcloser_n{n}.json", flush=True)
