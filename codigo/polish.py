"""
polish.py — Fase de pulido con tunneling: matar los últimos testigos de tamaño F.

Arranca del mejor grafo F=6 hallado (contador de testigos bajo) e intenta llevar el
contador a 0 con descenso + kicks de escape + reheating. Si lo logra, F baja a 5.
"""
import sys
import json
import numpy as np
from itertools import combinations
from solver_ilp import f_ilp, f_ilp_witness
from gap_closer import count_regular_of_size


def energy(G, ilp_t, cap=None):
    F = f_ilp(G, time_limit_per_d=ilp_t)
    c, part = count_regular_of_size(G, F, cap=cap)
    return F, c, part


def polish(G0, steps, ilp_t, seed, target, cap=None):
    rng = np.random.default_rng(seed)
    cur = G0.copy()
    n = cur.shape[0]
    cF, cC, cPart = energy(cur, ilp_t, cap)
    best = cur.copy(); bestF, bestC = cF, cC
    print(f"  arranque: F={cF} C={cC}", flush=True)
    T = 2.0
    since_improve = 0
    for step in range(steps):
        H = cur.copy()
        # 1-3 flips dirigidos a vértices que participan en testigos
        nflip = 1 + int(rng.random() < 0.4) + int(rng.random() < 0.2)
        for _ in range(nflip):
            if cPart.sum() > 0 and rng.random() < 0.85:
                i = int(rng.choice(n, p=cPart / cPart.sum()))
            else:
                i = int(rng.integers(n))
            j = int(rng.integers(n))
            while j == i:
                j = int(rng.integers(n))
            H[i, j] ^= 1; H[j, i] = H[i, j]
        hF, hC, hPart = energy(H, ilp_t, cap)
        cost = (hF - cF) * 100000 + (hC - cC)
        if cost <= 0 or rng.random() < np.exp(-cost / max(T, 1e-9)):
            cur, cF, cC, cPart = H, hF, hC, hPart
        if (cF, cC) < (bestF, bestC):
            best, bestF, bestC = cur.copy(), cF, cC
            since_improve = 0
            if cC == 0 or cF <= target:
                print(f"  step {step}: F={cF} C={cC}", flush=True)
            if cF <= target:
                print(f"  *** F={cF} <= objetivo {target} en step {step} ***", flush=True)
                return best, cF
        else:
            since_improve += 1
        # reheating si nos estancamos
        T = T * 0.99 if since_improve < 40 else min(T * 1.5, 5.0)
        if since_improve >= 40:
            since_improve = 0
        if step % 25 == 0:
            print(f"step {step:4d} | curF={cF} curC={cC} | bestF={bestF} bestC={bestC} | T={T:.2f}", flush=True)
    return best, bestF


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    target = int(sys.argv[2]) if len(sys.argv) > 2 else 5
    steps = int(sys.argv[3]) if len(sys.argv) > 3 else 700
    with open(f"resultados_funsearch/gapcloser_n{n}.json") as f:
        d = json.load(f)
    up = np.array(d["best_graph_upper"], dtype=int)
    G0 = up + up.T
    print(f"=== polish n={n} objetivo F<={target}, {steps} pasos, desde F={d['best_F']} ===", flush=True)
    best_overall = None; g_overall = None
    for r in range(4):
        g, f = polish(G0, steps, ilp_t=3.0, seed=r, target=target)
        print(f" pulido {r}: F={f}", flush=True)
        if best_overall is None or f < best_overall:
            best_overall, g_overall = f, g
        if best_overall <= target:
            break
    print(f"\n==> polish n={n}: mejor F={best_overall}", flush=True)
    if g_overall is not None and best_overall <= target:
        F, W = f_ilp_witness(g_overall, time_limit_per_d=60)
        print(f"VERIFICADO F={F}", flush=True)
        with open(f"resultados_funsearch/polished_n{n}.json", "w") as fp:
            json.dump({"n": n, "best_F": int(F),
                       "best_graph_upper": np.triu(g_overall, 1).astype(int).tolist()}, fp, indent=2)
        print(f"guardado resultados_funsearch/polished_n{n}.json", flush=True)
