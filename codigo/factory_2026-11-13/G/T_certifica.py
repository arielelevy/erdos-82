# Frente D2 -- certificacion por CP-SAT, en modo DECISION, de h, F y F^{<=1}. Instrumento independiente
# del B&B de Julia (D2_lib.jl): solo comparte el formato de entrada.
# (copia en G: si no hay valor de Julia, el ascenso arranca en 0,35*n en vez de 1; mismo predicado)
#
#   python D2_certifica.py <instancias.txt> <salida.csv> [limite_seg_por_solve] [workers] [que]
#
# instancias.txt: lineas "id n h F hexrows" (h, F = valores de Julia, o -1 si no hay). que: subconjunto de
# "hF1" (por defecto "hF1": h, F y F^{<=1}).
# Para cada cantidad X = max{|S| : spread(H[S]) <= D} (D = floor(spread/2) para h, 0 para F, 1 para F^{<=1}):
#   SAT   de «existe S, |S| >= X, con grados en [c, c+D]» para algun c  (el testigo se re-verifica aparte);
#   UNSAT de «existe S, |S| >= X+1, con grados en [c, c+D]» para TODO c.
# c va FIJO en cada solve (un solve por c): propaga mucho mas que c variable.
# Un UNKNOWN (limite de tiempo) descarta el punto: se escribe "DESCARTADO", nunca un valor.
import sys, time
from ortools.sat.python import cp_model

def parse(line):
    t = line.split()
    ident, n, h, F = t[0], int(t[1]), int(t[2]), int(t[3])
    rows = [int(x, 16) for x in t[4].split(".")]
    assert len(rows) == n
    adj = [[u for u in range(n) if (rows[v] >> u) & 1] for v in range(n)]
    for v in range(n):
        assert v not in adj[v]
        for u in adj[v]: assert v in adj[u]
    return ident, n, h, F, adj

def spread_induced(adj, S):
    Sset = set(S)
    ds = [sum(1 for u in adj[v] if u in Sset) for v in S]
    return max(ds) - min(ds)

def decide(adj, n, D, k, tl, workers):
    """existe S, |S| >= k, spread(H[S]) <= D ?  -> ('SAT', S) / ('UNSAT', None) / ('UNKNOWN', None)"""
    degs = [len(a) for a in adj]
    unknown = False
    for c in range(0, max(degs) - 0 + 1):
        # vertices con grado < c no pueden estar
        cand = [v for v in range(n) if degs[v] >= c]
        if len(cand) < k: continue
        m = cp_model.CpModel()
        x = [m.NewBoolVar(f"x{v}") for v in range(n)]
        for v in range(n):
            if degs[v] < c: m.Add(x[v] == 0)
        for v in cand:
            dv = sum(x[u] for u in adj[v])
            m.Add(dv >= c).OnlyEnforceIf(x[v])
            m.Add(dv <= c + D).OnlyEnforceIf(x[v])
        m.Add(sum(x) >= k)
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = tl
        s.parameters.num_search_workers = workers
        st = s.Solve(m)
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            S = [v for v in range(n) if s.Value(x[v])]
            assert len(S) >= k and spread_induced(adj, S) <= D, "testigo invalido"
            return "SAT", S
        if st != cp_model.INFEASIBLE:
            unknown = True
    return ("UNKNOWN" if unknown else "UNSAT"), None

def _dec(adj, n, D, k, tl, workers):
    t0 = time.time(); st, S = decide(adj, n, D, k, tl, workers)
    print(f"  decision n={n} D={D} k={k}: {st} ({time.time()-t0:.0f}s)", file=sys.stderr, flush=True)
    return st, S

def certify(adj, n, D, guess, tl, workers):
    """devuelve (valor certificado o None, texto)"""
    k = guess if guess > 0 else max(1, int(0.35 * len(adj)))
    st, S = _dec(adj, n, D, k, tl, workers)
    if st == "UNKNOWN": return None, f"DESCARTADO(SAT {k} sin decidir)"
    if st == "UNSAT":
        # la conjetura de Julia seria falsa: bajar hasta SAT (y reportarlo)
        while st == "UNSAT" and k > 1:
            k -= 1
            st, S = _dec(adj, n, D, k, tl, workers)
        if st != "SAT": return None, "DESCARTADO"
    # subir mientras sea SAT
    while True:
        st2, S2 = _dec(adj, n, D, k + 1, tl, workers)
        if st2 == "SAT": k += 1; continue
        if st2 == "UNKNOWN": return None, f"DESCARTADO(SAT {k}; {k+1} sin decidir)"
        return k, f"SAT {k} + UNSAT {k+1}"

def main():
    inp, out = sys.argv[1], sys.argv[2]
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
    workers = int(sys.argv[4]) if len(sys.argv) > 4 else 2
    que = sys.argv[5] if len(sys.argv) > 5 else "hF1"
    done = set()
    try:
        for ln in open(out, encoding="utf-8"):
            done.add(ln.split(",")[0])
    except FileNotFoundError:
        pass
    fo = open(out, "a", encoding="utf-8")
    if not done:
        fo.write("id,n,spread,D,h_julia,F_julia,h_cert,h_estado,F_cert,F_estado,F1_cert,F1_estado,coincide,seg\n"); fo.flush()
    for line in open(inp, encoding="utf-8"):
        if not line.strip() or line.startswith("#"): continue
        ident, n, hj, Fj, adj = parse(line)
        if ident in done: continue
        t0 = time.time()
        degs = [len(a) for a in adj]
        s = max(degs) - min(degs); D = s // 2
        hc, he = certify(adj, n, D, hj, tl, workers) if "h" in que else (None, "no pedido")
        Fc, Fe = certify(adj, n, 0, Fj, tl, workers) if "F" in que else (None, "no pedido")
        if "1" in que:
            F1c, F1e = (hc, he) if (D == 1 and "h" in que) else certify(adj, n, 1, max(Fc or 0, 1), tl, workers)
        else:
            F1c, F1e = None, "no pedido"
        ok = ((hc == hj) if (hc is not None and hj > 0) else "NA", (Fc == Fj) if (Fc is not None and Fj > 0) else "NA")
        fo.write(f"{ident},{n},{s},{D},{hj},{Fj},{hc},{he},{Fc},{Fe},{F1c},{F1e},{ok[0]}/{ok[1]},{time.time()-t0:.1f}\n"); fo.flush()
        print(ident, n, s, hc, he, Fc, Fe, F1c, F1e, ok, f"{time.time()-t0:.1f}s", flush=True)

if __name__ == "__main__":
    main()
