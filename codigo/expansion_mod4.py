"""
expansion_mod4.py — Hueco (ii): analogo mod 4 del Lema 2.3 de FK (rama de expansion).

FK (mod 2), Lema 2.3: con un matching semi-inducido, cada u en U0 tiene un toggle PRIVADO de
+1 (su pareja del matching, que solo lo toca a el) para corregir su paridad; y el lado X se
arregla con Gallai (grados pares dentro) + paridad impar hacia U0.

Analogo mod 4:
  - reemplazar el matching por 3 PENDIENTES PRIVADOS por vertice de U  => toggle en {0,1,2,3}
    (es exactamente el Lema 7.1: absorcion por vecinos privados)
  - tomar X INDEPENDIENTE  => grados internos 0, sin necesidad de un Gallai mod 4 anidado
    (evita la circularidad)
  - elegir U0 al azar y quedarse con  X1 = {x en X : deg(x,U0) ≡ 1 mod 4}  (~|X|/4)
  - fijar cada u con sus pendientes:  #pendientes = (1 - deg(u,X1)) mod 4
  Objetivo: TODOS los grados ≡ 1 (mod 4). Los pendientes tienen grado 1 ✓.
"""
import numpy as np


def build(m, xsize, rng, p=0.5):
    """U de tamano m, 3 pendientes privados por u, X independiente con aristas U-X aleatorias."""
    n = m + 3 * m + xsize
    G = np.zeros((n, n), dtype=int)
    U = list(range(m))
    P = {u: [m + 3 * u + i for i in range(3)] for u in U}
    X = list(range(4 * m, 4 * m + xsize))
    for u in U:
        for w in P[u]:
            G[u, w] = G[w, u] = 1                     # pendiente privado
    for x in X:
        for u in U:
            if rng.random() < p:
                G[u, x] = G[x, u] = 1                 # aristas U-X
    return G, U, P, X


def run(m, xsize, rng, trials=40):
    G, U, P, X = build(m, xsize, rng)
    best = None
    for _ in range(trials):
        U0 = [u for u in U if rng.random() < 0.5]
        if not U0: continue
        X1 = [x for x in X if sum(G[x, u] for u in U0) % 4 == 1]
        if not X1: continue
        S = set(U0) | set(X1)
        for u in U0:                                   # corregir u con sus pendientes
            need = (1 - sum(G[u, x] for x in X1)) % 4
            if need > 3: continue
            for i in range(need): S.add(P[u][i])
        Sl = sorted(S)
        degs = G[np.ix_(Sl, Sl)].sum(1)
        ok = np.all(degs % 4 == 1)
        if ok and (best is None or len(Sl) > best[0]):
            best = (len(Sl), G.shape[0])
    return best


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("Analogo mod 4 de la rama de expansion (3 pendientes privados + X independiente)")
    print("Objetivo: TODOS los grados ≡ 1 (mod 4)")
    print()
    print(f"{'|U|':>4} {'|X|':>4} {'n total':>8} | {'|S| logrado':>12} {'|S|/n':>7} | valido?")
    print("-" * 56)
    for m, xs in [(4, 12), (6, 20), (8, 28), (10, 40), (12, 60)]:
        r = run(m, xs, rng, trials=60)
        if r is None:
            print(f"{m:>4} {xs:>4} {'-':>8} | {'no hallado':>12}")
        else:
            s, n = r
            print(f"{m:>4} {xs:>4} {n:>8} | {s:>12} {s/n:>7.2f} | True")
    print()
    print("Si |S|/n se mantiene acotado por abajo => el analogo mod 4 de la rama de expansion")
    print("FUNCIONA, con 3 pendientes privados en lugar del matching y X independiente.")
