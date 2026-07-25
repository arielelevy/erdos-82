"""
jw_refined.py — JW es FALSA como dicotomia universal; la forma correcta se restringe.

CONTRAEJEMPLO a JW universal: H = complemento de un grafo triangle-free T.
   alpha(H) = omega(T) = 2   (T triangle-free)  => NO hay triples independientes
   omega(H) = alpha(T)       que por Ramsey R(3,t) puede ser ~sqrt(d log d) = o(d)
Ambas ramas fallan.

PERO el modo de falla queda EXCLUIDO en el regimen que importa:
   si alpha(G[N(u)]) <= 2  entonces  omega(G[N(u)]) >= c*sqrt(d log d)  (Ramsey/Shearer),
   o sea un clique grande en G. En un grafo C-Ramsey omega(G)=O(log n), luego
   sqrt(d log d) <= O(log n)  =>  d <= O(log^2 n): SOLO vertices de grado chico.
=> En grafos Ramsey, todo vertice de grado grande TIENE triples independientes en su vecindario.

Este script verifica: (1) el contraejemplo (alpha=2 con omega/d chico),
(2) la implicacion alpha<=2 => omega grande, (3) el escape en hosts Ramsey-like.
"""
import numpy as np
from itertools import combinations
from erdos82_core import paley_graph, random_graph
from joint_dichotomy import max_escape, omega_greedy, comp


def alpha_exact(H, cap=5):
    d = H.shape[0]
    for size in range(min(d, cap), 0, -1):
        for S in combinations(range(d), size):
            if H[np.ix_(list(S), list(S))].sum() == 0: return size
    return 1


def petersen():
    # Petersen: triangle-free, 10 vertices, alpha=4
    outer = [(i, (i + 1) % 5) for i in range(5)]
    inner = [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    spokes = [(i, 5 + i) for i in range(5)]
    A = np.zeros((10, 10), dtype=int)
    for a, b in outer + inner + spokes: A[a, b] = A[b, a] = 1
    return A


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("(1) CONTRAEJEMPLO: H = complemento de triangle-free => alpha(H)=2, sin triples")
    T = petersen(); H = comp(T); d = H.shape[0]
    print(f"    H=comp(Petersen): d={d}  alpha(H)={alpha_exact(H)}  omega(H)={omega_greedy(H,rng=rng)}"
          f"  max_escape={max_escape(H)}")
    print("    (max_escape = -1 significa: NO hay triples independientes => rama 1 vacia)")
    print("    Asintoticamente alpha(T) ~ sqrt(d log d) para T triangle-free optimo (Ramsey R(3,t)),")
    print("    luego omega(H)/d -> 0 y la rama 2 tambien falla. JW universal es FALSA.")
    print()
    print("(2) La implicacion que salva la cadena: alpha(H)<=2 => omega(H) grande")
    print(f"    {'H':26s} {'d':>4} {'alpha':>6} {'omega':>6} {'omega/sqrt(d)':>14}")
    for name, HH in [("comp(Petersen)", comp(petersen())),
                     ("comp(C5)", comp(np.array([[1 if (i-j)%5 in (1,4) else 0 for j in range(5)] for i in range(5)]))),
                     ("comp(matching d=12)", comp(np.array([[1 if (i//2==j//2 and i!=j) else 0 for j in range(12)] for i in range(12)])))]:
        dd = HH.shape[0]; a = alpha_exact(HH); w = omega_greedy(HH, rng=rng)
        print(f"    {name:26s} {dd:>4} {a:>6} {w:>6} {w/np.sqrt(dd):>14.2f}")
    print()
    print("(3) Escape en hosts Ramsey-like (el regimen que importa: alpha y omega ambos ~log n)")
    print(f"    {'H':16s} {'d':>4} {'alpha':>6} {'omega':>6} {'max escape':>11}")
    for name, HH in [("Paley(13)", paley_graph(13)), ("Paley(17)", paley_graph(17)),
                     ("G(16,1/2)", random_graph(16, 0.5, seed=7)),
                     ("G(20,1/2)", random_graph(20, 0.5, seed=9))]:
        dd = HH.shape[0]
        print(f"    {name:16s} {dd:>4} {alpha_exact(HH):>6} {omega_greedy(HH,rng=rng):>6} {max_escape(HH):>11.3f}")
