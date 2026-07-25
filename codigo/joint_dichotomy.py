"""
joint_dichotomy.py — La dicotomia que cerraria el testigo conjunto.

Reformulado dentro del vecindario: sea H = G[N(u)] en d vertices. Se busca
    3 vertices INDEPENDIENTES en H cuyos H-vecindarios no cubran H  (escape proporcional)
CLAIM (dicotomia):  para todo H,  max-escape >= beta'*d   O   omega(H) >= gamma*d.

Caso malo hallado a mano: H = complemento de un factor de triangulos. Los unicos triples
independientes son los triangulos, y cada uno cubre todo menos 3 => escape = 3 (no proporcional).
Pero ahi omega(H) = d/3 (un vertice por triangulo) => clique enorme => rama clique.
Testeamos la dicotomia en familias adversariales.
"""
import numpy as np
from itertools import combinations


def max_escape(H, cap=200000):
    d = H.shape[0]
    best = -1; seen = 0
    for tri in combinations(range(d), 3):
        a, b, c = tri
        if H[a, b] or H[a, c] or H[b, c]: continue
        cov = set()
        for w in tri: cov |= set(np.where(H[w])[0].tolist())
        best = max(best, (d - len(cov)) / d)
        seen += 1
        if seen >= cap: break
    return best   # -1 si no hay triples independientes (alpha <= 2)


def omega_greedy(H, tries=200, rng=None):
    rng = rng or np.random.default_rng(0)
    d = H.shape[0]; best = 1
    for _ in range(tries):
        cl = []
        for v in rng.permutation(d):
            if all(H[v, u] for u in cl): cl.append(v)
        best = max(best, len(cl))
    return best


def comp(A):
    n = A.shape[0]; return (1 - A - np.eye(n, dtype=int)).astype(int)


def triangle_factor(t):
    n = 3 * t; A = np.zeros((n, n), dtype=int)
    for i in range(t):
        for a in range(3):
            for b in range(3):
                if a != b: A[3 * i + a, 3 * i + b] = 1
    return A


def clique_factor(t, k):
    n = k * t; A = np.zeros((n, n), dtype=int)
    for i in range(t):
        for a in range(k):
            for b in range(k):
                if a != b: A[k * i + a, k * i + b] = 1
    return A


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    from erdos82_core import random_graph
    print("DICOTOMIA:  max-escape >= beta'*d   O   omega(H) >= gamma*d")
    print()
    print(f"{'H':32s} {'d':>4} | {'max escape':>10} | {'omega':>6} {'omega/d':>8} | dicotomia ok?")
    print("-" * 76)
    fams = []
    for t in [3, 4, 5]:
        fams.append((f"comp(factor triangulos t={t})", comp(triangle_factor(t))))
    for t in [3, 4]:
        fams.append((f"comp(factor K4 t={t})", comp(clique_factor(t, 4))))
    fams.append(("comp(matching perfecto d=12)", comp(clique_factor(6, 2))))
    for d, p in [(15, 0.5), (18, 0.3), (18, 0.7)]:
        fams.append((f"G({d},{p})", random_graph(d, p, seed=int(rng.integers(10**6)))))
    for name, H in fams:
        d = H.shape[0]
        esc = max_escape(H)
        w = omega_greedy(H, rng=rng)
        # dicotomia: escape decente O clique proporcional
        ok = (esc >= 0.15) or (w / d >= 0.2)
        e_s = "sin triples" if esc < 0 else f"{esc:.3f}"
        print(f"{name:32s} {d:>4} | {e_s:>10} | {w:>6} {w/d:>8.3f} | {ok}")
    print()
    print("Si la dicotomia se cumple siempre => el testigo conjunto existe, o hay clique")
    print("proporcional (que resuelve mod 4 gratis tomando k ≡ 1 mod 4).")
