# Frente A2. Constantes nuevas del frente A para H_r(G) = P4[rG, K_r[G], K_r[G], rG]:
#   (R)  toda S con spr(H[S]) <= floor(spr(H)/2) tiene |S| <= 2N + 2n - 2   (N = r n)
#   (F)  F(H_r(G)) = 2 r F(G) para r >= 2 ;  r = 1: F <= max(2F(G), 4F(G)-2)
# Instrumento propio y DISTINTO del de A (que usa fuerza bruta por mascaras y un DP de perfiles):
# CP-SAT por DECISION sobre la matriz de adyacencia literal de H.
#   "existe S con |S| >= 2N+2n-1 y spread <= D?"            -> debe dar INFEASIBLE
#   "existe S con |S| >= 2N+2n-2 y spread <= D?"            -> FEASIBLE cuando la cota se alcanza
#   "existe inducido regular de orden >= 2rF(G)+1?"         -> debe dar INFEASIBLE (r >= 2)
# Rompe simetrias con automorfismos de H (permutar copias dentro de una parte; espejo A<->D, B<->C).
# Uso: python A2_hr_cpsat.py <salida.log> [tlim_seg]
import sys, time, random, itertools
from ortools.sat.python import cp_model

OUT = open(sys.argv[1], "a", encoding="utf-8") if len(sys.argv) > 1 else sys.stdout
TLIM = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0

def P(*a):
    print(*a, file=OUT); OUT.flush()

def build_H(n, E, r):
    """vertice = (parte 0..3, copia 0..r-1, v 0..n-1) -> indice; devuelve lista de vecinos."""
    idx = lambda part, c, v: (part * r + c) * n + v
    M = 4 * r * n
    adj = [set() for _ in range(M)]
    Eset = set(E) | set((b, a) for a, b in E)
    for p1 in range(4):
        for c1 in range(r):
            for v1 in range(n):
                a = idx(p1, c1, v1)
                for p2 in range(4):
                    for c2 in range(r):
                        for v2 in range(n):
                            b = idx(p2, c2, v2)
                            if a == b:
                                continue
                            if p1 == p2:
                                if c1 == c2:
                                    e = (v1, v2) in Eset
                                else:
                                    e = p1 in (1, 2)          # centros: join de las r copias
                            else:
                                e = abs(p1 - p2) == 1         # P4: A-B, B-C, C-D
                            if e:
                                adj[a].add(b)
    for a in range(M):
        for b in adj[a]:
            assert a in adj[b]
    return adj

def F_bruta(n, E):
    Eset = set(E) | set((b, a) for a, b in E)
    best = 1
    for mask in range(1, 1 << n):
        S = [v for v in range(n) if mask >> v & 1]
        if len(S) <= best:
            continue
        degs = {sum(1 for u in S if (u, v) in Eset) for v in S}
        if len(degs) == 1:
            best = len(S)
    return best

TWINS = []   # pares (u,v) de gemelos de G (N(u)\{v} = N(v)\{u}); la transposicion es automorfismo de H

def gemelos(n, E):
    Eset = set(E) | set((b, a) for a, b in E)
    nb = [set(u for u in range(n) if (u, v) in Eset) for v in range(n)]
    out = []
    for u in range(n):
        for v in range(u + 1, n):
            if nb[u] - {v} == nb[v] - {u}:
                out.append((u, v))
    return out

def modelo_base(adj, n, r):
    M = len(adj)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(M)]
    # gemelos dentro de cada copia: x_u >= x_v (no cambia los tamanos de traza)
    for part in range(4):
        for c in range(r):
            for (u, v) in TWINS:
                m.Add(x[(part * r + c) * n + u] >= x[(part * r + c) * n + v])
    # simetrias: copias de cada parte ordenadas por tamano de traza; espejo: |S∩A| >= |S∩D|
    tam = lambda part, c: sum(x[(part * r + c) * n + v] for v in range(n))
    for part in range(4):
        for c in range(r - 1):
            m.Add(tam(part, c) >= tam(part, c + 1))
    m.Add(sum(tam(0, c) for c in range(r)) >= sum(tam(3, c) for c in range(r)))
    return m, x

def resolver(m):
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = TLIM
    s.parameters.num_search_workers = 4
    st = s.Solve(m)
    return st, s

