"""F5_BG.py — B_G(s) = max |U| con spread(G[U]) <= s, EXACTO por CP-SAT en modo DECISIÓN (pedido COORD 22:57):
«¿existe U con |U| >= k y max_U deg - min_U deg <= s?», subiendo k desde una cota inferior (greedy) hasta el
primer UNSAT; un timeout se declara SIN DECIDIR (no se lee como UNSAT). Instrumento propio (no importa
O2_estructura.py). F5 (Claude Fable 5.1), sin gate.
uso: python F5_BG.py [--tiempo S] [--s 1,2,log,half] archivo.edgelist  (half = floor(spread/2), pedido F4) ...   (salida JSON por grafo, flush)"""
import sys, re, json, math
import numpy as np
from ortools.sat.python import cp_model


def leer(path):
    n = None; ed = []
    for l in open(path, encoding="utf-8"):
        if l.startswith("# n="): n = int(l.split("=")[1].split()[0])
        elif l.startswith("#"): continue
        elif l.strip(): a, b = map(int, l.split()); ed.append((a, b))
    A = np.zeros((n, n), dtype=np.int8)
    for a, b in ed: A[a, b] = A[b, a] = 1
    return A


def existe(A, s, k, tiempo):
    n = len(A); md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{v}") for v in range(n)]
    lo = md.NewIntVar(0, n, "lo"); hi = md.NewIntVar(0, n, "hi")
    md.Add(sum(x) >= k)
    for v in range(n):
        dv = sum(x[u] for u in range(n) if A[v, u])
        md.Add(dv >= lo).OnlyEnforceIf(x[v])
        md.Add(dv <= hi).OnlyEnforceIf(x[v])
    md.Add(hi - lo <= s)
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = tiempo; sol.parameters.num_search_workers = 3
    st = sol.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [v for v in range(n) if sol.Value(x[v])]
        d = A[np.ix_(U, U)].sum(1)
        assert len(U) >= k and d.max() - d.min() <= s, "testigo invalido"
        return "SAT", len(U)
    return ("UNSAT", None) if st == cp_model.INFEASIBLE else ("SIN DECIDIR", None)


def greedy(A, s):
    """cota inferior barata: quitar el vértice de grado extremo hasta que el spread sea <= s."""
    U = list(range(len(A)))
    while True:
        d = A[np.ix_(U, U)].sum(1)
        if d.max() - d.min() <= s: return len(U)
        med = np.median(d); i = int(np.argmax(np.abs(d - med))); U.pop(i)


def BG(A, s, tiempo):
    k = max(greedy(A, s), 1); estado = "exacto"
    while True:
        st, tam = existe(A, s, k + 1, tiempo)
        if st == "SAT": k = max(k + 1, tam)
        elif st == "UNSAT": break
        else: estado = "SIN DECIDIR"; break
    return k, estado


if __name__ == "__main__":
    args = sys.argv[1:]; tiempo = 60.0; esp = "1,2,log"
    while args and args[0].startswith("--"):
        if args[0] == "--tiempo": tiempo = float(args[1])
        elif args[0] == "--s": esp = args[1]
        args = args[2:]
    for p in args:
        A = leer(p); n = len(A)
        deg = A.sum(1); spread = int(deg.max() - deg.min())
        ss = [int(math.ceil(math.log2(n))) if t == "log" else (spread // 2 if t == "half" else int(t)) for t in esp.split(",")]
        res = {"archivo": p.replace("\\", "/").split("/")[-1], "n": n, "log2n_ceil": int(math.ceil(math.log2(n))), "spread": spread}
        for s in ss:
            k, est = BG(A, s, tiempo)
            res[f"B_{s}"] = k
            if est != "exacto": res[f"B_{s}_estado"] = est
        print(json.dumps(res), flush=True)
