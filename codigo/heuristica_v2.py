"""
heuristica_v2.py — Heurística mejorada para F(G) en grafos medianos.

Idea: para cada grado objetivo d, busca subset regular d-regular grande.
Para cada d:
1. Empezar con vértices que tienen grado total ≥ d (candidatos)
2. Greedy: incluir vértice si tiene exactamente d vecinos en el subset actual
3. Limpieza: remover vértices cuyo grado-en-subset != d
4. Iterar hasta estabilizar
"""

import numpy as np
import random
from typing import Optional


def find_regular_d(G: np.ndarray, d: int, n_restarts: int = 20, max_iter: int = 200) -> int:
    """
    Busca el subset d-regular más grande en G usando búsqueda local.
    Devuelve tamaño máximo encontrado.
    """
    n = G.shape[0]
    best = 0
    
    # Candidatos: vértices con grado total ≥ d (necesario para tener grado d en subset)
    total_degrees = G.sum(axis=1)
    candidates_set = set(np.where(total_degrees >= d)[0])
    if len(candidates_set) <= best:
        return best
    
    for restart in range(n_restarts):
        # Empezar con un subset aleatorio chico de candidatos
        if not candidates_set:
            break
        init_size = max(d + 1, min(len(candidates_set), 5))
        S = set(random.sample(list(candidates_set), min(init_size, len(candidates_set))))
        
        for it in range(max_iter):
            S_list = sorted(S)
            if not S_list:
                break
            sub = G[np.ix_(S_list, S_list)]
            degrees = sub.sum(axis=1)
            
            # Verificar regularidad
            if np.all(degrees == d) and len(S) > best:
                best = len(S)
            
            # Detectar outliers
            outliers = [S_list[i] for i in range(len(S_list)) if degrees[i] != d]
            
            if outliers:
                # Remover el outlier más "lejano" del grado d
                deviations = [(S_list[i], abs(degrees[i] - d)) for i in range(len(S_list)) if degrees[i] != d]
                deviations.sort(key=lambda x: -x[1])
                v_remove = deviations[0][0]
                S.discard(v_remove)
            else:
                # Es regular d-regular: intentar agregar
                # Para cada candidato fuera de S, ver cuántos vecinos tiene en S
                added = False
                cands = list(candidates_set - S)
                random.shuffle(cands)
                for v in cands:
                    d_v_to_S = int(G[v][S_list].sum())
                    # Agregar v solo si:
                    # - v tiene exactamente d vecinos en S (para que v tenga grado d)
                    # - todos los vecinos de v en S tienen grado d-1 en S (suben a d con v)
                    # - todos los no-vecinos de v en S tienen grado d (mantienen)
                    if d_v_to_S == d:
                        # v se conectaría a d miembros de S
                        # Esos d miembros suben de grado d a d+1 — rompe regularidad
                        # A menos que d+1 = d, imposible
                        # SALVO que reemplacemos d por d (no funciona)
                        # Caso real: solo si los vecinos de v tienen grado d-1 (sube a d)
                        ok = True
                        for u in S_list:
                            d_u = int(G[u][S_list].sum())
                            if G[v, u]:
                                if d_u != d - 1:  # u era d-1, sube a d con v
                                    ok = False
                                    break
                            else:
                                if d_u != d:  # u era d, mantiene
                                    ok = False
                                    break
                        if ok:
                            S.add(v)
                            added = True
                            break
                
                if not added:
                    break
        
        # Chequeo final
        S_list = sorted(S)
        if S_list:
            sub = G[np.ix_(S_list, S_list)]
            degrees = sub.sum(axis=1)
            if np.all(degrees == d) and len(S) > best:
                best = len(S)
    
    return best


def f_heuristic_v2(G: np.ndarray, d_range: Optional[range] = None, n_restarts: int = 15) -> int:
    """
    Mejor heurística: prueba todos los grados posibles y reporta el mejor subset regular.
    """
    n = G.shape[0]
    if d_range is None:
        max_d = int(G.sum(axis=1).max())
        d_range = range(0, max_d + 1)
    
    best = 1
    for d in d_range:
        size = find_regular_d(G, d, n_restarts=n_restarts, max_iter=100)
        if size > best:
            best = size
    return best


if __name__ == "__main__":
    from erdos82_core import f_exact_smart, random_graph, paley_graph, turan_graph
    import time
    
    print("=== Comparación exacto vs heurística_v2 ===\n")
    
    for n in [10, 12, 14, 16, 18]:
        for seed in [1, 2, 3]:
            G = random_graph(n, 0.5, seed=seed)
            t0 = time.time()
            f_ex = f_exact_smart(G)
            t_ex = time.time() - t0
            t0 = time.time()
            f_h = f_heuristic_v2(G, n_restarts=20)
            t_h = time.time() - t0
            ok = "✓" if f_h == f_ex else f"✗ (gap={f_ex - f_h})"
            print(f"  n={n:>2}, seed={seed}: exacto={f_ex} (t={t_ex:.2f}s), heur={f_h} (t={t_h:.2f}s) {ok}")
    
    print("\n=== Heurística en grafos más grandes ===\n")
    for n in [25, 35, 50]:
        for seed in [1, 2, 3]:
            G = random_graph(n, 0.5, seed=seed)
            t0 = time.time()
            f_h = f_heuristic_v2(G, n_restarts=20)
            t_h = time.time() - t0
            print(f"  n={n:>2}, seed={seed}: heur F = {f_h} (t={t_h:.2f}s)")
