"""
near_twin.py — Hueco (i): extender Prop C de gemelos EXACTOS a CASI-gemelos.

Motivacion: el Lema 2.5 de FK, en la rama |L| pequeño, produce clusters U_i que son disjuntos
Y SIN ARISTAS entre si, con vecindarios casi identicos dentro de cada cluster. Entonces:
  - cluster casi-independiente -> grados 0 ≡ 0 (mod 4), gratis
  - cluster casi-clique de tamano s -> tomar k ≡ 1 (mod 4) da grados k-1 ≡ 0 (mod 4), pierde <=3
Aca testeamos el caso realista: blow-ups CON RUIDO (= casi-blow-up), midiendo si Gallai mod 4
sigue dando Omega(n) y cuanto cuesta el ruido.
"""
import numpy as np
import pulp
from erdos82_core import random_graph


def blowup_noisy(H, t, flips, rng):
    n = H.shape[0]
    B = np.kron(H, np.ones((t, t), dtype=int))
    np.fill_diagonal(B, 0)
    for v in range(n):                       # sin aristas dentro de la clase
        for i in range(t):
            for j in range(t):
                if i != j: B[t * v + i, t * v + j] = 0
    N = B.shape[0]
    for _ in range(flips):                   # ruido: rompe la gemelidad exacta
        a, b = rng.integers(0, N, 2)
        if a != b: B[a, b] ^= 1; B[b, a] = B[a, b]
    return B


def gallai_mod4(G, tlim=30.0):
    n = G.shape[0]
    prob = pulp.LpProblem("g", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x{v}", cat="Binary") for v in range(n)]
    k = [pulp.LpVariable(f"k{v}", lowBound=0, upBound=n // 4 + 1, cat="Integer") for v in range(n)]
    prob += pulp.lpSum(x)
    for v in range(n):
        deg = pulp.lpSum(x[u] for u in range(n) if G[v, u])
        prob += deg - 4 * k[v] <= n * (1 - x[v])
        prob += 4 * k[v] - deg <= n * (1 - x[v])
    prob.solve(pulp.PULP_CBC_CMD(msg=0, timeLimit=tlim))
    U = [v for v in range(n) if (x[v].value() or 0) > 0.5]
    if U and not np.all(G[np.ix_(U, U)].sum(1) % 4 == 0):
        return 0
    return len(U)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("Gallai mod 4 en blow-ups CON RUIDO (casi-gemelos = rama |L| pequeno de FK)")
    print()
    print(f"{'|V(H)|':>7} {'t':>2} {'N':>4} {'ruido':>6} | {'|U| (≡0 mod4)':>14} {'|U|/N':>7}")
    print("-" * 54)
    for m, t in [(8, 2), (10, 2), (8, 3)]:
        H = random_graph(m, 0.5, seed=int(rng.integers(10**6)))
        for flips in [0, 2, 5, 10]:
            G = blowup_noisy(H, t, flips, rng)
            N = G.shape[0]
            s = gallai_mod4(G, 30.0)
            print(f"{m:>7} {t:>2} {N:>4} {flips:>6} | {s:>14} {s/N:>7.2f}", flush=True)
    print()
    print("Si |U|/N se mantiene alto al crecer el ruido => Prop C es ROBUSTA a casi-gemelos")
    print("y la rama |L| pequeno de FK queda cubierta (modulo el analisis cuantitativo).")
