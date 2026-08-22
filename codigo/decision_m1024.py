"""¿Entra en LOCAL la decision de clase a m = 1024?  Si entra, (RANK-R) se desbloquea.

CONTEXTO. El hallazgo del 22/08 --certificar pertenencia a la clase en modo DECISION en vez
de maximizar-- bajo m = 256 de cinco dias de cola de VM a 6 segundos. El item [VM-5] (el
adversario que MINIMIZA rank_F2 con hom certificado a m = 512, 1024) necesita esa
certificacion DENTRO del bucle de recocido, o sea cientos de veces. Asi que la pregunta
previa es: ¿cuanto tarda UNA decision a m = 1024?

    cap = 2,5 log2(1024) = 25   =>   la pregunta es «¿existe clique o independiente >= 26?»

CRITERIOS, PREFIJADOS
  (T-1) sobre gnp(1024, 1/2): hom ~ 2 log2 m = 20 << 26, asi que TIENE que dar UNSAT en las
        dos direcciones. Si da SAT, el modelo esta mal.
  (T-2) el TIEMPO es el resultado. Discriminante: < 60 s por direccion => el bucle de
        recocido es viable en local (cientos de llamadas = horas). 60-600 s => viable pero
        caro, hay que reducir llamadas. > 600 s => sigue siendo VM.
  (T-3) control de escalado: medir tambien m = 512 para ver la pendiente.

USO
    python decision_m1024.py
"""

import math
import time

import numpy as np

RNG = np.random.default_rng(82)


def gnp(m, p=0.5):
    U = RNG.random((m, m))
    A = (U < p).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def decidir(A, k, clique, limite_s):
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    idx = np.argwhere(np.triu(A if clique else (1 - A - np.eye(m, dtype=A.dtype)), 1) == 0)
    # prohibir pares NO validos
    B = A if clique else (1 - A - np.eye(m, dtype=A.dtype))
    for i in range(m):
        for j in range(i + 1, m):
            if not B[i, j]:
                mod.Add(x[i] + x[j] <= 1)
    mod.Add(sum(x) >= k)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite_s
    s.parameters.num_search_workers = 8
    t0 = time.time()
    est = s.Solve(mod)
    dt = time.time() - t0
    nom = {cp_model.INFEASIBLE: "UNSAT", cp_model.OPTIMAL: "SAT",
           cp_model.FEASIBLE: "SAT"}.get(est, "TIMEOUT")
    return nom, dt


print("¿Entra en LOCAL la decision de clase a m = 1024?")
print("=" * 74)
print(f"{'m':>6} {'cap':>7} {'k':>4} {'clique':>9} {'seg':>9} {'indep':>9} {'seg':>9}")
for m in (512, 1024):
    A = gnp(m)
    cap = 2.5 * math.log2(m)
    k = int(math.floor(cap)) + 1
    r1, t1 = decidir(A, k, True, 1800.0)
    print(f"{m:>6} {cap:>7.2f} {k:>4} {r1:>9} {t1:>9.1f}", end="", flush=True)
    r2, t2 = decidir(A, k, False, 1800.0)
    print(f" {r2:>9} {t2:>9.1f}", flush=True)
    peor = max(t1, t2)
    ver = ("VIABLE en local para el bucle" if peor < 60 else
           "viable pero CARO: hay que reducir llamadas" if peor < 600 else
           "sigue siendo VM")
    print(f"       => peor tiempo {peor:.1f} s  ->  {ver}")
