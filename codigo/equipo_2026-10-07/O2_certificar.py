# O2_certificar.py — certificador INDEPENDIENTE (CP-SAT, no importa nada de O2_*.jl) de F(G) y de las
# ternas XOR. O2 (Claude Opus 5.5), sin gate.
# Para cada edgelist: F_decl = F declarado (cabecera "F=" o argumento). Certifica
#   (1) testigo: existe U d-regular inducido con |U| >= F_decl para algun d   (SAT)
#   (2) restriccion: para TODO d, no existe U d-regular inducido con |U| >= F_decl+1  (UNSAT, por decision)
# Un timeout NO se lee como UNSAT: se reporta "SIN DECIDIR".
# Ademas recuenta T0, T1 y el perfil C3(h) desde la matriz (fuerza bruta numpy).
# uso: python O2_certificar.py [--tiempo S] archivo1.edgelist [archivo2 ...]
import sys, re, json, itertools
import numpy as np
from ortools.sat.python import cp_model


def leer(path):
    n = None; ed = []; F = None
    for l in open(path, encoding="utf-8"):
        if l.startswith("# n="):
            n = int(l.split("=")[1].split()[0])
        elif l.startswith("#"):
            m = re.search(r"\bF=(\d+)", l)
            if m and F is None:
                F = int(m.group(1))
        elif l.strip():
            a, b = map(int, l.split()); ed.append((a, b))
    A = np.zeros((n, n), dtype=np.int8)
    for a, b in ed:
        A[a, b] = A[b, a] = 1
    return A, F


def existe_regular(A, d, k, tiempo):
    """Existe U con |U| >= k y G[U] d-regular? Devuelve (estado, U)."""
    n = len(A); md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{v}") for v in range(n)]
    md.Add(sum(x) >= max(k, d + 1))
    for v in range(n):
        md.Add(sum(x[u] for u in range(n) if A[v, u]) == d).OnlyEnforceIf(x[v])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tiempo; s.parameters.num_search_workers = 3
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [v for v in range(n) if s.Value(x[v])]
        sub = A[np.ix_(U, U)].sum(1)
        assert len(U) >= k and (sub == d).all(), "testigo invalido"
        return "SAT", U
    if st == cp_model.INFEASIBLE:
        return "UNSAT", None
    return "SIN DECIDIR", None


def ternas(A):
    n = len(A); P = np.zeros(n + 1, dtype=np.int64); T0 = T1 = 0
    for x, y, z in itertools.combinations(range(n), 3):
        w = int(((A[x] ^ A[y] ^ A[z]) & 1).sum()); P[w] += 1
        if w == 0:
            if A[x, y]: T1 += 1
            else: T0 += 1
    return T0, T1, P


def certificar(path, tiempo):
    A, F = leer(path); n = len(A)
    res = {"archivo": path.replace("\\", "/").split("/")[-1], "n": n, "F_decl": F}
    test = None
    for d in range(0, n):
        st, U = existe_regular(A, d, F, tiempo)
        if st == "SAT":
            test = (d, len(U)); break
    res["testigo"] = test
    estados = {}
    for d in range(0, n - 1):
        st, U = existe_regular(A, d, F + 1, tiempo)
        estados[d] = st
        if st == "SAT":
            res["refuta_F"] = (d, len(U)); break
    res["F_certificado"] = (test is not None and all(v == "UNSAT" for v in estados.values())
                            and len(estados) == n - 1)
    res["sin_decidir"] = [d for d, v in estados.items() if v == "SIN DECIDIR"]
    T0, T1, P = ternas(A)
    res.update(T0=T0, T1=T1, C3_0a4=[int(P[:h + 1].sum()) for h in range(5)])
    return res


if __name__ == "__main__":
    args = sys.argv[1:]; tiempo = 60.0
    if args and args[0] == "--tiempo":
        tiempo = float(args[1]); args = args[2:]
    for p in args:
        print(json.dumps(certificar(p, tiempo)), flush=True)
