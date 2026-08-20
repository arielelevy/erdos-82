"""LA PRIMITIVA DEL ENSAMBLE POR BLOQUES (grieta P-R): bloques con perfil interno PRESCRITO.

EL ESQUEMA (nota R1_PR_bloques_2026-08-19). Para esquivar el pinch del ultimo vertice
(patron prescrito en BITS, 2^{-y}), el ensamble arma S como union de L = y/b bloques de
tamano b = c log n. La prescripcion por vertice es UNA SUMA (su grado interno al bloque,
t(u) = r - c(u) con c(u) el cross-degree acumulado), nunca un patron de bits. El costo de
informacion por bloque es (b/2)log b contra un presupuesto b log(n/b): affordable en la
escala de P-R.

LA PRIMITIVA A TESTEAR: dado un "pasado" P (los bloques ya colocados) y sus cross-degrees
c(u) = |N(u) cap P|, existe un b-set B (disjunto de P) con deg_B(u) = r - c(u) para todo
u en B?  Es el problema del bloque. El pinch enterrado NO aplica: ningun vertice tiene su
patron prescrito.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (W-1) PODER/control gnp: feasibility >= 70 % a b = 10 y b = 12 (el primer momento da
       abundancia: C(m,b)·b^{-b/2} >> 1 con margen enorme).
 (W-2) hosts adversariales EN CLASE (j3_m256_d11, advb_p5000, B_adv_m256): feasibility
       >= 50 % — el esquema no se hunde dentro de la clase. Si un host lo hunde a < 20 %,
       la primitiva tiene un adversario y hay que decirlo.
 (W-3) CONTROL NEGATIVO (el mecanismo enterrado, para contraste): pedir un vertice w con
       PATRON prescrito en bits sobre P (|P| = 28): feasibility ~ m·2^{-28} ~ 0 SIEMPRE.
       Muestra que el pinch esta exactamente donde el certificado de entierro lo pone, y
       que el bloque lo esquiva.
─────────────────────────────────────────────────────────────────────────────────
⚠ Escala: m = 256 esta muy abajo de la banda asintotica; esto testea la PRIMITIVA
(sumas vs bits), no la arquitectura entera.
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


def aks(m, seed):
    r = np.random.default_rng(seed)
    p = 0.25 + np.arange(m) / (2.0 * m)
    A = np.triu(r.random((m, m)) < (p[:, None] + p[None, :]) / 2.0, 1)
    return (A | A.T).astype(np.int8)


def bloque_feasible(A, P, b, seg=30.0):
    """Existe B disjunto de P, |B| = b, con deg_B(u) = r - c(u) para todo u en B?
    r se fija para centrar los targets en (b-1)/2."""
    m = len(A)
    c = A[:, P].sum(1)
    pool = [v for v in range(m) if v not in set(P)]
    r_obj = int(round(np.median(c[pool]) + (b - 1) / 2.0))
    cand = [v for v in pool if 0 <= r_obj - c[v] <= b - 1]
    if len(cand) < b:
        return False, 0.0
    mod = cp_model.CpModel()
    x = {v: mod.NewBoolVar(f"x{v}") for v in cand}
    mod.Add(sum(x.values()) == b)
    for u in cand:
        t = int(r_obj - c[u])
        mod.Add(sum(x[v] for v in cand if v != u and A[u, v]) == t).OnlyEnforceIf(x[u])
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = seg
    sol.parameters.num_search_workers = 8
    t0 = time.time()
    st = sol.Solve(mod)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        B = [v for v in cand if sol.Value(x[v])]
        # verificacion A MANO (regla del repo)
        for u in B:
            assert sum(int(A[u, v]) for v in B if v != u) == r_obj - c[u]
        return True, time.time() - t0
    return False, time.time() - t0


def patron_prescrito(A, P, rng):
    """CONTROL NEGATIVO: existe w fuera de P con A[u,w] = bit prescrito para todo u en P?"""
    m = len(A)
    patron = rng.integers(0, 2, len(P))
    for w in range(m):
        if w in set(P):
            continue
        if all(A[u, w] == patron[i] for i, u in enumerate(P)):
            return True
    return False


def main():
    m = 256
    hosts = [("gnp", gnp(m, 82)), ("aks", aks(m, 82)),
             ("j3_m256_d11", leer("j3_m256_d11.txt")),
             ("advb_p5000", leer("advb_j3_m256_piso5000.txt")),
             ("B_adv_m256", leer("B_adv_m256_clase.txt"))]
    rng = np.random.default_rng(7)
    ndraws = 10
    print(f"{'host':>13} {'b':>3} {'feas':>6} {'t_med(s)':>9}    {'patron_prescrito (W-3)':>22}")
    for nb, A in hosts:
        neg = 0
        for b in (10, 12):
            ok, ts = 0, []
            for d in range(ndraws):
                P = list(rng.choice(m, 28, replace=False))
                f, t = bloque_feasible(A, P, b)
                ok += f
                ts.append(t)
                if b == 10:
                    neg += patron_prescrito(A, P, rng)
            print(f"{nb:>13} {b:>3} {ok}/{ndraws:>3} {np.median(ts):>9.1f}"
                  + (f"    {neg}/{ndraws} (tiene que ser ~0)" if b == 12 else ""))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
