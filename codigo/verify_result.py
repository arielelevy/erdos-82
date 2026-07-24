"""
verify_result.py — Verificación rigurosa de un grafo hallado por la búsqueda.

Un ILP con timeout devuelve la mejor solución factible hallada, que es una COTA
INFERIOR de F si no terminó. Por eso re-verificamos el mejor grafo con un límite
de tiempo generoso para confirmar que el F reportado es exacto y no un artefacto
de timeout. Reporta además grado, ω, α y desglose por grado d.
"""
import sys
import json
import numpy as np
from solver_ilp import f_ilp, f_ilp_for_degree
from erdos82_core import greedy_clique, greedy_independent


def load_graph(path: str):
    with open(path) as f:
        data = json.load(f)
    up = np.array(data["best_graph_upper"], dtype=int)
    G = up + up.T
    return G, data


def verify(path: str, time_per_d: float = 60.0):
    G, data = load_graph(path)
    n = G.shape[0]
    print(f"# {path}")
    print(f"n = {n}   F reportado en JSON = {data['best_F']}")
    degs = G.sum(axis=1)
    print(f"grados: min={degs.min()} max={degs.max()} media={degs.mean():.1f}")
    print(f"ω_greedy = {greedy_clique(G)}   α_greedy = {greedy_independent(G)}")
    print(f"Re-verificando F con ILP (time_per_d={time_per_d}s, sin poda de incumbent)...")
    # Sin poda: recorrer todos los d y reportar el máximo subgrafo d-regular por d.
    max_deg = int(degs.max())
    best = 1
    per_d = {}
    for d in range(0, max_deg + 1):
        sz = f_ilp_for_degree(G, d, time_limit=time_per_d, lower_bound=0)
        per_d[d] = sz
        if sz > best:
            best = sz
    print("  tamaño del mayor subgrafo d-regular por grado d:")
    for d, sz in per_d.items():
        mark = "  <-- F" if sz == best else ""
        if sz >= 2:
            print(f"    d={d:2d}: {sz}{mark}")
    print(f"F(G) VERIFICADO = {best}")
    match = best == data["best_F"]
    print(f"coincide con JSON: {match}" + ("" if match else "  *** DISCREPANCIA ***"))
    return best


if __name__ == "__main__":
    paths = sys.argv[1:] or ["resultados_funsearch/best_n22_sa.json"]
    for p in paths:
        verify(p)
        print()
