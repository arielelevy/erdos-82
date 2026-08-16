"""R1, paso 2: certificar hom(G) = max(omega, alpha) EXACTO en los hosts.

La hipotesis gratis de R1 es hom(G) <= C log2 n. Este script mide C de verdad, con
CP-SAT y optimalidad probada (no timeout): omega por clique maxima, alpha por clique
maxima del complemento. Un host con hom > 2.5 log2 m queda FUERA de la clase C-Ramsey
y no se lee en el criterio (P).

Entrada: resultados_funsearch/R1_hosts_hex.txt (lo escribe R1_llt.jl).
"""
import math
import sys

from ortools.sat.python import cp_model


def decodificar(hex_str, m):
    cod = int(hex_str, 16)
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def clique_maxima(adj, m, complemento=False):
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            ady = ((adj[i] >> j) & 1) == 1
            if complemento:
                ady = not ady
            if not ady:                      # no adyacentes -> no pueden estar juntos
                mod.Add(x[i] + x[j] <= 1)
    mod.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.num_search_workers = 8
    s.parameters.max_time_in_seconds = 300.0
    r = s.Solve(mod)
    if r != cp_model.OPTIMAL:
        return None, s.StatusName(r)
    sel = [v for v in range(m) if s.Value(x[v])]
    # verificacion a mano del conjunto devuelto (regla del repo)
    for i in sel:
        for j in sel:
            if i < j:
                ady = ((adj[i] >> j) & 1) == 1
                if complemento:
                    ady = not ady
                assert ady, "el conjunto devuelto NO es clique"
    return len(sel), "OPTIMAL"


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else "resultados_funsearch/R1_hosts_hex.txt"
    filas = []
    for ln in open(ruta):
        clave, hx = ln.split()
        nb, m = clave.rsplit("_", 1)
        filas.append((nb, int(m), hx))
    filas.sort(key=lambda t: (t[1], t[0]))
    print(f"{'host':10s} {'m':>3s} {'omega':>6s} {'alpha':>6s} {'hom':>4s} "
          f"{'log2m':>6s} {'C=hom/log2m':>12s}  clase")
    for nb, m, hx in filas:
        adj = decodificar(hx, m)
        w, sw = clique_maxima(adj, m, False)
        a, sa = clique_maxima(adj, m, True)
        if w is None or a is None:
            print(f"{nb:10s} {m:3d}  SIN OPTIMALIDAD ({sw}/{sa}) -> no se usa")
            continue
        hom = max(w, a)
        C = hom / math.log2(m)
        clase = "C-Ramsey" if C <= 2.5 else "FUERA"
        print(f"{nb:10s} {m:3d} {w:6d} {a:6d} {hom:4d} {math.log2(m):6.2f} "
              f"{C:12.3f}  {clase}")


if __name__ == "__main__":
    main()
