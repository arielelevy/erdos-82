# Frente D2 -- Q_t bent (t = 32, m = 64) por CP-SAT en modo decision, un solve por ventana [c, c+D] fija.
#   python D2_bent_cpsat.py <instancia.inst> <salida.log> <k> <limite_seg_por_c> <workers>
# Pregunta: «existe S, |S| >= k, con grados de H[S] en [c, c+D]?» para cada c. D = floor(spread/2).
# Respuesta global para k: SI (algun c SAT, testigo verificado) / NO (todo c UNSAT) / SIN DECIDIR (algun c
# agoto el limite y ninguno fue SAT). Un limite agotado nunca se lee como valor.
import sys, time
from ortools.sat.python import cp_model
from D2_certifica import parse, spread_induced

def main():
    inst, out, k, tl, workers = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    ident, n, _, _, adj = parse(open(inst, encoding="utf-8").readline())
    degs = [len(a) for a in adj]; s = max(degs) - min(degs); D = s // 2
    fo = open(out, "a", encoding="utf-8")
    def msg(x):
        fo.write(x + "\n"); fo.flush(); print(x, flush=True)
    msg(f"{ident} n={n} spread={s} D={D} k={k} limite={tl}s workers={workers}")
    res = {}
    # argumento opcional 6: lista de c separada por comas (para repartir los c en procesos paralelos;
    # entonces la respuesta global se arma juntando los logs: NO solo si TODOS los c dan UNSAT)
    cs = [int(t) for t in sys.argv[6].split(",")] if len(sys.argv) > 6 else range(0, max(degs) + 1)
    for c in cs:
        cand = [v for v in range(n) if degs[v] >= c]
        if len(cand) < k:
            res[c] = "UNSAT(trivial)"; continue
        m = cp_model.CpModel()
        x = [m.NewBoolVar(f"x{v}") for v in range(n)]
        for v in range(n):
            if degs[v] < c: m.Add(x[v] == 0)
        for v in cand:
            dv = sum(x[u] for u in adj[v])
            m.Add(dv >= c).OnlyEnforceIf(x[v]); m.Add(dv <= c + D).OnlyEnforceIf(x[v])
        m.Add(sum(x) >= k)
        sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = tl; sv.parameters.num_search_workers = workers
        t0 = time.time(); st = sv.Solve(m)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            S = [v for v in range(n) if sv.Value(x[v])]
            assert len(S) >= k and spread_induced(adj, S) <= D
            res[c] = "SAT"
            msg(f"  c={c}: SAT |S|={len(S)} ({sum(1 for v in S if v < n//2)} altos) {time.time()-t0:.1f}s S={S}")
            break
        res[c] = "UNSAT" if st == cp_model.INFEASIBLE else "UNKNOWN"
        msg(f"  c={c}: {res[c]} {time.time()-t0:.1f}s")
    if "SAT" in res.values(): msg(f"k={k}: SI")
    elif "UNKNOWN" in res.values(): msg(f"k={k}: SIN DECIDIR (c sin decidir: {[c for c in res if res[c]=='UNKNOWN']})")
    else: msg(f"k={k}: NO (UNSAT para todo c)  =>  h <= {k-1}")

if __name__ == "__main__":
    main()
