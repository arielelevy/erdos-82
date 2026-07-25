"""
jw_ramsey.py — JW necesita que H sea RAMSEY DE LOS DOS LADOS. Test decisivo.

Reformulacion en el complemento: escape = vecinos comunes de un TRIANGULO en K = complemento(H).

Contraejemplo a JW' (solo omega chico): H = Turan completo multipartito con p partes de tamano d/p.
  omega(H) = p  (chico, incluso p = log d, el regimen Ramsey)
  triples independientes = dentro de una parte  =>  escape = d/p - 3 = o(d)   => FALLA
Pero alpha(H) = d/p es ENORME, y en un host C-Ramsey alpha(G[N(u)]) <= alpha(G) = O(log n).
=> hay que pedir alpha(H) chico TAMBIEN. Regimen correcto: H Ramsey de los dos lados.

Test: ¿el escape se mantiene acotado por abajo en H Ramsey-like (Paley) al crecer d?
"""
import numpy as np
from itertools import combinations
from erdos82_core import paley_graph, random_graph
from joint_dichotomy import max_escape, omega_greedy


def alpha_greedy(H, tries=300, rng=None):
    rng = rng or np.random.default_rng(0)
    d = H.shape[0]; best = 1
    for _ in range(tries):
        ind = []
        for v in rng.permutation(d):
            if all(not H[v, u] for u in ind): ind.append(v)
        best = max(best, len(ind))
    return best


def turan_multipartite(d, p):
    """completo multipartito con p partes casi iguales."""
    part = [i % p for i in range(d)]
    H = np.zeros((d, d), dtype=int)
    for i in range(d):
        for j in range(d):
            if i != j and part[i] != part[j]: H[i, j] = 1
    return H


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("(A) CONTRAEJEMPLO a JW' (omega chico pero alpha enorme): Turan multipartito")
    print(f"    {'d':>4} {'p=omega':>8} {'alpha':>7} {'max escape':>11} {'escape*p/d':>11}")
    for d, p in [(30, 3), (40, 5), (60, 6), (80, 8)]:
        H = turan_multipartite(d, p)
        e = max_escape(H, cap=40000)
        print(f"    {d:>4} {p:>8} {alpha_greedy(H,rng=rng):>7} {e:>11.3f} {e*p:>11.2f}")
    print("    => escape ~ 1/p: se va a cero al crecer p. Pero alpha = d/p es enorme")
    print("       => EXCLUIDO en hosts Ramsey (alpha(G[N(u)]) <= alpha(G) = O(log n)).")
    print()
    print("(B) TEST DECISIVO: H Ramsey-like (Paley), ¿escape acotado al crecer d?")
    print(f"    {'H':14s} {'d':>4} {'alpha':>6} {'omega':>6} {'max escape':>11}")
    for p in [13, 17, 29, 37, 41, 53]:
        H = paley_graph(p); d = p
        e = max_escape(H, cap=200000)
        print(f"    Paley({p}){'':4s} {d:>4} {alpha_greedy(H,rng=rng):>6} "
              f"{omega_greedy(H,rng=rng):>6} {e:>11.3f}", flush=True)
    print()
    print("(C) aleatorios G(d,1/2) (tambien Ramsey-like)")
    for d in [20, 30, 40]:
        H = random_graph(d, 0.5, seed=int(rng.integers(10**6)))
        e = max_escape(H, cap=200000)
        print(f"    G({d},1/2){'':3s} {d:>4} {alpha_greedy(H,rng=rng):>6} "
              f"{omega_greedy(H,rng=rng):>6} {e:>11.3f}", flush=True)
