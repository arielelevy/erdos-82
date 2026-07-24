"""
scaling_test.py — ¿la construcción ganadora mejora la ASINTÓTICA o solo la constante?

Compara F(kernel ganador) vs F(Bollobás) en n crecientes. Si el ratio se mantiene <1 (o
baja) al crecer n -> mejor escala (relevante para la cota superior). Si vuelve a ~1 ->
solo era una mejora de constante a n chico.
"""
import json
import numpy as np
from solver_ilp import f_ilp
from structured_search import graph_from_kernel, kernel_p
from construcciones_extremales import bollobas_aks_graph

with open("resultados_funsearch/best_construction.json") as f:
    th = json.load(f)["theta"]
theta = np.array([th["a"], th["b"], th["c"], th["d"]])
print(f"kernel ganador θ={theta}", flush=True)

NS = [24, 28, 32]
SEEDS = 2
print(f"\n{'n':>4} | {'F_kernel':>8} | {'F_Bollobás':>10} | {'ratio':>6} | F/sqrt(n) kernel")
print("-" * 60)
for n in NS:
    fk = []
    for s in range(SEEDS):
        rng = np.random.default_rng(1000 * s + n)
        U = rng.random((n, n))
        fk.append(f_ilp(graph_from_kernel(n, theta, U), time_limit_per_d=8))
    fb = [f_ilp(bollobas_aks_graph(n, seed=s + 1), time_limit_per_d=8) for s in range(SEEDS)]
    fkm, fbm = float(np.mean(fk)), float(np.mean(fb))
    ratio = fkm / fbm if fbm else float('nan')
    print(f"{n:>4} | {fkm:>8.1f} | {fbm:>10.1f} | {ratio:>6.3f} | {fkm/np.sqrt(n):>.3f}", flush=True)
print("\nSi el ratio se mantiene <1 al crecer n -> la construcción escala mejor que Bollobás.")
print("Si vuelve hacia 1 -> era solo mejora de constante.")
