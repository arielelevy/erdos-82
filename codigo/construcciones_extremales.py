"""
construcciones_extremales.py — Construcciones específicas que dan upper bounds para F(n).

1. Bollobás-AKS: G(n,P) con P_{ij} = p_i*p_j, p_i = 1/4 + i/(2n).
   Da F(n) ≤ O(n^{1/2} log^{3/4} n).

2. Disjoint cliques (AKS para c-nearly-regular):
   G = union(2^{s-i} copies of K_{2^i}, i=0..s) 
   con n = (s+1)·s^s. Para c-regular con c≥2.1.

3. Random regular sparse: G(n,d) random d-regular.
"""

import numpy as np
import math
from typing import Optional


def bollobas_aks_graph(n: int, seed: Optional[int] = None) -> np.ndarray:
    """
    Construcción extremal Bollobás-AKS:
    P_{ij} = p_i * p_j donde p_i = 1/4 + i/(2n).
    
    Esta es la construcción que da F(n) ≤ O(n^{1/2} log^{3/4} n) en AKS [Theorem (iii)].
    Los grados crecen aproximadamente linealmente en i, lo cual hace difícil encontrar
    subsets regulares grandes.
    """
    if seed is not None:
        np.random.seed(seed)
    
    p = np.array([1/4 + i/(2*n) for i in range(n)])
    P = np.outer(p, p)  # P[i,j] = p_i * p_j
    
    # Generar aristas independientes para i<j con prob P[i,j]
    G = np.zeros((n, n), dtype=int)
    R = np.random.random((n, n))
    upper = np.triu(R < P, k=1).astype(int)
    G = upper + upper.T
    return G


def disjoint_cliques_graph(s: int) -> np.ndarray:
    """
    Construcción de Erdős/AKS para c-nearly-regular upper bound:
    G = unión disjunta de 2^{s-i} copias de K_{2^i}, para i=0..s.
    n = sum_{i=0}^{s} 2^{s-i} * 2^i = (s+1) * 2^s
    
    Cada clique de tamaño 2^i tiene grado constante 2^i - 1.
    Como hay cliques de todos los tamaños 1, 2, 4, ..., 2^s, los grados son TODOS DISTINTOS.
    Cualquier subset regular debe quedarse dentro de un solo "nivel" o ser independiente.
    
    Esto da F(G) ≤ tamaño del nivel más grande = 2^s.
    n = (s+1) * 2^s, entonces 2^s ≈ n/log(n), F(G) = O(n/log n).
    Esto es el upper bound (i) de AKS para c≥2.1, NO para c=1.
    """
    n = (s + 1) * (2 ** s)
    G = np.zeros((n, n), dtype=int)
    pos = 0
    for i in range(s + 1):
        clique_size = 2 ** i
        num_cliques = 2 ** (s - i)
        for c in range(num_cliques):
            for u in range(pos, pos + clique_size):
                for v in range(u + 1, pos + clique_size):
                    G[u, v] = G[v, u] = 1
            pos += clique_size
    return G


def perturbed_paley(p: int, n_extra_edges: int = 0, seed: Optional[int] = None) -> np.ndarray:
    """
    Paley graph perturbado: empezar con Paley(p) (n=p, fuertemente regular)
    y agregar/quitar n_extra_edges aristas al azar.
    
    Esto rompe la regularidad global, forzando F < n.
    """
    from erdos82_core import paley_graph
    if seed is not None:
        np.random.seed(seed)
    
    G = paley_graph(p)
    n = p
    
    # Agregar/quitar aristas aleatorias
    for _ in range(abs(n_extra_edges)):
        i = np.random.randint(n)
        j = np.random.randint(n)
        if i == j:
            continue
        if n_extra_edges > 0:
            # Agregar (si no existe)
            if G[i, j] == 0:
                G[i, j] = G[j, i] = 1
        else:
            # Quitar (si existe)
            if G[i, j] == 1:
                G[i, j] = G[j, i] = 0
    return G


