"""
process_3star.py — La contabilidad: correr el proceso de FK con 3-ESTRELLAS y medir el invariante.

FK (Teorema 3) crece un matching manteniendo  |X_i| >= |V \ V_i| / 40,  donde
    X_i = N(U_i) \ (W_i u N(W_i))        (el "lado lejano")
    V_i = V \ N(U_i u W_i)               (la parte intacta)
y corre mientras |V_i| >= n/2.

Version mod 4: en cada paso agregamos u MAS 3 vecinos privados independientes (consume 4
vertices en vez de 2). La pregunta: ¿sobrevive el invariante |X_i| >= c |V \ V_i| con c>0?
Las constantes no afectan la linealidad, asi que basta que c este acotado por abajo.
"""
import numpy as np
from erdos82_core import random_graph


def three_independent_in(G, u, allowed):
    """3 vecinos de u dentro de 'allowed', pairwise no adyacentes."""
    N = [w for w in allowed if G[u, w]]
    for i in range(len(N)):
        for j in range(i + 1, len(N)):
            if G[N[i], N[j]]: continue
            for k in range(j + 1, len(N)):
                if not G[N[i], N[k]] and not G[N[j], N[k]]:
                    return [N[i], N[j], N[k]]
    return None


def run_process(G, verbose=False):
    n = G.shape[0]
    U, W = [], []
    ratios = []
    while True:
        NUW = set()
        for z in U + W: NUW |= set(np.where(G[z])[0].tolist())
        V_i = [v for v in range(n) if v not in NUW and v not in U and v not in W]
        if len(V_i) < n / 2: break
        # X_i = N(U) \ (W u N(W))
        NU = set()
        for z in U: NU |= set(np.where(G[z])[0].tolist())
        NW = set(W)
        for z in W: NW |= set(np.where(G[z])[0].tolist())
        X_i = NU - NW
        removed = n - len(V_i)
        if removed > 0:
            ratios.append(len(X_i) / removed)
        # elegir u en V_i con 3 vecinos independientes en V_i, maximizando d(u,V_i)
        best = None
        for u in sorted(V_i, key=lambda z: -sum(G[z, w] for w in V_i)):
            tri = three_independent_in(G, u, [w for w in V_i if w != u])
            if tri: best = (u, tri); break
        if best is None: break
        u, tri = best
        U.append(u); W.extend(tri)
        if verbose:
            print(f"    paso: |U|={len(U)} |W|={len(W)} |X|={len(X_i)} |V_i|={len(V_i)} "
                  f"ratio={ratios[-1] if ratios else 0:.3f}")
    return ratios, len(U)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("Proceso de FK con 3-ESTRELLAS: invariante |X_i| >= c |V \ V_i|")
    print("(FK logra c=1/40 con matchings; basta que c este acotado por abajo)")
    print()
    print(f"{'n':>4} {'p':>5} | {'pasos':>6} {'min ratio':>10} {'ratio final':>12} | c >= 1/40?")
    print("-" * 60)
    for n in [40, 60, 80]:
        for p in [0.3, 0.5]:
            G = random_graph(n, p, seed=int(rng.integers(10**6)))
            ratios, steps = run_process(G)
            if not ratios:
                print(f"{n:>4} {p:>5} | {steps:>6} {'(sin datos)':>10}")
                continue
            mn = min(ratios); fin = ratios[-1]
            print(f"{n:>4} {p:>5} | {steps:>6} {mn:>10.3f} {fin:>12.3f} | {mn >= 1/40}")
    print()
    print("Si min ratio se mantiene bien por encima de 0 => el invariante sobrevive con")
    print("3-estrellas y la contabilidad de la rama de expansion cierra (modulo constantes).")
