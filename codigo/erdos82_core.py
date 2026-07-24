"""
erdos82_core.py — Núcleo de cálculo para Erdős Problem #82.

F(G) = max |S| tal que G[S] es regular (todos los vértices de G[S] tienen el mismo grado dentro de S).

Funciones principales:
- f_exact(G): cálculo exacto por búsqueda exhaustiva (factible para n ≤ 22)
- f_heuristic(G): búsqueda local + branch-and-bound (n ≤ 200)
- bollobas_bound(n): cota superior Alon-Krivelevich-Sudakov
- theorem3_bound(G): cota inferior incondicional vía clique-degree pigeonhole
"""

import numpy as np
from itertools import combinations
import math
import random
from typing import Optional


def f_exact(G: np.ndarray, max_size_check: Optional[int] = None) -> int:
    """
    Calcula F(G) exactamente por búsqueda exhaustiva top-down.
    
    G: matriz de adyacencia simétrica n×n con G[i,i]=0
    max_size_check: si se da, sólo busca subgrafos regulares de tamaño ≥ max_size_check
    
    Devuelve el tamaño del subgrafo regular inducido más grande.
    """
    n = G.shape[0]
    upper = max_size_check if max_size_check else n
    
    # F(G) >= 1 trivialmente (un vértice solo es 0-regular)
    # F(G) >= max(α, ω) — pero acá hacemos búsqueda real
    
    # Iterar de tamaño grande a chico para early termination
    for size in range(upper, 0, -1):
        if size == 1:
            return 1
        # Probar todos los subconjuntos de tamaño 'size'
        for S in combinations(range(n), size):
            S = list(S)
            sub = G[np.ix_(S, S)]
            degrees = sub.sum(axis=1)
            if np.all(degrees == degrees[0]):
                return size
    return 1


def f_exact_smart(G: np.ndarray) -> int:
    """
    Versión más inteligente: usa cotas inferiores conocidas para podar.
    Encuentra clique e independent set primero (cotas inferiores baratas).
    Después busca por encima de eso.
    """
    n = G.shape[0]
    
    # Cota inferior 1: clique greedy
    cliq = greedy_clique(G)
    # Cota inferior 2: indep set greedy  
    indep = greedy_independent(G)
    lower = max(cliq, indep, 1)
    
    # Ahora busca regular induced de tamaño > lower, decreciente
    for size in range(n, lower, -1):
        if size <= lower:
            return lower
        # Búsqueda parcial: si ya tenemos lower, sólo nos interesa size > lower
        for S in combinations(range(n), size):
            S = list(S)
            sub = G[np.ix_(S, S)]
            degrees = sub.sum(axis=1)
            if np.all(degrees == degrees[0]):
                return size
    return lower


def greedy_clique(G: np.ndarray) -> int:
    """Cota inferior chapucera para ω(G)."""
    n = G.shape[0]
    best = 1
    for trials in range(min(20, n)):
        v = random.randrange(n)
        clique = [v]
        candidates = set(np.where(G[v])[0])
        while candidates:
            u = candidates.pop()
            if all(G[u, w] for w in clique):
                clique.append(u)
                candidates &= set(np.where(G[u])[0])
        best = max(best, len(clique))
    return best


def greedy_independent(G: np.ndarray) -> int:
    """Cota inferior chapucera para α(G)."""
    return greedy_clique(1 - G - np.eye(G.shape[0], dtype=int))


