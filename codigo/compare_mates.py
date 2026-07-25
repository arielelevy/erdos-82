"""
compare_mates.py — El punto critico de la contabilidad: ¿los 3 mates se TRAGAN el lado lejano X?

X = N(U) menos (W u N(W)).  Con 1 mate (FK) hace falta que N(u) escape de UN vecindario, y FK lo
garantiza eligiendo la arista uv que atestigua u en L (|N(u) menos N(v)| >= beta|N(u) u N(v)|).
Con 3 mates hace falta que N(u) escape de TRES vecindarios — demanda mucho mas fuerte.
Medimos |X| en ambos casos.
"""
import numpy as np
from erdos82_core import random_graph
from process_3star import three_independent_in


def X_after_one_step(G, u, mates):
    n = G.shape[0]
    NU = set(np.where(G[u])[0].tolist())
    NW = set(mates)
    for w in mates: NW |= set(np.where(G[w])[0].tolist())
    return NU - NW


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("¿Se traga X el lado lejano al usar 3 mates en vez de 1?")
    print()
    print(f"{'n':>4} {'p':>5} | {'|N(u)|':>7} | {'|X| 1 mate':>11} | {'|X| 3 mates':>12} | colapso?")
    print("-" * 62)
    for n in [40, 60, 100]:
        for p in [0.2, 0.35, 0.5]:
            G = random_graph(n, p, seed=int(rng.integers(10**6)))
            # elegir u de grado alto con 3 vecinos independientes
            best = None
            for u in sorted(range(n), key=lambda z: -G[z].sum()):
                tri = three_independent_in(G, u, [w for w in range(n) if w != u])
                if tri: best = (u, tri); break
            if best is None: continue
            u, tri = best
            x1 = len(X_after_one_step(G, u, [tri[0]]))
            x3 = len(X_after_one_step(G, u, tri))
            deg = int(G[u].sum())
            col = "SI" if x3 == 0 else ("casi" if x3 < 0.1 * deg else "no")
            print(f"{n:>4} {p:>5} | {deg:>7} | {x1:>11} | {x3:>12} | {col}")
    print()
    print("Si |X| con 3 mates colapsa a ~0 => la rama de expansion NO cierra con 3-estrellas:")
    print("los tres vecindarios cubren N(u) y no queda lado lejano que explotar.")
