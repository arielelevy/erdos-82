"""
joint_witness.py — El ultimo eslabon: ¿existe siempre un TESTIGO CONJUNTO?

Se necesita: u con 3 vecinos independientes w1,w2,w3 tales que
    |N(u) menos (N(w1) u N(w2) u N(w3))| >= beta' * d(u)
Si los 3 mates cubren N(u), entonces N(u) queda DOMINADO por 3 vertices. Medimos, para cada u,
el maximo escape sobre todos los triples independientes de N(u).
"""
import numpy as np
from itertools import combinations
from erdos82_core import random_graph, paley_graph


def best_escape(G, u, cap=4000):
    """max sobre triples independientes en N(u) de |N(u) menos union N(w_i)| / d(u)."""
    N = np.where(G[u])[0].tolist()
    d = len(N)
    if d < 3: return None
    Nset = set(N)
    best = -1.0
    seen = 0
    for tri in combinations(N, 3):
        a, b, c = tri
        if G[a, b] or G[a, c] or G[b, c]: continue      # deben ser independientes
        seen += 1
        cov = set()
        for w in tri: cov |= set(np.where(G[w])[0].tolist())
        esc = len(Nset - cov) / d
        best = max(best, esc)
        if seen >= cap: break
    return None if best < 0 else best


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("Testigo conjunto: max escape sobre triples independientes de N(u)")
    print()
    print(f"{'grafo':16s} {'n':>4} | {'min sobre u':>11} {'media':>7} {'max':>6} | escape >= 0.1?")
    print("-" * 66)
    cases = [("G(n,0.2)", random_graph(50, 0.2, seed=1), 50),
             ("G(n,0.35)", random_graph(50, 0.35, seed=2), 50),
             ("G(n,0.5)", random_graph(50, 0.5, seed=3), 50),
             ("G(n,0.5) n=80", random_graph(80, 0.5, seed=4), 80),
             ("G(n,0.7)", random_graph(50, 0.7, seed=5), 50),
             ("Paley(37)", paley_graph(37), 37),
             ("Paley(41)", paley_graph(41), 41)]
    for name, G, n in cases:
        vals = [v for v in (best_escape(G, u) for u in range(n)) if v is not None]
        if not vals:
            print(f"{name:16s} {n:>4} | (sin triples independientes)"); continue
        mn, mean, mx = min(vals), float(np.mean(vals)), max(vals)
        print(f"{name:16s} {n:>4} | {mn:>11.3f} {mean:>7.3f} {mx:>6.3f} | {mn >= 0.1}")
    print()
    print("Si el MINIMO sobre u se mantiene acotado por abajo => el testigo conjunto existe")
    print("para TODO vertice, y la rama de expansion mod 4 cierra.")
