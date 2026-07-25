"""
selfreference_scale.py - barrido exacto de la autorreferencia para |P|=8,10,12.

No hay limites de tiempo. Cada resultado es un testigo verificado o una demostracion de
infactibilidad del MIP. Para cada trial se usa el mismo grafo y W_9 contenido en W_12;
por tanto, factibilidad a razon 9 obliga factibilidad a razon 12. Esa monotonia se comprueba
durante la corrida y cualquier violacion aborta el experimento.

Uso paralelo seguro:
    python -u selfreference_scale.py --p 8
    python -u selfreference_scale.py --p 10
    python -u selfreference_scale.py --p 12

Cada proceso usa su propio lock, log externo y JSON incremental.
"""
import argparse
import json
import os

import numpy as np

from selfreference_attack import FEASIBLE, INFEASIBLE, UNKNOWN, solve


RATIOS = (9, 12)
PS = (8, 10, 12)
TRIALS = 8


def instance(p, trial):
    """Instancia reproducible con W_9 contenido en W_12."""
    max_w = max(RATIOS) * p
    n = p + max_w
    rng = np.random.default_rng(97531 + 1000 * p + trial)
    upper = np.triu((rng.random((n, n)) < 0.5).astype(int), 1)
    G = upper + upper.T
    perm = rng.permutation(n)
    P = perm[:p].tolist()
    Wmax = perm[p:].tolist()
    return G, P, Wmax


def run_p(p, trials=TRIALS):
    if p not in PS:
        raise ValueError("|P| debe ser uno de %s" % (PS,))
    out = "resultados_funsearch/selfreference_scale_exact_p%d.json" % p
    rows = []
    if os.path.exists(out):
        with open(out, encoding="utf-8") as fh:
            rows = json.load(fh)
    done = {(r["trial"], r["ratio"]) for r in rows}

    print("AUTORREFERENCIA EXACTA, SIN LIMITE: |P|=%d" % p, flush=True)
    print("W_9 contenido en W_12; estados: feasible/infeasible; unknown es error.", flush=True)
    print("trial ratio  |W| | soloP       completo     |R|", flush=True)
    print("-" * 58, flush=True)

    for trial in range(trials):
        G, P, Wmax = instance(p, trial)
        by_ratio = {}
        for ratio in RATIOS:
            old = next((r for r in rows if r["trial"] == trial and r["ratio"] == ratio), None)
            if old is not None:
                by_ratio[ratio] = old
                continue
            W = Wmax[:ratio * p]
            base, R0 = solve(G, P, W, "soloP", time_limit=None)
            full, R1 = solve(G, P, W, "completo", time_limit=None)
            if UNKNOWN in (base, full):
                raise RuntimeError("solver sin limite devolvio estado unknown")
            row = {"P": p, "trial": trial, "ratio": ratio, "W": len(W),
                   "n_host": G.shape[0], "soloP": base, "completo": full,
                   "R_soloP": len(R0) if R0 is not None else None,
                   "R_completo": len(R1) if R1 is not None else None}
            rows.append(row)
            by_ratio[ratio] = row
            with open(out, "w", encoding="utf-8") as fh:
                json.dump(rows, fh, indent=2)
            print("%5d %5d %4d | %-11s %-11s %4s" %
                  (trial, ratio, len(W), base, full,
                   str(row["R_completo"])), flush=True)

        for mode in ("soloP", "completo"):
            if by_ratio[9][mode] == FEASIBLE and by_ratio[12][mode] != FEASIBLE:
                raise AssertionError(
                    "violacion de monotonia en trial %d, modo %s: W9 factible pero W12 no" %
                    (trial, mode))

    print(flush=True)
    for ratio in RATIOS:
        rr = [r for r in rows if r["ratio"] == ratio and r["trial"] < trials]
        for mode in ("soloP", "completo"):
            feasible = sum(r[mode] == FEASIBLE for r in rr)
            infeasible = sum(r[mode] == INFEASIBLE for r in rr)
            print("ratio %2d, %-8s: feasible=%d/%d, infeasible=%d/%d" %
                  (ratio, mode, feasible, len(rr), infeasible, len(rr)), flush=True)
    print("Resultado finito exacto; no implica por si solo una cota uniforme en |P|.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--p", type=int, choices=PS)
    parser.add_argument("--trials", type=int, default=TRIALS)
    args = parser.parse_args()
    selected = (args.p,) if args.p is not None else PS
    from joblock import single_instance
    for p in selected:
        single_instance("selfreference_scale_p%d.py" % p)
        run_p(p, args.trials)
