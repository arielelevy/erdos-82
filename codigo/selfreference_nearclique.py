"""
selfreference_nearclique.py - test directo del lema que cerraria la rama |L| chica.

Lema candidato (forma computacional): si G[P union W] es un casi-clique con
Delta(complemento) <= 0.15 n y |W| = 9|P|, existe R incluido en W tal que
G[P union R] tiene todos los grados 0 mod 4. La salida tiene al menos n/10 vertices.

Se prueban dos familias de complementos:
  random-varied: grados variados en [1, 0.15n], una familia sintetica amplia;
  clique-blocks: union de cliques de tamano <= 0.15n+1, una perturbacion estructurada extrema.

Todas las instancias se resuelven sin limite de tiempo y se guardan incrementalmente.
"""
import argparse
import json
import os

import numpy as np

from nearclique_mod4 import near_clique
from selfreference_attack import FEASIBLE, INFEASIBLE, UNKNOWN, solve


PS = (4, 6, 8)
TRIALS = 6
RATIO = 9
COMP_FRAC = 0.15


def clique_blocks(n, rng):
    """G cuyo complemento es union de cliques, con Delta(complemento) <= 0.15n."""
    block = max(2, int(COMP_FRAC * n) + 1)
    order = rng.permutation(n)
    C = np.zeros((n, n), dtype=int)
    for start in range(0, n, block):
        B = order[start:start + block]
        C[np.ix_(B, B)] = 1
        C[B, B] = 0
    return 1 - C - np.eye(n, dtype=int)


def make_instance(p, trial, family):
    n = (RATIO + 1) * p
    rng = np.random.default_rng(82471 + 1000 * p + 17 * trial)
    if family == "random-varied":
        G, _ = near_clique(n, COMP_FRAC, rng)
    elif family == "clique-blocks":
        G = clique_blocks(n, rng)
    else:
        raise ValueError(family)
    perm = rng.permutation(n)
    P = perm[:p].tolist()
    W = perm[p:].tolist()
    return G, P, W


def run(p, trials):
    out = "resultados_funsearch/selfreference_nearclique_p%d.json" % p
    rows = []
    if os.path.exists(out):
        with open(out, encoding="utf-8") as fh:
            rows = json.load(fh)

    print("LEMA DE EXTENSION DENSA, EXACTO: |P|=%d, |W|=%d" % (p, RATIO * p),
          flush=True)
    print("familia        trial n  Delta(C) estado       |R| |U|/n", flush=True)
    print("-" * 66, flush=True)
    for family in ("random-varied", "clique-blocks"):
        for trial in range(trials):
            old = next((r for r in rows if r["family"] == family and r["trial"] == trial), None)
            if old is not None:
                continue
            G, P, W = make_instance(p, trial, family)
            status, R = solve(G, P, W, "completo", time_limit=None)
            if status == UNKNOWN:
                raise RuntimeError("solver sin limite devolvio unknown")
            n = G.shape[0]
            C = 1 - G - np.eye(n, dtype=int)
            usize = p + len(R) if R is not None else None
            row = {"P": p, "W": len(W), "n": n, "family": family, "trial": trial,
                   "max_complement_degree": int(C.sum(1).max()), "status": status,
                   "R": len(R) if R is not None else None, "U": usize,
                   "ratio_U": usize / n if usize is not None else None}
            rows.append(row)
            with open(out, "w", encoding="utf-8") as fh:
                json.dump(rows, fh, indent=2)
            print("%-14s %5d %2d %9d %-11s %3s %5s" %
                  (family, trial, n, row["max_complement_degree"], status,
                   str(row["R"]), "%.3f" % row["ratio_U"] if usize is not None else "-"),
                  flush=True)

    print(flush=True)
    for family in ("random-varied", "clique-blocks"):
        rr = [r for r in rows if r["family"] == family and r["trial"] < trials]
        ok = sum(r["status"] == FEASIBLE for r in rr)
        print("%-14s: factible %d/%d" % (family, ok, len(rr)), flush=True)
    print("Un infactible es un contraejemplo candidato; verificar con audit_nearclique_counterexample.py.",
          flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, choices=PS, required=True)
    parser.add_argument("--trials", type=int, default=TRIALS)
    args = parser.parse_args()
    from joblock import single_instance
    single_instance("selfreference_nearclique_p%d.py" % args.p)
    run(args.p, args.trials)
