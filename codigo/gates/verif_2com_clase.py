"""VERIFICACION ESCEPTICA: esta 2com dentro de la clase C-Ramsey C=2.5?

2com, tal como lo construye audit_ksss101_vs_bspec.py (el script del contraejemplo de
R1_bspec_falsa_en_clase): mitad de los vertices con densidad interna 3/4, resto 1/2, cruce 1/2.

Testigo de clique = COTA INFERIOR de hom. Se verifica a mano (todos los pares).
"""
import math
import sys
import numpy as np


def communities(m, dens, seed=2):
    r = np.random.default_rng(seed)
    L = len(dens)
    b = m // L
    lab = np.repeat(np.arange(L), b)
    P = np.full((m, m), 0.5)
    for i in range(L):
        P[np.ix_(lab == i, lab == i)] = dens[i]
    U = (r.random((m, m)) < P).astype(np.int8)
    A = np.triu(U, 1)
    A = A + A.T
    return A


def hom_greedy_repo(A, reps=40, seed=0):
    """El greedy TAL CUAL lo usa el repo (orden aleatorio, sin grados)."""
    rng = np.random.default_rng(seed)
    m = A.shape[0]
    best = 0
    for _ in range(reps):
        for target in (1, 0):
            order = rng.permutation(m)
            S = []
            for v in order:
                if all(A[v, u] == target for u in S):
                    S.append(v)
            best = max(best, len(S))
    return best


def clique_greedy_grado(A, reps=25, seed=0):
    """Greedy por grado dentro del subgrafo candidato + reinicios aleatorios.
    Devuelve el mejor conjunto hallado (lista de vertices)."""
    rng = np.random.default_rng(seed)
    m = A.shape[0]
    Ab = A.astype(bool)
    mejor = []
    for it in range(reps):
        # semilla: vertice al azar (it=0: el de grado maximo)
        if it == 0:
            v0 = int(Ab.sum(1).argmax())
        else:
            v0 = int(rng.integers(m))
        S = [v0]
        cand = Ab[v0].copy()
        cand[v0] = False
        while cand.any():
            idx = np.flatnonzero(cand)
            # grado dentro del subgrafo de candidatos
            sub = Ab[np.ix_(idx, idx)]
            gr = sub.sum(1)
            # desempate al azar entre los de grado maximo
            mx = gr.max()
            elegibles = idx[gr == mx]
            v = int(elegibles[rng.integers(len(elegibles))])
            S.append(v)
            cand &= Ab[v]
            cand[v] = False
        if len(S) > len(mejor):
            mejor = S
    return mejor


def plateau_search(A, S, iters=4000, seed=0):
    """Busqueda local (1,2)-swap tipo dynamic local search para agrandar la clique."""
    rng = np.random.default_rng(seed)
    Ab = A.astype(bool)
    m = A.shape[0]
    S = set(S)
    mejor = set(S)
    for _ in range(iters):
        Sl = np.fromiter(S, dtype=int, count=len(S))
        # conteo de adyacencias a S para cada vertice
        cnt = Ab[:, Sl].sum(1)
        cnt_ext = cnt.copy()
        cnt_ext[Sl] = -1
        add = np.flatnonzero(cnt_ext == len(S))
        if len(add) > 0:
            v = int(add[rng.integers(len(add))])
            S.add(v)
            if len(S) > len(mejor):
                mejor = set(S)
            continue
        # movimiento de plateau: swap 1-1 (v con |N(v) cap S| = |S|-1)
        sw = np.flatnonzero(cnt_ext == len(S) - 1)
        if len(sw) == 0:
            # perturbar
            Sl2 = list(S)
            for _ in range(min(2, len(Sl2))):
                S.discard(Sl2[rng.integers(len(Sl2))])
            continue
        v = int(sw[rng.integers(len(sw))])
        # el unico no vecino en S
        nov = [u for u in S if not Ab[v, u]]
        if not nov:
            continue
        S.discard(nov[0])
        S.add(v)
    return sorted(mejor)


def verificar_clique(A, S):
    S = list(S)
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            if A[S[i], S[j]] != 1:
                return False
    return True


def main():
    print("host 2com = communities(m, [0.75, 0.5], seed=2)  (el del contraejemplo)")
    print()
    for m in (512, 1024, 2048, 4096):
        A = communities(m, [0.75, 0.5])
        h = m // 2
        Ad = A[:h, :h]          # bloque denso G(m/2, 3/4)
        dens_in = Ad.sum() / (h * (h - 1))
        # testigos
        S1 = clique_greedy_grado(Ad, reps=25, seed=1)
        S2 = plateau_search(Ad, S1, iters=3000, seed=3)
        S = S1 if len(S1) >= len(S2) else S2
        ok = verificar_clique(Ad, S)
        # el greedy del repo, sobre TODO el grafo
        hg = hom_greedy_repo(A, reps=40, seed=0)
        omega_teo = 2.0 * math.log(h) / math.log(4.0 / 3.0)
        l2 = math.log2(m)
        print(f"m = {m:5d}   dens bloque = {dens_in:.4f}")
        print(f"   2 log2 m = {2*l2:5.1f}   2,5 log2 m = {2.5*l2:5.1f}   "
              f"omega teorico G(m/2,3/4) = {omega_teo:5.1f}  = {omega_teo/l2:.2f} log2 m")
        print(f"   hom_greedy (repo, aleatorio, 40 reps) = {hg}")
        print(f"   CLIQUE hallada (grado+plateau) = {len(S)}  verificada = {ok}"
              f"   ==> C_min >= {len(S)/l2:.2f}")
        veredicto = "FUERA de clase C=2.5" if len(S) > 2.5 * l2 else "no excede 2,5 log2 m con este testigo"
        print(f"   veredicto: hom >= {len(S)}  ->  {veredicto}")
        print()
        sys.stdout.flush()


if __name__ == "__main__":
    main()
