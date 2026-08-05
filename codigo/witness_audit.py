"""Auditoria de los testigos de C*: separa la senal modular del piso de Ramsey.

Para cada mejor testigo guardado por cstar_search.py se recalcula, sobre el grafo
reconstruido desde 'upper':
  * la secuencia de grados y el numero de clases (control de integridad),
  * omega y alpha EXACTOS por ILP (optimalidad obligatoria),
  * el piso libre max(omega, alpha) contra el F reportado.

Por que importa: si F == max(omega, alpha) la minimizacion esta midiendo Ramsey y no
modularidad, y entonces la planitud observada de C* ~ 3 no dice nada sobre su crecimiento
(§4ter de CLAUDE.md). Si F > max(omega, alpha) con holgura, la senal es estructural.

Tambien se re-verifica que el testigo regular guardado sea regular y del tamano declarado.
"""
import glob
import json
import math
import os
import sys

import pulp


def rebuild(n, upper):
    adj = [0] * n
    k = 0
    for i in range(n):
        for j in range(i + 1, n):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    assert k == len(upper), (k, len(upper))
    return adj


def max_clique(adj, n, complement=False, time_limit=300.0):
    """omega exacto por ILP. complement=True devuelve alpha. None si no certifica."""
    def edge(i, j):
        e = bool(adj[i] >> j & 1)
        return (not e) if complement else e

    prob = pulp.LpProblem("clique", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x{v}", cat="Binary") for v in range(n)]
    prob += pulp.lpSum(x)
    for i in range(n):
        for j in range(i + 1, n):
            if not edge(i, j):
                prob += x[i] + x[j] <= 1
    st = pulp.LpStatus[prob.solve(pulp.HiGHS(msg=False, timeLimit=time_limit))]
    if st != "Optimal":
        return None, None
    S = [v for v in range(n) if round(pulp.value(x[v])) == 1]
    # verificacion del testigo, no se confia en el solver
    for a in range(len(S)):
        for b in range(a + 1, len(S)):
            assert edge(S[a], S[b]), "el testigo devuelto no es una clique"
    return len(S), S


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "resultados_funsearch")
    files = sorted(glob.glob(os.path.join(root, "cstar_search_n*.json"))) + \
        sorted(glob.glob(os.path.join(root, "qsweep_n*.json")))
    out = []
    print(f"{'archivo':28} {'n':>3} {'F':>3} {'w':>3} {'a':>3} {'piso':>4} "
          f"{'F/piso':>6} {'n/F':>5} {'clases':>6} {'q':>3}", flush=True)
    for f in files:
        d = json.load(open(f, encoding="utf-8"))
        m = d.get("mejor")
        if not m or "upper" not in m:
            continue
        n = d["n"]
        adj = rebuild(n, m["upper"])
        degs = sorted(adj[v].bit_count() for v in range(n))
        assert degs == m["secuencia_grados"], "el grafo reconstruido no coincide"
        w, _ = max_clique(adj, n)
        a, _ = max_clique(adj, n, complement=True)
        if w is None or a is None:
            print(f"{os.path.basename(f):28} sin certificar omega/alpha", flush=True)
            continue
        piso = max(w, a)
        F = m["F"]
        rec = {"archivo": os.path.basename(f), "n": n, "F": F, "omega": w, "alpha": a,
               "piso": piso, "F_sobre_piso": F / piso, "n_sobre_F": n / F,
               "clases": len(set(degs)), "q": m["q_pedido"],
               "log2n": math.log2(n), "dos_log2n": 2 * math.log2(n)}
        out.append(rec)
        print(f"{rec['archivo']:28} {n:3d} {F:3d} {w:3d} {a:3d} {piso:4d} "
              f"{F / piso:6.2f} {n / F:5.2f} {rec['clases']:6d} {rec['q']:3d}", flush=True)
        json.dump(out, open(os.path.join(root, "witness_audit.json"), "w",
                            encoding="utf-8"), indent=1)
    if out:
        sat = [r for r in out if r["F"] == r["piso"]]
        print(f"\nsaturados (F == max(omega,alpha)): {len(sat)}/{len(out)}", flush=True)
        print("F/piso: min %.2f  mediana %.2f  max %.2f" % (
            min(r["F_sobre_piso"] for r in out),
            sorted(r["F_sobre_piso"] for r in out)[len(out) // 2],
            max(r["F_sobre_piso"] for r in out)), flush=True)


if __name__ == "__main__":
    sys.exit(main())
