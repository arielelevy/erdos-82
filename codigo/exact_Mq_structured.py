"""
exact_Mq_structured.py — M_q EXACTO por fórmula en familias estructuradas (sin ILP).

Salta el cuello de botella del ILP: para uniones disjuntas de cliques, M_q se calcula
exactamente con una fórmula, así que podemos medir el factor de pérdida C a n ENORME.

Familia: G = union disjunta de cliques de tamaños s_1..s_t (incluye la construcción
AKS con 2^{s-i} copias de K_{2^i}, que da F = Theta(n/log n)).

Un conjunto U que toma k_i vértices del clique i induce grados k_i - 1 (si k_i>=1).
Condición q-modular: todos los k_i - 1 ≡ c (mod q), es decir k_i ≡ c+1 (mod q).
    M_q = max_c  sum_i  (mayor k <= s_i con k ≡ c+1 mod q, k>=1, o 0 si no existe)
F(G) = mayor conjunto con grados EXACTAMENTE iguales = max_k k * #{i : s_i >= k}
       (tomar exactamente k de cada clique que lo permita; grados todos k-1)
"""
import math


def largest_k_leq_with_residue(s, r, q):
    """mayor k con 1<=k<=s y k ≡ r (mod q); 0 si no existe."""
    if s < 1:
        return 0
    # candidatos: r, r+q, r+2q, ...  (con r en 0..q-1; si r==0 el menor positivo es q)
    start = r if r >= 1 else q
    if start > s:
        return 0
    return start + ((s - start) // q) * q


def M_q_disjoint_cliques(sizes, q):
    best = 0
    for c in range(q):
        r = (c + 1) % q
        tot = sum(largest_k_leq_with_residue(s, r, q) for s in sizes)
        best = max(best, tot)
    return best


def F_disjoint_cliques(sizes):
    """F exacto: max_k k * #{cliques con s_i >= k}."""
    best = 0
    for k in range(1, max(sizes) + 1):
        cnt = sum(1 for s in sizes if s >= k)
        best = max(best, k * cnt)
    return best


def aks_clique_sizes(s):
    """2^{s-i} copias de K_{2^i}, i=0..s.  n=(s+1)2^s."""
    sizes = []
    for i in range(s + 1):
        sizes += [2 ** i] * (2 ** (s - i))
    return sizes


if __name__ == "__main__":
    print("=== M_q EXACTO en la union de cliques AKS (sin ILP, n grande) ===")
    print(f"{'s':>2} {'n':>8} {'F':>7} | " + " ".join(f"M{q:<5d}" for q in [2,4,8,16,32,64]) + "| q*  | C(por nivel, geom)")
    print("-" * 108)
    for s in [4, 6, 8, 10, 12, 14]:
        sizes = aks_clique_sizes(s)
        n = sum(sizes)
        F = F_disjoint_cliques(sizes)
        qs = [2, 4, 8, 16, 32, 64]
        M = {q: M_q_disjoint_cliques(sizes, q) for q in qs}
        # cruce q*: menor q con M_q <= q  (buscando en potencias de 2 y luego fino)
        qstar = None
        q = 2
        while q <= 4 * n:
            if M_q_disjoint_cliques(sizes, q) <= q:
                qstar = q
                break
            q *= 2
        # factor geometrico por nivel entre M2 y M64
        levels = 5  # 2->4->8->16->32->64
        C = (M[2] / max(M[64], 1)) ** (1.0 / levels)
        row = " ".join(f"{M[q]:<6d}" for q in qs)
        print(f"{s:>2} {n:>8} {F:>7} | {row}| {str(qstar):<4s}| {C:.3f}", flush=True)

    print()
    print("Lectura: si C (factor por nivel) crece con n -> el decaimiento se empina (AKS exige C>=2).")
    print("Si C se queda acotado -> cota polinomica (conjetura verdadera con exponente 1/(1+log2 C)).")
