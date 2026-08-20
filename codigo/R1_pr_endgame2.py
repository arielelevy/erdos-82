"""El endgame SIN capeo: pipeline con steering -> S guardado -> endgame swap=12, 550 s.
Modos: A = pipeline (guarda S) | B = endgame boosted | C = control de instrumento
(existe un regular inducido de tamano y SIN restriccion de cercania?)."""
import json
import sys
import time

import numpy as np
from ortools.sat.python import cp_model

from R1_pr_pipeline import gnp, leer, pipeline


def endgame(A, m, S, y, swap, seg):
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(m)]
    mod.Add(sum(x) == y)
    if S is not None:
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
        assert len(set(degs)) == 1
        return Sp, degs[0]
    return None, cp_model.CpSolver.StatusName(sol, st)


def main():
    modo = sys.argv[1]
    host = sys.argv[2]
    m = 256
    A = gnp(m, 82) if host == "gnp" else leer("j3_m256_d11.txt")
    rng = np.random.default_rng(20)
    if modo == "A":
        t0 = time.time()
        S, sp = pipeline(A, m, rng, con_steering=True)
        print(f"{host}: pipeline S listo, spread = {sp}  ({time.time()-t0:.0f}s)")
        json.dump({"S": S, "spread": sp}, open(f"pr_S_{host}.json", "w"))
    elif modo == "B":
        d = json.load(open(f"pr_S_{host}.json"))
        S = d["S"]
        t0 = time.time()
        Sp, r = endgame(A, m, S, len(S), swap=12, seg=550.0)
        if Sp is not None:
            nsw = len(set(Sp) - set(S))
            print(f"{host}: ★ ENDGAME OK — |S'| = {len(Sp)}, {r}-regular inducido, "
                  f"swaps = {nsw}, verificado a mano  ({time.time()-t0:.0f}s)")
            json.dump({"S_final": Sp, "r": int(r), "swaps": nsw},
                      open(f"pr_final_{host}.json", "w"))
        else:
            print(f"{host}: endgame {r} en 550 s (swap=12)")
    elif modo == "C":
        t0 = time.time()
        Sp, r = endgame(A, m, None, 36, swap=0, seg=550.0)
        if Sp is not None:
            print(f"{host}: control instrumento — SI existe regular de 36 ({r}-regular) "
                  f"({time.time()-t0:.0f}s)")
        else:
            print(f"{host}: control instrumento — {r}: CP-SAT no encuentra NINGUN regular "
                  f"de 36 en 550 s ⟹ el fallo del endgame no es de la arquitectura")


if __name__ == "__main__":
    main()