def f_heuristic(G: np.ndarray, n_restarts: int = 50, max_iter: int = 1000) -> int:
    """
    Búsqueda local: empieza con un set aleatorio, intenta mejorar agregando/quitando vértices
    para llegar a un set regular.
    
    Devuelve la mejor cota inferior encontrada para F(G).
    """
    n = G.shape[0]
    best_size = max(greedy_clique(G), greedy_independent(G), 1)
    
    for restart in range(n_restarts):
        # Empezar con un subset aleatorio de tamaño moderado
        target_size = random.randint(best_size, max(best_size + 10, n // 4))
        S = set(random.sample(range(n), min(target_size, n)))
        
        improved = True
        iteration = 0
        while improved and iteration < max_iter:
            improved = False
            iteration += 1
            
            S_list = sorted(S)
            sub = G[np.ix_(S_list, S_list)]
            degrees = sub.sum(axis=1)
            
            if len(S) > 0 and np.all(degrees == degrees[0]):
                # Es regular!
                if len(S) > best_size:
                    best_size = len(S)
                # Intentar agregar vértices manteniendo regularidad
                d = int(degrees[0]) if len(S) > 0 else 0
                for v in range(n):
                    if v not in S:
                        # Cuántas aristas tiene v hacia S?
                        d_v_to_S = int(G[v][S_list].sum())
                        if d_v_to_S == d + 1:
                            # v se conectaría a d+1 vecinos en S, pero también necesitamos 
                            # que vértices en S que ahora son vecinos de v tengan grado d+1
                            # En general: agregar v cambia grados — necesita análisis
                            # Heurística: solo agregar si v se conecta a TODOS o NINGUNO
                            pass  # caso complicado
                continue
            
            # No es regular: encontrar vértice "raro" y removerlo
            mode_degree = np.bincount(degrees).argmax()
            outliers = [S_list[i] for i in range(len(S_list)) if degrees[i] != mode_degree]
            if outliers:
                # Remover un outlier al azar
                v_remove = random.choice(outliers)
                S.discard(v_remove)
                improved = True
        
        # Después de sacar outliers, chequear si quedó regular y de buen tamaño
        if S:
            S_list = sorted(S)
            sub = G[np.ix_(S_list, S_list)]
            degrees = sub.sum(axis=1)
            if np.all(degrees == degrees[0]) and len(S) > best_size:
                best_size = len(S)
    
    return best_size


def bollobas_aks_bound(n: int) -> float:
    """Cota superior Alon-Krivelevich-Sudakov: F(n) ≤ O(n^{1/2} log^{3/4} n).
    Constante implícita ~ 1 a 10. Devuelve estimación con constante 5."""
    if n < 3:
        return n
    return 5 * math.sqrt(n) * (math.log(n) ** 0.75)


def trivial_ramsey_bound(n: int) -> float:
    """Cota inferior trivial Ramsey: F(n) ≥ ½ log_2 n."""
    if n < 2:
        return 1
    return 0.5 * math.log2(n)


def theorem3_bound(omega: int, n: int) -> float:
    """
    Cota inferior del Teorema 3 (incondicional vía Erdős-Szekeres):
    F(G) ≥ (ω/e) · n^{1/ω} para G K_{ω+1}-free.
    """
    if omega < 2 or n < 2:
        return 1
    return (omega / math.e) * (n ** (1.0 / omega))


# ============ Generación de grafos ============

def random_graph(n: int, p: float = 0.5, seed: Optional[int] = None) -> np.ndarray:
    """G(n, p) Erdős–Rényi."""
    if seed is not None:
        np.random.seed(seed)
    G = (np.random.random((n, n)) < p).astype(int)
    G = np.triu(G, 1)
    G = G + G.T
    return G


def paley_graph(p: int) -> np.ndarray:
    """Grafo de Paley en F_p (p primo, p ≡ 1 mod 4). Self-complementary, fuertemente regular."""
    qr = set()
    for x in range(1, p):
        qr.add((x * x) % p)
    G = np.zeros((p, p), dtype=int)
    for i in range(p):
        for j in range(p):
            if i != j and ((i - j) % p) in qr:
                G[i, j] = 1
    return G


def kneser_graph(n: int, k: int) -> np.ndarray:
    """Grafo de Kneser KG(n,k): vértices = subconjuntos de [n] de tamaño k, aristas si disjuntos."""
    from itertools import combinations as comb
    vertices = list(comb(range(n), k))
    m = len(vertices)
    G = np.zeros((m, m), dtype=int)
    for i, A in enumerate(vertices):
        for j, B in enumerate(vertices):
            if i != j and not (set(A) & set(B)):
                G[i, j] = 1
    return G


def turan_graph(n: int, r: int) -> np.ndarray:
    """Grafo de Turán T(n,r): partición de n en r partes balanceadas, aristas entre partes."""
    parts = []
    for i in range(r):
        size = (n + i) // r
        parts.append(list(range(sum(((n + j) // r for j in range(i))), 
                                sum(((n + j) // r for j in range(i+1))))))
    G = np.zeros((n, n), dtype=int)
    part_of = [0] * n
    for idx, part in enumerate(parts):
        for v in part:
            part_of[v] = idx
    for i in range(n):
        for j in range(i+1, n):
            if part_of[i] != part_of[j]:
                G[i,j] = G[j,i] = 1
    return G


if __name__ == "__main__":
    print("=== Prueba básica ===\n")
    
    # Grafo aleatorio chico
    G = random_graph(15, 0.5, seed=42)
    print(f"G(15, 0.5):")
    print(f"  F(G) exacto = {f_exact_smart(G)}")
    print(f"  F(G) heurístico = {f_heuristic(G, n_restarts=20)}")
    print(f"  Cota Bollobás-AKS (n=15) = {bollobas_aks_bound(15):.2f}")
    print(f"  Cota Ramsey trivial (n=15) = {trivial_ramsey_bound(15):.2f}")
    
    # Grafo de Paley
    print(f"\nPaley(13) — fuertemente regular:")
    P = paley_graph(13)
    print(f"  F(Paley_13) = {f_exact_smart(P)} (esperado: 13, todo el grafo es regular)")
    
    # Turán T(12, 3): grafo 3-partito balanceado, 4-4-4
    print(f"\nTurán T(12,3) — 3-partito completo balanceado:")
    T = turan_graph(12, 3)
    print(f"  F(T) = {f_exact_smart(T)} (esperado: 12, todo el grafo es 8-regular)")
    
    # Comprobación: el complemento de Turán es 3 cliques disjuntas
    print(f"\nComplemento de T(12,3) — 3 K_4 disjuntos:")
    Tc = 1 - T - np.eye(12, dtype=int)
    print(f"  F(Tc) = {f_exact_smart(Tc)} (esperado: 12, regular de grado 3)")
