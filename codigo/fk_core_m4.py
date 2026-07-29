"""Barrido de M_4 sobre la familia local exacta extraida del Lema 2.5 de FK.

Cada instancia tiene un centro universal y satisface
Delta(complemento) < 10(s-1)/171. Los resultados bajo timeout son solamente
cotas inferiores verificadas; ``optimal`` indica si HiGHS cerro los cuatro residuos.
"""
import argparse
import json
import math
import os
import time

import numpy as np

from gallai_mod4_truth import clique_floor_mod4, omega_greedy, solve_mod4


OUT = "resultados_funsearch/fk_core_m4.json"
GENERATOR_VERSION = 2


def strict_complement_cap(s):
    """Mayor grado entero permitido por Delta(C) < 10(s-1)/171."""
    return math.ceil(10 * (s - 1) / 171) - 1


def fk_core(s, rng):
    """Nucleo denso con centro 0 universal y grados de defecto variados."""
    if s < 19:
        raise ValueError("el cap estricto es cero para s<19")
    cap = strict_complement_cap(s)
    C = np.zeros((s, s), dtype=int)
    targets = np.zeros(s, dtype=int)
    targets[1:] = rng.integers(1, cap + 1, size=s - 1)
    degree = np.zeros(s, dtype=int)
    edges = [(i, j) for i in range(1, s) for j in range(i + 1, s)]
    rng.shuffle(edges)

    # Evita un clique oculto de vertices sin defectos. Si cap=1 y s-1 es impar,
    # la paridad obliga a dejar al menos un vertice aislado en el complemento.
    order = rng.permutation(np.arange(1, s)).tolist()
    for pos in range(0, len(order) - 1, 2):
        i, j = order[pos], order[pos + 1]
        C[i, j] = C[j, i] = 1
        degree[i] += 1
        degree[j] += 1
    if len(order) % 2 and cap >= 2:
        i = order[-1]
        j = next(v for v in order[:-1] if degree[v] < cap)
        C[i, j] = C[j, i] = 1
        degree[i] += 1
        degree[j] += 1
        targets[j] = max(targets[j], degree[j])

    for i, j in edges:
        if not C[i, j] and degree[i] < targets[i] and degree[j] < targets[j]:
            C[i, j] = C[j, i] = 1
            degree[i] += 1
            degree[j] += 1
    G = 1 - C - np.eye(s, dtype=int)
    assert np.all(G[0, 1:] == 1)
    if cap >= 2 or (s - 1) % 2 == 0:
        assert np.all(C.sum(1)[1:] >= 1)
    assert int(C.sum(1).max()) <= cap
    assert 171 * int(C.sum(1).max()) < 10 * (s - 1)
    return G, cap


def run(sizes, trials, time_limit, seed):
    rows = []
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as fh:
            rows = json.load(fh)

    print("NUCLEOS FK: centro universal, Delta(C) < 10(s-1)/171", flush=True)
    print("s   cap trial C-grados omega piso  M_4  ratio optimal min", flush=True)
    print("-" * 68, flush=True)
    started = time.time()
    for s in sizes:
        for trial in range(trials):
            old = next((r for r in rows if r["s"] == s and r["trial"] == trial
                        and r["seed"] == seed
                        and r.get("generator_version") == GENERATOR_VERSION), None)
            if old is not None:
                continue
            instance_seed = seed + 1000003 * s + 7919 * trial
            rng = np.random.default_rng(instance_seed)
            G, cap = fk_core(s, rng)
            C = 1 - G - np.eye(s, dtype=int)
            cdegree = C.sum(1)
            omega = omega_greedy(G, tries=400, rng=rng)
            floor = clique_floor_mod4(omega, None)
            m4, optimal = solve_mod4(
                G, None, time_limit=time_limit, floor=floor, require_optimal=False)
            row = {
                "s": s,
                "trial": trial,
                "seed": seed,
                "instance_seed": instance_seed,
                "generator_version": GENERATOR_VERSION,
                "strict_cap": cap,
                "min_complement_degree": int(cdegree.min()),
                "max_complement_degree": int(cdegree.max()),
                "omega_lower": int(omega),
                "clique_floor": int(floor),
                "M4_lower": int(m4),
                "ratio": m4 / s,
                "optimal": bool(optimal),
                "graph_upper": np.triu(G, 1).astype(int).tolist(),
            }
            rows.append(row)
            with open(OUT, "w", encoding="utf-8") as fh:
                json.dump(rows, fh, indent=2)
            print("%3d %4d %5d %2d..%-2d %5d %4d %4d %6.3f %7s %4.1f" % (
                s, cap, trial, int(cdegree.min()), int(cdegree.max()), omega, floor,
                m4, m4 / s, str(optimal), (time.time() - started) / 60), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sizes", type=int, nargs="+", default=[40, 60, 80])
    parser.add_argument("--trials", type=int, default=3)
    parser.add_argument("--time-limit", type=float, default=300.0)
    parser.add_argument("--seed", type=int, default=20260727)
    args = parser.parse_args()
    from joblock import single_instance
    single_instance(__file__)
    run(args.sizes, args.trials, args.time_limit, args.seed)
