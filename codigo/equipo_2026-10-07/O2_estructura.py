# O2_estructura.py — estructura de los minimizadores certificados (independiente de los .jl). O2, sin gate.
# Por grafo: densidad, grados (min, max, spread), alpha y omega EXACTOS (CP-SAT, maximizar con cota probada),
# espectro (lambda1, lambda2, lambda_min), B_G(s) = max |U| con spread(G[U]) <= s EXACTO (CP-SAT, s = 0, 1,
# floor(spr/2)) — pedido de C3 —, y el estadistico anclado S = sum_u (d_u - dbar)(M_u - Mbar),
# M_u = sum_v |r_u xor r_v| (COORD 21:30). Estado OPTIMAL o se reporta como cota ("lo>=").
# uso: python O2_estructura.py [--tiempo S] archivos...
import sys, json, re
import numpy as np
from ortools.sat.python import cp_model


def leer(path):
    n = None; ed = []
    for l in open(path, encoding="utf-8"):
        if l.startswith("# n="): n = int(l.split("=")[1].split()[0])
        elif not l.startswith("#") and l.strip():
            a, b = map(int, l.split()); ed.append((a, b))
    A = np.zeros((n, n), dtype=np.int64)
    for a, b in ed: A[a, b] = A[b, a] = 1
    return A


def resolver(md, x, tiempo):
    md.Maximize(sum(x)); s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tiempo; s.parameters.num_search_workers = 3
    st = s.Solve(md)
    val = int(round(s.ObjectiveValue())) if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return val, ("OPT" if st == cp_model.OPTIMAL else "lo>=")


def alpha(A, tiempo):
    n = len(A); md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if A[i, j]: md.AddBoolOr([x[i].Not(), x[j].Not()])
    return resolver(md, x, tiempo)


def B(A, s, tiempo):
    """max |U| con max-min de grados internos <= s (|U| >= 1)."""
    n = len(A); md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in range(n)]
    D = md.NewIntVar(0, n, "D")
    for v in range(n):
        dv = sum(x[u] for u in range(n) if A[v, u])
        md.Add(dv >= D).OnlyEnforceIf(x[v]); md.Add(dv <= D + s).OnlyEnforceIf(x[v])
    return resolver(md, x, tiempo)


def anclado(A):
    d = A.sum(1); n = len(A)
    M = np.array([sum(int((A[u] ^ A[v]).sum()) for v in range(n)) for u in range(n)])
    return float(((d - d.mean()) * (M - M.mean())).sum())


def analizar(path, tiempo):
    A = leer(path); n = len(A); d = A.sum(1)
    ev = np.sort(np.linalg.eigvalsh(A.astype(float)))[::-1]
    a = alpha(A, tiempo); w = alpha(1 - A - np.eye(n, dtype=np.int64), tiempo)
    spr = int(d.max() - d.min())
    r = {"archivo": path.replace("\\", "/").split("/")[-1], "n": n,
         "densidad": round(A.sum() / (n * (n - 1)), 4), "dmin": int(d.min()), "dmax": int(d.max()), "spr": spr,
         "alpha": a, "omega": w, "lam1": round(ev[0], 3), "lam2": round(ev[1], 3), "lamn": round(ev[-1], 3),
         "B0": B(A, 0, tiempo), "B1": B(A, 1, tiempo), "Bhalf": [spr // 2, B(A, spr // 2, tiempo)],
         "S_anclado": anclado(A)}
    m = re.search(r"_F(\d+)", r["archivo"]); r["F"] = int(m.group(1)) if m else None
    return r


if __name__ == "__main__":
    args = sys.argv[1:]; tiempo = 60.0
    if args and args[0] == "--tiempo": tiempo = float(args[1]); args = args[2:]
    for p in args: print(json.dumps(analizar(p, tiempo)), flush=True)
