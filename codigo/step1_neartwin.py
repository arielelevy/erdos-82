"""
step1_neartwin.py — PASO 1: Prop C cuantitativa (gemelos exactos -> casi-gemelos).

Prop C usa gemelos EXACTOS: si el par {a,b} tiene el mismo vecindario, todo par elegido aporta
0 o 2 a cada grado, luego los grados son pares y la condicion mod 4 se vuelve mod 2 en el cociente.

Con CASI-gemelos hay un defecto: si a,b difieren en algunos vecinos, un par puede aportar 1
(exactamente uno de los dos es vecino). Formalmente, para v y un par P_j elegido:
    |N(v) cap P_j| en {0,1,2}
y el aporte 1 es el defecto. Escribiendo
    deg_U(v) = 2*e_v + t_v,   e_v = #{j: ambos}, t_v = #{j: exactamente uno}
se tiene   deg_U(v) ≡ 2 e_v + t_v (mod 4).
El plan de Prop C (todos ≡ 0 mod 4) requiere t_v ≡ 0 (mod 2)  Y  2 e_v + t_v ≡ 0 (mod 4).

ESTRATEGIA CUANTITATIVA: acotar el numero de pares DEFECTUOSOS y descartarlos.
Si cada v tiene a lo sumo D pares defectuosos, se pueden eliminar los pares defectuosos
(a lo sumo D por vertice, es decir a lo sumo n*D/2 pares en total) y aplicar Prop C exacta al
resto. El costo es proporcional a D.

Este script mide D en blow-ups con ruido: ¿cuantos pares defectuosos genera el ruido?
"""
import numpy as np


def blowup_noisy(H, flips, rng):
    """2-blow-up de H con 'flips' aristas cambiadas al azar. Devuelve (G, pares)."""
    n = H.shape[0]
    B = np.kron(H, np.ones((2, 2), dtype=int))
    np.fill_diagonal(B, 0)
    for v in range(n):
        B[2*v, 2*v+1] = B[2*v+1, 2*v] = 0
    N = B.shape[0]
    for _ in range(flips):
        a, b = rng.integers(0, N, 2)
        if a != b:
            B[a, b] ^= 1; B[b, a] = B[a, b]
    pairs = [(2*v, 2*v+1) for v in range(n)]
    return B, pairs


def defect_stats(G, pairs):
    """Para cada vertice: cuantos pares le aportan EXACTAMENTE 1 (defectuosos)."""
    per_vertex = []
    N = G.shape[0]
    for v in range(N):
        t = sum(1 for (a, b) in pairs
                if v not in (a, b) and (int(G[v, a]) + int(G[v, b])) == 1)
        per_vertex.append(t)
    bad_pairs = set()
    for (a, b) in pairs:
        for v in range(N):
            if v in (a, b): continue
            if int(G[v, a]) + int(G[v, b]) == 1:
                bad_pairs.add((a, b)); break
    return per_vertex, len(bad_pairs)


if __name__ == "__main__":
    from erdos82_core import random_graph
    rng = np.random.default_rng(0)
    print("PASO 1: cuantificar los pares DEFECTUOSOS que genera el ruido")
    print("(un par es defectuoso si algun vertice ve exactamente uno de sus dos elementos)")
    print()
    print(f"{'|V(H)|':>7} {'N':>4} {'flips':>6} | {'max D por v':>12} {'media D':>9} | "
          f"{'pares malos':>12} {'/ total':>9}")
    print("-" * 70)
    for m in [8, 12]:
        H = random_graph(m, 0.5, seed=int(rng.integers(10**6)))
        for flips in [0, 1, 2, 4, 8]:
            G, pairs = blowup_noisy(H, flips, rng)
            per_v, bad = defect_stats(G, pairs)
            print(f"{m:>7} {G.shape[0]:>4} {flips:>6} | {max(per_v):>12} {np.mean(per_v):>9.2f} | "
                  f"{bad:>12} {bad/len(pairs):>9.2f}")
    print()
    print("Lectura: cada arista de ruido daña a lo sumo O(1) pares (los 2 que toca).")
    print("Si el ruido es r aristas, hay <= 2r pares defectuosos => descartarlos cuesta <= 4r")
    print("vertices, y Prop C exacta se aplica al resto. Perdida LINEAL en el ruido.")