def decide_spread(adj, n, r, D, target):
    M = len(adj)
    m, x = modelo_base(adj, n, r)
    lo = m.NewIntVar(0, M, "lo"); hi = m.NewIntVar(0, M, "hi")
    m.Add(hi - lo <= D)
    for v in range(M):
        dv = sum(x[u] for u in adj[v])
        m.Add(dv >= lo).OnlyEnforceIf(x[v])
        m.Add(dv <= hi).OnlyEnforceIf(x[v])
    m.Add(sum(x) >= target)
    st, s = resolver(m)
    S = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [v for v in range(M) if s.Value(x[v])]
        degs = [sum(1 for u in adj[v] if u in set(S)) for v in S]
        assert len(S) >= target and max(degs) - min(degs) <= D, "testigo invalido"
    return st, S

def decide_regular(adj, n, r, target):
    M = len(adj)
    m, x = modelo_base(adj, n, r)
    d = m.NewIntVar(0, M, "d")
    for v in range(M):
        m.Add(sum(x[u] for u in adj[v]) == d).OnlyEnforceIf(x[v])
    m.Add(sum(x) >= target)
    st, s = resolver(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = set(v for v in range(M) if s.Value(x[v]))
        degs = {sum(1 for u in adj[v] if u in S) for v in S}
        assert len(S) >= target and len(degs) == 1, "testigo invalido"
    return st

NOMBRE = {cp_model.OPTIMAL: "SAT", cp_model.FEASIBLE: "SAT", cp_model.INFEASIBLE: "UNSAT",
          cp_model.UNKNOWN: "SIN_DECIDIR", cp_model.MODEL_INVALID: "MODELO_INVALIDO"}

def familia(n, rng):
    gs = []
    allp = list(itertools.combinations(range(n), 2))
    gs.append(("vacio", []))
    gs.append(("completo", allp))
    gs.append(("K_{n-1}+K_1", [(a, b) for a, b in allp if b < n - 1]))
    gs.append(("estrella", [(0, b) for b in range(1, n)]))
    gs.append(("camino", [(i, i + 1) for i in range(n - 1)]))
    gs.append(("ciclo", [(i, i + 1) for i in range(n - 1)] + [(0, n - 1)]))
    gs.append(("K_{n-2}+K_2", [(a, b) for a, b in allp if b < n - 2] + [(n - 2, n - 1)]))
    for dens in (0.3, 0.5, 0.7):
        gs.append((f"gnp{dens}", [e for e in allp if rng.random() < dens]))
    return gs

def main():
    rng = random.Random(20261111)
    P(f"# A2_hr_cpsat  tlim={TLIM}s  workers=4   {time.strftime('%Y-%m-%d %H:%M:%S')}")
    P("n r |H| G | s_G spr(H) formula_ok | D cota=2N+2n-2 | dec(>=cota+1) dec(>=cota) | F(G) dec_reg(>=2rF+1) testigo_2rF | seg")
    tot = dict(inst=0, spr_bad=0, R_unsat=0, R_sat_viol=0, R_und=0, alc=0, alc_und=0, F_unsat=0, F_viol=0, F_und=0, wit_bad=0)
    plan = ([(n, 2) for n in (5, 6, 7, 8, 9, 10, 11, 12)] + [(n, 3) for n in (5, 6, 7, 8, 9, 10)] +
            [(n, 4) for n in (5, 6, 7, 8)] + [(5, 5), (5, 6), (6, 5)] + [(n, 1) for n in (9, 10, 11)])
    global TWINS
    desde = int(sys.argv[3]) if len(sys.argv) > 3 else 0     # reanudar: saltea las primeras entradas del plan
    for ip, (n, r) in enumerate(plan):
        fam = familia(n, rng)                                 # siempre se genera: mismo flujo aleatorio
        if ip < desde:
            continue
        for nombre, E in fam:
            t0 = time.time()
            TWINS = gemelos(n, E)
            N = r * n
            adj = build_H(n, E, r)
            M = len(adj)
            degG = [sum(1 for e in E if v in e) for v in range(n)]
            sG = max(degG) - min(degG)
            degH = [len(a) for a in adj]
            sprH = max(degH) - min(degH)
            ok = (sprH == 2 * N - n + sG)
            D = sprH // 2
            cota = 2 * N + 2 * n - 2
            st1, S1 = decide_spread(adj, n, r, D, cota + 1)
            st2, S2 = decide_spread(adj, n, r, D, cota)
            FG = F_bruta(n, E)
            if r >= 2:
                tgt = 2 * r * FG + 1
            else:
                tgt = max(2 * FG, 4 * FG - 2) + 1
            st3 = decide_regular(adj, n, r, tgt)
            # testigo literal de la cota inferior 2rF(G): regular maximo de G en cada copia de A y D
            wit_ok = True
            if True:
                Eset = set(E) | set((b, a) for a, b in E)
                bestU = None
                for mask in range(1, 1 << n):
                    U = [v for v in range(n) if mask >> v & 1]
                    if len(U) == FG and len({sum(1 for u in U if (u, v) in Eset) for v in U}) == 1:
                        bestU = U; break
                W = set((part * r + c) * n + v for part in (0, 3) for c in range(r) for v in bestU)
                degs = {sum(1 for u in adj[v] if u in W) for v in W}
                wit_ok = (len(W) == 2 * r * FG and len(degs) == 1)
            tot["inst"] += 1
            tot["spr_bad"] += (not ok)
            tot["R_unsat"] += (st1 == cp_model.INFEASIBLE)
            tot["R_sat_viol"] += (st1 in (cp_model.OPTIMAL, cp_model.FEASIBLE))
            tot["R_und"] += (st1 == cp_model.UNKNOWN)
            tot["alc"] += (st2 in (cp_model.OPTIMAL, cp_model.FEASIBLE))
            tot["alc_und"] += (st2 == cp_model.UNKNOWN)
            tot["F_unsat"] += (st3 == cp_model.INFEASIBLE)
            tot["F_viol"] += (st3 in (cp_model.OPTIMAL, cp_model.FEASIBLE))
            tot["F_und"] += (st3 == cp_model.UNKNOWN)
            tot["wit_bad"] += (not wit_ok)
            P(f"{n} {r} {M} {nombre} | {sG} {sprH} {ok} | {D} {cota} | {NOMBRE[st1]} {NOMBRE[st2]} | {FG} {NOMBRE[st3]} {wit_ok} | {time.time()-t0:.1f}")
            if st1 in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                P("   CONTRAEJEMPLO (R): E=", E, " S=", S1)
            if st3 in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                P("   CONTRAEJEMPLO (F): E=", E)
    P("TOTAL", tot)
    # controles negativos: el instrumento debe poder decir SAT
    P("# controles negativos")
    n, r = 6, 2
    allp = list(itertools.combinations(range(n), 2))
    E = [(a, b) for a, b in allp if b < n - 1]
    TWINS = gemelos(n, E)
    adj = build_H(n, E, r); N = r * n
    sprH = max(len(a) for a in adj) - min(len(a) for a in adj)
    st, _ = decide_spread(adj, n, r, sprH, 2 * N + 2 * n - 1)          # umbral sin dividir: debe ser SAT
    P(f"control umbral D=spr(H) (sin dividir), n=6 r=2: {NOMBRE[st]} (esperado SAT)")
    st, _ = decide_spread(adj, n, r, sprH // 2 + 1, 2 * N + 2 * n - 1)  # sensibilidad D+1
    P(f"sensibilidad umbral D+1, n=6 r=2, G=K5+K1: {NOMBRE[st]} (informativo)")
    FG = F_bruta(n, E)
    st = decide_regular(adj, n, r, 2 * r * FG)
    P(f"control regular >= 2rF(G) (sin +1): {NOMBRE[st]} (esperado SAT)")
    # objeto alterado: C4 en vez de P4 (se agrega A-D completo): F deberia superar 2rF(G)
    M = len(adj)
    TWINS = []      # el objeto alterado conserva estos automorfismos, pero no se arriesga
    adj2 = [set(a) for a in adj]
    for a in range(0, N):
        for b in range(3 * N, 4 * N):
            adj2[a].add(b); adj2[b].add(a)
    st = decide_regular(adj2, n, r, 2 * r * FG + 1)
    P(f"control objeto alterado (C4[...]): regular >= 2rF(G)+1: {NOMBRE[st]} (esperado SAT)")
    P("# fin", time.strftime('%Y-%m-%d %H:%M:%S'))

main()
