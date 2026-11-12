# Frente A2. Lema de sustitucion en pares mas grandes que la fuerza bruta (|Q[G]| hasta 81),
# por DECISION con CP-SAT sobre la matriz literal de Q[G]:
#   "existe inducido regular de orden >= |Q| F(G) + 1 ?"  -> debe ser UNSAT   (cota superior)
#   testigo literal W x U de orden F(Q) F(G)                  -> debe ser regular (cota inferior)
#   "existe inducido regular de orden >= F(Q) F(G) + 1 ?"  -> informativo (la inferior no es igualdad)
# Uso: python A2_sust_cpsat.py <salida.log> [tlim]
import sys, time, random, itertools
from ortools.sat.python import cp_model

OUT = open(sys.argv[1], "a", encoding="utf-8") if len(sys.argv) > 1 else sys.stdout
TLIM = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
def P(*a):
    print(*a, file=OUT); OUT.flush()

def reg_max(n, Eset):
    best, arg = 0, None
    for mask in range(1, 1 << n):
        S = [v for v in range(n) if mask >> v & 1]
        if len(S) <= best:
            continue
        if len({sum(1 for u in S if (u, v) in Eset) for v in S}) == 1:
            best, arg = len(S), S
    return best, arg

def lexico(q, EQ, n, EG):
    adj = [set() for _ in range(q * n)]
    for x in range(q):
        for i in range(n):
            for y in range(q):
                for j in range(n):
                    if (x, i) == (y, j):
                        continue
                    e = ((i, j) in EG) if x == y else ((x, y) in EQ)
                    if e:
                        adj[x * n + i].add(y * n + j)
    return adj

def decide_regular(adj, target):
    M = len(adj)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(M)]
    d = m.NewIntVar(0, M, "d")
    for v in range(M):
        m.Add(sum(x[u] for u in adj[v]) == d).OnlyEnforceIf(x[v])
    m.Add(sum(x) >= target)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = TLIM
    s.parameters.num_search_workers = 4
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = set(v for v in range(M) if s.Value(x[v]))
        assert len(S) >= target and len({sum(1 for u in adj[v] if u in S) for v in S}) == 1
        return "SAT"
    return "UNSAT" if st == cp_model.INFEASIBLE else "SIN_DECIDIR"

def gnp(n, p, rng):
    E = set()
    for a, b in itertools.combinations(range(n), 2):
        if rng.random() < p:
            E.add((a, b)); E.add((b, a))
    return E

def main():
    rng = random.Random(82)
    P(f"# A2_sust_cpsat tlim={TLIM}s {time.strftime('%Y-%m-%d %H:%M:%S')}")
    P("q n |Q[G]| pQ pG | F(Q) F(G) | testigo_inf_ok | dec(>=|Q|F(G)+1) | dec(>=F(Q)F(G)+1) | seg")
    tot = dict(pares=0, sup_unsat=0, sup_viol=0, sup_und=0, inf_bad=0, inf_estricta=0, inf_igual=0, inf_und=0)
    for q, n in [(5, 6), (6, 5), (6, 6), (7, 6), (6, 7), (7, 7), (8, 7), (7, 8), (8, 8), (9, 8), (8, 9), (9, 9)]:
        for pQ, pG in [(0.5, 0.5), (0.3, 0.7), (0.7, 0.3), (0.5, 0.2)]:
            t0 = time.time()
            EQ = gnp(q, pQ, rng); EG = gnp(n, pG, rng)
            FQ, W = reg_max(q, EQ); FG, U = reg_max(n, EG)
            adj = lexico(q, EQ, n, EG)
            S = set(x * n + i for x in W for i in U)
            wit = (len(S) == FQ * FG and len({sum(1 for u in adj[v] if u in S) for v in S}) == 1)
            r1 = decide_regular(adj, q * FG + 1)
            r2 = decide_regular(adj, FQ * FG + 1)
            tot["pares"] += 1
            tot["sup_unsat"] += r1 == "UNSAT"; tot["sup_viol"] += r1 == "SAT"; tot["sup_und"] += r1 == "SIN_DECIDIR"
            tot["inf_bad"] += (not wit)
            tot["inf_estricta"] += r2 == "SAT"; tot["inf_igual"] += r2 == "UNSAT"; tot["inf_und"] += r2 == "SIN_DECIDIR"
            P(f"{q} {n} {q*n} {pQ} {pG} | {FQ} {FG} | {wit} | {r1} | {r2} | {time.time()-t0:.1f}")
            if r1 == "SAT" or not wit:
                P("  CONTRAEJEMPLO: EQ=", sorted(EQ), " EG=", sorted(EG))
    P("TOTAL", tot)
    P("# fin", time.strftime('%Y-%m-%d %H:%M:%S'))
main()