def random_regular_graph(n: int, d: int, seed: Optional[int] = None) -> np.ndarray:
    """
    Grafo aleatorio d-regular usando configuration model (best effort).
    Si n*d es impar o no se puede, ajusta.
    """
    if seed is not None:
        np.random.seed(seed)
    
    if (n * d) % 2 != 0:
        d = d - 1  # ajuste
    
    # Configuration model
    stubs = []
    for v in range(n):
        stubs.extend([v] * d)
    
    np.random.shuffle(stubs)
    
    G = np.zeros((n, n), dtype=int)
    used = set()
    for k in range(0, len(stubs), 2):
        u, v = stubs[k], stubs[k+1]
        if u != v and (u, v) not in used and (v, u) not in used:
            G[u, v] = G[v, u] = 1
            used.add((u, v))
    return G


# ============ Búsqueda local POTENTE para n=200 ============

def f_simulated_annealing(G: np.ndarray, n_restarts: int = 5,
                           max_iter: int = 5000, T_start: float = 2.0, 
                           T_end: float = 0.01, verbose: bool = False) -> int:
    """
    Búsqueda por simulated annealing buscando subsets regulares grandes.
    
    Para cada restart:
    - Empezar con un subset aleatorio
    - En cada paso: agregar/quitar/swap vértice; aceptar con prob exp(-ΔE/T)
    - E(S) = -|S| + λ·(# vértices con grado ≠ moda)
    
    Devuelve mejor cota inferior encontrada para F(G).
    """
    import random
    n = G.shape[0]
    best_overall = 1
    
    for restart in range(n_restarts):
        # Estado inicial
        target = max(10, n // 10)
        S = set(random.sample(range(n), min(target, n)))
        
        best_local = 1
        
        for it in range(max_iter):
            T = T_start * (T_end / T_start) ** (it / max_iter)
            
            # Movida: con prob 1/3 agregar, 1/3 quitar, 1/3 swap
            move = random.random()
            S_list = sorted(S)
            
            if move < 0.33 and len(S) < n:
                # agregar
                v_add = random.choice([v for v in range(n) if v not in S])
                S_new = S | {v_add}
            elif move < 0.66 and len(S) > 1:
                # quitar
                v_rem = random.choice(S_list)
                S_new = S - {v_rem}
            else:
                # swap
                if len(S) == 0 or len(S) == n:
                    continue
                v_in = random.choice(S_list)
                v_out = random.choice([v for v in range(n) if v not in S])
                S_new = (S - {v_in}) | {v_out}
            
            # Evaluar nueva config
            S_new_list = sorted(S_new)
            sub = G[np.ix_(S_new_list, S_new_list)]
            degrees = sub.sum(axis=1)
            
            if len(degrees) == 0:
                continue
            
            # Costo: cuántos vértices están "mal" (grado != moda)
            # Buscar la moda y contar outliers
            unique, counts = np.unique(degrees, return_counts=True)
            best_d = unique[counts.argmax()]
            outliers = int(np.sum(degrees != best_d))
            
            # Si todos están en la moda, es regular!
            if outliers == 0:
                # Mantener sólo vértices con grado = best_d
                size = len(S_new_list)
                if size > best_local:
                    best_local = size
                if size > best_overall:
                    best_overall = size
                S = S_new
                continue
            
            # Costo: penaliza outliers, premia tamaño
            new_cost = -len(S_new) + 3.0 * outliers
            
            # Estado actual
            sub_old = G[np.ix_(S_list, S_list)]
            deg_old = sub_old.sum(axis=1)
            if len(deg_old) > 0:
                u_old, c_old = np.unique(deg_old, return_counts=True)
                d_old = u_old[c_old.argmax()]
                out_old = int(np.sum(deg_old != d_old))
            else:
                out_old = 0
            old_cost = -len(S) + 3.0 * out_old
            
            delta = new_cost - old_cost
            
            if delta < 0 or random.random() < math.exp(-delta / T):
                S = S_new
        
        # Final: extraer subset regular maximal de S
        if len(S) > 0:
            S_list = sorted(S)
            sub = G[np.ix_(S_list, S_list)]
            degrees = sub.sum(axis=1)
            unique, counts = np.unique(degrees, return_counts=True)
            best_d = unique[counts.argmax()]
            S_clean = [S_list[i] for i in range(len(S_list)) if degrees[i] == best_d]
            
            # Iterar limpiando hasta estabilizar
            while True:
                if not S_clean:
                    break
                sub = G[np.ix_(S_clean, S_clean)]
                deg = sub.sum(axis=1)
                if np.all(deg == best_d):
                    break
                S_clean = [S_clean[i] for i in range(len(S_clean)) if deg[i] == best_d]
            
            if S_clean and len(S_clean) > best_overall:
                # Verificar que es regular
                sub = G[np.ix_(S_clean, S_clean)]
                deg = sub.sum(axis=1)
                if np.all(deg == deg[0]):
                    best_overall = len(S_clean)
        
        if verbose:
            print(f"    restart {restart+1}: best so far = {best_overall}")
    
    return best_overall


def f_lower_bound_smart(G: np.ndarray, time_budget: float = 30.0) -> int:
    """
    Combina varias estrategias para dar cota inferior decente para F(G).
    1. Greedy clique
    2. Greedy independent set
    3. Random regular degree search (para cada d, búsqueda local rápida)
    4. Simulated annealing
    """
    import time
    from erdos82_core import greedy_clique, greedy_independent
    
    start = time.time()
    n = G.shape[0]
    
    # 1, 2: cotas baratas
    cliq = greedy_clique(G)
    indep = greedy_independent(G)
    best = max(cliq, indep, 1)
    
    # 3: para cada grado d, búsqueda greedy rápida
    total_degrees = G.sum(axis=1)
    max_d = int(total_degrees.max())
    
    # Distribuir el budget
    remaining = time_budget - (time.time() - start)
    if remaining > 5:
        # SA
        sa_budget = remaining * 0.7
        sa_iters = int(2000 * (sa_budget / 30.0))
        sa_iters = max(500, min(sa_iters, 5000))
        sa = f_simulated_annealing(G, n_restarts=3, max_iter=sa_iters)
        best = max(best, sa)
    
    return best


if __name__ == "__main__":
    import time
    print("=== Construcciones extremales ===\n")
    
    # 1. Disjoint cliques (AKS upper bound c≥2.1)
    print("Disjoint cliques G = ∪_i 2^{s-i} K_{2^i}:")
    for s in [3, 4]:
        G = disjoint_cliques_graph(s)
        n = G.shape[0]
        # F = 2^s (cualquier nivel) o más si juntamos independent set entre cliques
        max_clique_size = 2**s
        # Independent set: tomar 1 vértice de cada clique grande
        # Total cliques disjoint: sum 2^{s-i} = 2^{s+1} - 1
        n_total_cliques = 2 ** (s+1) - 1
        print(f"  s={s}: n={n}, esperado F≈ max(2^s, # cliques) = max({max_clique_size}, {n_total_cliques})")
    
    # 2. Bollobás-AKS extremal
    print("\nBollobás-AKS G_n con P_{ij} = (1/4+i/(2n))(1/4+j/(2n)):")
    for n in [50, 100, 200]:
        G = bollobas_aks_graph(n, seed=42)
        m = int(G.sum() / 2)
        d_avg = 2*m/n
        print(f"  n={n}: |E|={m}, ⟨d⟩={d_avg:.1f}")
    
    # 3. Probar SA en uno chico para validar
    print("\nValidación SA en G(15, 0.5):")
    from erdos82_core import random_graph, f_exact_smart
    for seed in [1, 2, 3]:
        G = random_graph(15, 0.5, seed=seed)
        f_ex = f_exact_smart(G)
        t0 = time.time()
        f_sa = f_simulated_annealing(G, n_restarts=3, max_iter=2000)
        t = time.time() - t0
        ok = "✓" if f_sa == f_ex else f"gap={f_ex-f_sa}"
        print(f"  seed={seed}: exacto={f_ex}, SA={f_sa} ({ok}, t={t:.1f}s)")
