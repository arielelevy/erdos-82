"""EL ENSAMBLE POR BLOQUES, DE PUNTA A PUNTA: la nube, el steering y el endgame.

Dos experimentos sobre la arquitectura de R1_PR_bloques_2026-08-19.md:

  I.  LA NUBE (el insumo de N2): para un pasado P fijo, cuantos bloques validos DISTINTOS
      hay, y si sus vectores de cross-contribucion a P alcanzan para dirigir (steering):
      por coordenada u en P, la contribucion |N(u) cap B| tiene que poder empujarse para
      los DOS lados de su mediana.

  II. EL PIPELINE (probarlo entero, escala chica): armar S de y = 36 con L = 3 bloques de
      b = 12 en m = 256. En cada bloque j: prescripcion interna t(v) = r - c_past(v) -
      round(p_v * n_futuro) (SUMAS, no bits), enumerar candidatos, elegir el que minimiza
      el potencial de error de los ya colocados (steering), y comparar contra elegir al
      azar (control sin steering). Endgame: swaps <= 6 vertices via CP-SAT para aterrizar
      en un regular EXACTO, verificado a mano.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (X-1) NUBE: >= 50 bloques validos distintos por (host, P) dentro del presupuesto.
 (X-2) STEERABILIDAD: para >= 80 % de los u en P, la contribucion sobre la nube toma >= 3
       valores y cruza su mediana (empujable para los dos lados).
 (X-3) adversarial en clase dentro de 2x de gnp en (X-1) y (X-2).
 (Y-1) PIPELINE: spread final de S (max deg_S - min deg_S) <= 5 con steering, y MENOR que
       el control sin steering (mediana de 3 corridas).
 (Y-2) ENDGAME: con |S' \ S| <= 6, CP-SAT encuentra S' regular inducido de tamano y;
       testigo verificado a mano. Si pasa en gnp Y en el adversarial: la arquitectura
       queda demostrada de punta a punta a esta escala (Medido, no Probado).
─────────────────────────────────────────────────────────────────────────────────
⚠ m = 256 esta bajo la banda asintotica; esto valida el MECANISMO, no los exponentes.
"""
import sys
import time

import numpy as np
from ortools.sat.python import cp_model


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.zeros((m, m), dtype=np.int8)
    for i in range(m):
        A[i] = np.frombuffer(ls[1 + i].encode(), dtype=np.uint8) == ord("1")
    return A


def gnp(m, seed):
    r = np.random.default_rng(seed)
    A = np.triu(r.random((m, m)) < 0.5, 1)
    return (A | A.T).astype(np.int8)


def enumerar_bloques(A, S_past, targets, b, max_sol=60, seg=90.0):
    """Enumera hasta max_sol bloques B (disjuntos de S_past) con deg_B(v) = targets[v]
    para todo v en B. targets: dict v -> t (solo candidatos admisibles)."""
    cand = sorted(targets)
    mod = cp_model.CpModel()
    x = {v: mod.NewBoolVar(f"x{v}") for v in cand}
    mod.Add(sum(x.values()) == b)
    for u in cand:
        mod.Add(sum(x[v] for v in cand if v != u and A[u, v]) == targets[u]).OnlyEnforceIf(x[u])
    sols = []
    sol = cp_model.CpSolver()
    sol.parameters.num_search_workers = 8
    t0 = time.time()
    while len(sols) < max_sol and time.time() - t0 < seg:
        sol.parameters.max_time_in_seconds = max(2.0, seg - (time.time() - t0))
        st = sol.Solve(mod)
        if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            break
        B = [v for v in cand if sol.Value(x[v])]
        for u in B:  # verificacion a mano
            assert sum(int(A[u, v]) for v in B if v != u) == targets[u]
        sols.append(B)
        mod.Add(sum(x[v] for v in B) <= b - 1)   # prohibir esta solucion
    return sols


