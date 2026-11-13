# Frente GA (ola 5): PRUEBA re-ejecutable en LOCAL (< 60 s, no escribe archivos).
# Recertifica, con un predicado PROPIO (CP-SAT, formulacion big-M lineal con el grado base c como
# VARIABLE entera, un solo modelo por pregunta; distinta de la del autor, que fija c y usa
# OnlyEnforceIf), el testigo de S a n = 24 (codigo/factory_2026-11-13/S/datos/inst_h1s2_24.txt):
#   h1 = 15  : SAT en 15 (testigo reverificado a mano) y UNSAT en >= 16
#   F  = 12  : SAT en 12 y UNSAT en >= 13
# y el spread del host (= 2). No importa codigo de G/S.
import os, sys
from ortools.sat.python import cp_model

AQUI = os.path.dirname(os.path.abspath(__file__))
DATO = os.path.join(AQUI, '..', 'S', 'datos', 'inst_h1s2_24.txt')

def leer(hx):
    rows = hx.strip().split('.')
    n = len(rows)
    adj = [int(r, 16) for r in rows]
    for u in range(n):
        assert not (adj[u] >> u) & 1
        for v in range(n):
            assert ((adj[u] >> v) & 1) == ((adj[v] >> u) & 1)
    return adj, n

def spread(adj, S):
    m = 0
    for v in S:
        m |= 1 << v
    g = [bin(adj[v] & m).count('1') for v in S]
    return max(g) - min(g)

def existe(adj, n, D, k):
    """¿Existe S con |S| >= k y spr(H[S]) <= D?  Devuelve (estado, S)."""
    md = cp_model.CpModel()
    x = [md.NewBoolVar('x%d' % v) for v in range(n)]
    c = md.NewIntVar(0, n, 'c')
    M = n + 1
    for v in range(n):
        dv = sum(x[u] for u in range(n) if (adj[v] >> u) & 1)
        md.Add(dv - c - M * x[v] >= -M)           # x_v = 1  =>  d_S(v) >= c
        md.Add(dv - c + M * x[v] <= D + M)        # x_v = 1  =>  d_S(v) <= c + D
    md.Add(sum(x) >= k)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = 25.0
    s.parameters.num_workers = 4
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return 'SAT', [v for v in range(n) if s.Value(x[v])]
    if st == cp_model.INFEASIBLE:
        return 'UNSAT', None
    return 'UNKNOWN', None

def main():
    ln = open(DATO).read().split()
    idg, hx = ln[0], ln[-1]
    adj, n = leer(hx)
    deg = [bin(a).count('1') for a in adj]
    print('instancia', idg, 'n =', n, 'spread host =', max(deg) - min(deg))
    ok = True
    for nombre, D, k in (('h1', 1, 15), ('F', 0, 12)):
        e1, S = existe(adj, n, D, k)
        e2, _ = existe(adj, n, D, k + 1)
        sp = spread(adj, S) if S else None
        bien = e1 == 'SAT' and len(S) >= k and sp <= D and e2 == 'UNSAT'
        ok &= bien
        print('%s: >= %d %s (|S| = %s, spread(H[S]) = %s) ; >= %d %s  ->  %s = %d %s' % (
            nombre, k, e1, len(S) if S else '-', sp, k + 1, e2, nombre, k, 'CERTIFICADO' if bien else 'NO CERTIFICADO'))
    print('RESULTADO:', 'OK' if ok else 'FALLA')

main()
