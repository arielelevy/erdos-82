"""
structured_search.py — Búsqueda sobre CONSTRUCCIONES PARAMETRIZADAS (no grafos sueltos).

Motivación (ver documentos/resultados_funsearch_v1.md §6): un grafo suelto de n=200 no
aporta a la conjetura aunque tenga F bajo, porque no se puede generalizar ni verificar.
Lo que SÍ aporta es una CONSTRUCCIÓN parametrizada por n con F bajo demostrable. Esta
búsqueda evoluciona el "kernel" W(x,y) de un grafo inhomogéneo (x=i/n), del cual se puede
generar un grafo para cualquier n. Bollobás-AKS es el caso W(x,y)=p(x)p(y), p(x)=1/4+x/2.

Ventaja: lo que gane ES una fórmula → analizable a mano → puede volverse teorema (mejor
cota superior sobre f(n)). Para F bajo hacen falta grados desparejos, que el gradiente
p(x) provee por diseño (mata subgrafos regulares grandes).

Objetivo: hallar θ=(a,b,c) con p(x)=clip(a+b·x+c·x²) cuyo F(n) escale MEJOR que Bollobás.
Evaluación con números aleatorios comunes (misma matriz U por n) → comparación limpia.
"""
import json
import numpy as np
from solver_ilp import f_ilp
from construcciones_extremales import bollobas_aks_graph

N_EVAL = [16, 20, 24]          # n donde el ILP es exacto y rápido
SEEDS_PER_N = 2                # promediar sobre realizaciones (num. aleatorios comunes)
ILP_T = 5.0


def kernel_p(x, theta):
    a, b, c, d = theta
    return np.clip(a + b * x + c * x * x, 0.03, 0.97)


def graph_from_kernel(n, theta, U):
    """Grafo inhomogéneo: arista (i,j) sii U[i,j] < W(x_i,x_j), x=i/(n-1),
    con W(x,y)=clip(p(x)p(y) + d·|x-y|).  d rompe la estructura producto."""
    a, b, c, d = theta
    x = np.arange(n) / max(1, n - 1)
    p = kernel_p(x, theta)
    W = np.outer(p, p) + d * np.abs(x[:, None] - x[None, :])
    W = np.clip(W, 0.03, 0.97)
    up = np.triu((U < W).astype(int), 1)
    return up + up.T


# matrices U fijas por n (números aleatorios comunes para toda la búsqueda)
_U_CACHE = {}
def get_U(n, seed):
    key = (n, seed)
    if key not in _U_CACHE:
        rng = np.random.default_rng(1000 * seed + n)
        _U_CACHE[key] = rng.random((n, n))
    return _U_CACHE[key]


# referencia: F de Bollobás-AKS por n (fija)
_BOLLOBAS_REF = {}
def bollobas_ref(n):
    if n not in _BOLLOBAS_REF:
        vals = [f_ilp(bollobas_aks_graph(n, seed=s), time_limit_per_d=ILP_T) for s in (1, 2)]
        _BOLLOBAS_REF[n] = float(np.mean(vals))
    return _BOLLOBAS_REF[n]


def evaluate(theta):
    """score = promedio_n F_θ(n)/F_Bollobás(n). <1 => mejora a Bollobás. También F crudo."""
    ratios = []
    raw = {}
    for n in N_EVAL:
        fs = [f_ilp(graph_from_kernel(n, theta, get_U(n, s)), time_limit_per_d=ILP_T)
              for s in range(SEEDS_PER_N)]
        fmean = float(np.mean(fs))
        raw[n] = fmean
        ratios.append(fmean / bollobas_ref(n))
    return float(np.mean(ratios)), raw


def search(steps=120, seed=0, verbose=True):
    rng = np.random.default_rng(seed)
    # arrancar de Bollobás: p(x)=1/4 + x/2  => a=0.25,b=0.5,c=0, d=0 (sin término distancia)
    theta = np.array([0.25, 0.5, 0.0, 0.0])
    score, raw = evaluate(theta)
    best_theta, best_score, best_raw = theta.copy(), score, raw
    if verbose:
        ref = {n: round(bollobas_ref(n), 2) for n in N_EVAL}
        print(f"Bollobás ref F por n: {ref}", flush=True)
        print(f"arranque θ={theta} score={score:.3f} F={raw}", flush=True)
    T = 0.15
    for step in range(steps):
        cand = theta + rng.normal(0, T, size=4)
        cand[0] = np.clip(cand[0], 0.0, 1.0)
        cand[1] = np.clip(cand[1], -1.5, 1.5)
        cand[2] = np.clip(cand[2], -1.5, 1.5)
        cand[3] = np.clip(cand[3], -0.5, 0.5)
        cscore, craw = evaluate(cand)
        if cscore < score or rng.random() < np.exp(-(cscore - score) / max(T, 1e-9)):
            theta, score, raw = cand, cscore, craw
            if cscore < best_score:
                best_theta, best_score, best_raw = cand.copy(), cscore, craw
                if verbose:
                    print(f"  step {step:3d}: NUEVO MEJOR score={cscore:.3f} "
                          f"θ=({cand[0]:.3f},{cand[1]:.3f},{cand[2]:.3f},{cand[3]:.3f}) F={craw}", flush=True)
        T *= 0.99
        if verbose and step % 20 == 0:
            print(f"step {step:3d} | score={score:.3f} best={best_score:.3f} | T={T:.3f}", flush=True)
    return best_theta, best_score, best_raw


if __name__ == "__main__":
    import sys
    steps = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    print("=== búsqueda de construcciones parametrizadas (kernel inhomogéneo) ===", flush=True)
    theta, score, raw = search(steps=steps)
    a, b, c, d = theta
    print(f"\n=== MEJOR CONSTRUCCIÓN ===", flush=True)
    print(f"  p(x) = clip({a:.4f} + {b:.4f}·x + {c:.4f}·x², 0.03, 0.97)", flush=True)
    print(f"  W(x,y) = clip(p(x)·p(y) + {d:.4f}·|x-y|, 0.03, 0.97),   x = i/(n-1)", flush=True)
    print(f"  score (F/F_Bollobás promedio) = {score:.3f}   {'<-- MEJORA' if score < 1 else '(no mejora)'}", flush=True)
    ref = {n: round(bollobas_ref(n), 2) for n in N_EVAL}
    print(f"  F por n: {raw}", flush=True)
    print(f"  Bollobás ref: {ref}", flush=True)
    with open("resultados_funsearch/best_construction.json", "w") as f:
        json.dump({"kernel": "p(x)=clip(a+b x+c x^2), W=clip(p(x)p(y)+d|x-y|)",
                   "theta": {"a": float(a), "b": float(b), "c": float(c), "d": float(d)},
                   "score_ratio_to_bollobas": score, "F_by_n": raw,
                   "bollobas_ref": {n: bollobas_ref(n) for n in N_EVAL}}, f, indent=2)
    print("guardado resultados_funsearch/best_construction.json", flush=True)
