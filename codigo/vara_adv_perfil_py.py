"""(A-4) Verificacion INDEPENDIENTE de un host ganador del adversario (vara_adversario_host.jl):
  - hom por CP-SAT en modo DECISION (dos direcciones), como certificar_clase.py
  - perfil de sesgos XOR por orden j = 1..jmax recomputado con numpy (cuantil 99 y max de
    |m - 2 popcount(xor filas)| / m sobre TODOS los J), sin compartir codigo con el Julia
  - comparacion contra el baseline gnp (base_m{m}.txt) con los mismos factores
Uso: python vara_adv_perfil_py.py host.txt base_m32.txt [--cap 12] [--jmax 5]
"""
import argparse
import itertools
import math
import os
import sys
import time

import numpy as np


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.zeros((m, m), dtype=np.int8)
    for i, ln in enumerate(ls[1:1 + m]):
        for j, ch in enumerate(ln[:m]):
            if ch == '1':
                A[i, j] = 1
    A = np.maximum(A, A.T)
    np.fill_diagonal(A, 0)
    return A


def decidir(A, k, clique, limite_s):
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if bool(A[i, j]) != clique:
                mod.Add(x[i] + x[j] <= 1)
    mod.Add(sum(x) >= k)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = limite_s
    sol.parameters.num_search_workers = 8
    t0 = time.time()
    est = sol.Solve(mod)
    if est == cp_model.INFEASIBLE:
        return "UNSAT", time.time() - t0
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return "SAT", time.time() - t0
    return "TIMEOUT", time.time() - t0


def hom_exacto(A, limite_s=120):
    """hom = max k tal que existe clique o independiente de tamano k (decision creciente)."""
    m = A.shape[0]
    k = 2
    while True:
        r1, _ = decidir(A, k + 1, True, limite_s)
        r2, _ = decidir(A, k + 1, False, limite_s)
        if r1 == "TIMEOUT" or r2 == "TIMEOUT":
            return k, "TIMEOUT"
        if r1 == "UNSAT" and r2 == "UNSAT":
            return k, "CERT"
        k += 1


def perfil(A, jmax):
    m = A.shape[0]
    rows = A.astype(np.int64)
    out = {}
    for j in range(1, jmax + 1):
        vals = []
        for J in itertools.combinations(range(m), j):
            x = np.bitwise_xor.reduce(rows[list(J)], axis=0)
            vals.append(abs(m - 2 * int(x.sum())))
        vals = np.array(vals)
        q99 = int(np.sort(vals)[min(len(vals) - 1, int(math.ceil(0.99 * len(vals))) - 1)])
        out[j] = (q99, int(vals.max()), len(vals))
    return out


def leer_base(path):
    d = {}
    for l in open(path):
        if "=" in l:
            a, b = l.split("=", 1)
            d[a.strip()] = b.strip()
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("host")
    ap.add_argument("base", nargs="?")
    ap.add_argument("--jmax", type=int, default=5)
    ap.add_argument("--fac-q99", type=float, default=1.15)
    ap.add_argument("--fac-max", type=float, default=1.25)
    a = ap.parse_args()
    A = leer(a.host)
    m = A.shape[0]
    h, est = hom_exacto(A)
    print(f"{os.path.basename(a.host)}  m={m}  hom={h} ({est}, CP-SAT decision, dos direcciones)"
          f"  cap 2,5log2m={2.5 * math.log2(m):.2f}  degs=[{A.sum(1).min()},{A.sum(1).max()}]")
    P = perfil(A, a.jmax)
    for j in range(1, a.jmax + 1):
        q99, mx, n = P[j]
        print(f"  orden {j}: q99={q99}/{m}={q99 / m:.4f}  max={mx}/{m}={mx / m:.4f}  (#J={n})")
    if a.base:
        d = leer_base(a.base)
        q99b = [float(x) for x in d["q99_med"].split(",")]
        mxb = [float(x) for x in d["max_med"].split(",")]
        homb = float(d["hom_med"])
        ok = h <= int(homb) + 1
        print(f"  restricciones vs {os.path.basename(a.base)}: hom {h} <= {int(homb) + 1}: {'OK' if ok else 'VIOLA'}")
        for j in range(1, a.jmax + 1):
            q99, mx, _ = P[j]
            o1 = q99 <= a.fac_q99 * q99b[j - 1]
            o2 = mx <= a.fac_max * mxb[j - 1]
            ok = ok and o1 and o2
            print(f"    orden {j}: q99 {q99} <= {a.fac_q99 * q99b[j - 1]:.2f} {'OK' if o1 else 'VIOLA'}"
                  f" | max {mx} <= {a.fac_max * mxb[j - 1]:.2f} {'OK' if o2 else 'VIOLA'}")
        print(f"  => {'CUMPLE todas (verificacion independiente)' if ok else 'VIOLA alguna'}")


if __name__ == "__main__":
    main()
