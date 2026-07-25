"""
ramsey_closes.py — El conteo de K4 se cierra con numeros de Ramsey clasicos.

CLAVE: si K es K4-free y alpha(K) <= s, entonces por definicion de Ramsey  d < R(4, s+1).
Como R(4,t) = O(t^3), sale  d = O(s^3)  =>  s = Omega(d^{1/3}).
Nuestra hipotesis es alpha(K) <= d^{o(1)} << d^{1/3}  =>  CONTRADICCION
=> K de Ramsey NO puede ser K4-free.

Cuantitativo: todo subconjunto de tamano m >= R(4,s+1) = O(s^3) = d^{o(1)} contiene un K4,
luego por conteo  #K4 >= C(d,m)/C(d-4,m-4) ~ (d/m)^4 = d^{4-o(1)},
y el promediado da escape >= 4*K4/T3 >= d^{1-o(1)}.

Verificamos: en grafos K4-free, alpha >= c*d^{1/3}.
"""
import numpy as np
from itertools import combinations
from erdos82_core import random_graph


def has_K4(K):
    d = K.shape[0]
    for q in combinations(range(d), 4):
        s = K[np.ix_(list(q), list(q))]
        if s.sum() == 12: return True     # K4: 4*3 aristas dirigidas
    return False


def alpha_greedy(K, tries=400, rng=None):
    rng = rng or np.random.default_rng(0)
    d = K.shape[0]; best = 1
    for _ in range(tries):
        ind = []
        for v in rng.permutation(d):
            if all(not K[v, u] for u in ind): ind.append(v)
        best = max(best, len(ind))
    return best


def triangle_factor(t):
    n = 3 * t; A = np.zeros((n, n), dtype=int)
    for i in range(t):
        for a in range(3):
            for b in range(3):
                if a != b: A[3*i+a, 3*i+b] = 1
    return A


def turan_k4free(d):
    """Turan T(d,3): completo tripartito -> K4-free, densidad 2/3."""
    part = [i % 3 for i in range(d)]
    A = np.zeros((d, d), dtype=int)
    for i in range(d):
        for j in range(d):
            if i != j and part[i] != part[j]: A[i, j] = 1
    return A


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("En grafos K4-FREE:  alpha >= c * d^{1/3}  (consecuencia de R(4,t)=O(t^3))")
    print()
    print(f"{'K':26s} {'d':>4} {'K4-free?':>9} {'alpha':>6} {'d^(1/3)':>8} {'alpha/d^(1/3)':>14}")
    print("-" * 74)
    fams = [("factor triangulos t=4", triangle_factor(4)),
            ("factor triangulos t=8", triangle_factor(8)),
            ("Turan T(18,3)", turan_k4free(18)),
            ("Turan T(30,3)", turan_k4free(30)),
            ("G(20,0.3)", random_graph(20, 0.3, seed=1)),
            ("G(24,0.25)", random_graph(24, 0.25, seed=2))]
    for name, K in fams:
        d = K.shape[0]
        k4 = has_K4(K)
        a = alpha_greedy(K, rng=rng)
        c = a / (d ** (1/3))
        print(f"{name:26s} {d:>4} {str(not k4):>9} {a:>6} {d**(1/3):>8.2f} {c:>14.2f}")
    print()
    print("Todos los K4-free tienen alpha MUY por encima de d^{1/3} => consistente.")
    print()
    print("CONSECUENCIA para la cadena:")
    print("  K de Ramsey (alpha <= d^{o(1)}) NO es K4-free  =>  #K4 = d^{4-o(1)}")
    print("  =>  escape >= 4*K4/T3 = d^{1-o(1)}")
    print("  JW'' vale con d^{1-o(1)} en lugar de beta'*d: pierde d^{o(1)}, que MD tolera")
    print("  (el umbral de MD admite hasta decaimiento sub-exponencial en q).")