def experimento_nube(A, m, rng, b=10):
    P = list(rng.choice(m, 28, replace=False))
    c = A[:, P].sum(1)
    pool = [v for v in range(m) if v not in set(P)]
    r_obj = int(round(np.median(c[pool]) + (b - 1) / 2.0))
    targets = {v: int(r_obj - c[v]) for v in pool if 0 <= r_obj - c[v] <= b - 1}
    sols = enumerar_bloques(A, P, targets, b)
    if len(sols) < 2:
        return len(sols), 0.0
    contrib = np.array([[sum(int(A[u, v]) for v in B) for u in P] for B in sols])
    steer = 0
    for i in range(len(P)):
        col = contrib[:, i]
        med = np.median(col)
        if len(set(col.tolist())) >= 3 and col.min() < med < col.max():
            steer += 1
    return len(sols), steer / len(P)


def pipeline(A, m, rng, y=36, b=12, con_steering=True):
    L = y // b
    p_v = A.sum(1) / m                       # densidad por vertice
    r = int(round(np.median(p_v) * (y - 1)))
    S = []
    for j in range(L):
        nfut = y - (j + 1) * b
        usados = set(S)
        c_past = A[:, S].sum(1) if S else np.zeros(m, dtype=int)
        targets = {}
        for v in range(m):
            if v in usados:
                continue
            t = int(round(r - c_past[v] - p_v[v] * nfut))
            if 0 <= t <= b - 1:
                targets[v] = t
        sols = enumerar_bloques(A, S, targets, b, max_sol=40, seg=60.0)
        if not sols:
            return None, None
        if con_steering and S:
            # potencial: error proyectado de los YA colocados
            best, bpot = None, None
            d_S = A[np.ix_(S, S)].sum(1)
            for B in sols:
                contrib = A[np.ix_(S, B)].sum(1)
                proy = d_S + contrib + p_v[S] * (y - len(S) - b) - r
                pot = float((proy ** 2).sum())
                if bpot is None or pot < bpot:
                    best, bpot = B, pot
            S = S + best
        else:
            S = S + sols[rng.integers(len(sols))]
    degs = A[np.ix_(S, S)].sum(1)
    return S, int(degs.max() - degs.min())


def endgame(A, m, S, y, swap=6, seg=180.0):
    """S' regular inducido, |S'| = y, cambiando a lo sumo `swap` vertices de S."""
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(m)]
    mod.Add(sum(x) == y)
    mod.Add(sum(x[v] for v in S) >= y - swap)
    r = mod.NewIntVar(0, y - 1, "r")
    for u in range(m):
        mod.Add(sum(x[v] for v in range(m) if v != u and A[u, v]) == r).OnlyEnforceIf(x[u])
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = seg
    sol.parameters.num_search_workers = 8
    st = sol.Solve(mod)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        Sp = [v for v in range(m) if sol.Value(x[v])]
        degs = [sum(int(A[u, v]) for v in Sp if v != u) for u in Sp]
        assert len(set(degs)) == 1     # verificacion a mano
        return Sp, degs[0], len(set(Sp) - set(S))
    return None, None, None


def main():
    m = 256
    hosts = [("gnp", gnp(m, 82)), ("j3_m256_d11", leer("j3_m256_d11.txt"))]
    rng = np.random.default_rng(7)

    print("── I. LA NUBE (X-1, X-2, X-3) ──")
    for nb, A in hosts:
        for rep in range(2):
            n, st = experimento_nube(A, m, rng)
            print(f"{nb:>13} P#{rep}: bloques distintos = {n}  steerabilidad = {st:.2f}")
            sys.stdout.flush()

    print("\n── II. EL PIPELINE (Y-1, Y-2) ──")
    for nb, A in hosts:
        for rep in range(3):
            t0 = time.time()
            S, sp = pipeline(A, m, rng, con_steering=True)
            S0, sp0 = pipeline(A, m, rng, con_steering=False)
            lin = (f"{nb:>13} run{rep}: spread steering = {sp}  sin = {sp0}"
                   f"  ({time.time()-t0:.0f}s)")
            if S is not None and sp is not None and sp <= 8:
                Sp, rr, nsw = endgame(A, m, S, len(S))
                if Sp is not None:
                    lin += f"  ⟹ ENDGAME OK: |S'|={len(Sp)} {rr}-regular, swaps={nsw} ✓"
                else:
                    lin += "  ⟹ endgame: no encontrado en presupuesto"
            print(lin)
            sys.stdout.flush()


if __name__ == "__main__":
    main()
