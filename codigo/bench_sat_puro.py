"""Benchmark SAT puro (Kissat / CaDiCaL) vs CP-SAT en "existe d-regular inducido >= k".

Un nivel mas abajo que CP-SAT: CNF con cardinalidad por totalizers y CDCL puro. Motivos:
(a) los CDCL puros a veces ganan en UNSAT, que es nuestra direccion cara; (b) el camino
a certificados DRAT verificables por checker independiente pasa por aca.

Codificacion. Variables x_1..x_m. Para cada v con deg(v) >= d:
    "x_v ==> (sum_{u in N(v)} x_u = d)"  =  totalizer de igualdad con ~x_v agregado a
    CADA clausula (relajacion estandar: con x_v = 0 las clausulas quedan satisfechas y las
    auxiliares libres; con x_v = 1 la igualdad se activa entera).
Para v con deg(v) < d: clausula unitaria ~x_v. Global: atleast(sum x >= k) por totalizer.

Protocolo identico a bench_cpsat: instancias con F CERTIFICADO, query SAT del testigo y
barrido UNSAT de F+1 en todos los grados, veredictos comparados contra el certificado y
entre solvers; testigos verificados a mano. Cualquier discrepancia es ERROR.

Uso: python bench_sat_puro.py --ms 28,32,36 --por-m 2 --time 120
"""
import argparse
import json
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Cadical195, Kissat404

from bench_cpsat import cpsat_at_least
from refute_half import rebuild


def cnf_at_least(adj, n, d, k):
    """CNF para 'existe d-regular inducido de tamano >= k'. Devuelve (clauses, nvars)."""
    pool = IDPool(start_from=n + 1)
    clauses = []
    xs = list(range(1, n + 1))
    for v in range(n):
        nbrs = [u + 1 for u in range(n) if adj[v] >> u & 1]
        if len(nbrs) < d:
            clauses.append([-(v + 1)])
            continue
        enc = CardEnc.equals(lits=nbrs, bound=d, vpool=pool,
                             encoding=EncType.totalizer)
        for c in enc.clauses:
            clauses.append([-(v + 1)] + c)
    enc = CardEnc.atleast(lits=xs, bound=k, vpool=pool, encoding=EncType.totalizer)
    clauses.extend(enc.clauses)
    return clauses, pool.top


def sat_at_least(adj, n, d, k, SolverCls, time_limit=120.0):
    """('testigo', S) | ('infactible', None) | ('indeciso', None), con tiempo."""
    degs = [adj[v].bit_count() for v in range(n)]
    if d >= n or k > n or sum(1 for g in degs if g >= d) < k:
        return "infactible", None, 0.0
    clauses, _ = cnf_at_least(adj, n, d, k)
    t0 = time.time()
    with SolverCls(bootstrap_with=clauses) as s:
        # pysat no corta por tiempo a los no-incrementales: se mide y se acepta el costo
        res = s.solve()
        dt = time.time() - t0
        if res:
            modelo = s.get_model()
            pos = {abs(l) for l in modelo if l > 0}
            S = [v for v in range(n) if (v + 1) in pos]
            mask = 0
            for v in S:
                mask |= 1 << v
            if len(S) >= k and all((adj[v] & mask).bit_count() == d for v in S):
                return "testigo", S, dt
            return "indeciso", None, dt
        return "infactible", None, dt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--ms", default="28,32,36")
    ap.add_argument("--por-m", type=int, default=2)
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--out", default="resultados_funsearch/bench_sat_puro.json")
    args = ap.parse_args()
    datos = json.load(open(args.entrada, encoding="utf-8"))
    res, errores = [], 0
    solvers = [("cadical195", Cadical195), ("kissat404", Kissat404)]
    for m in [int(x) for x in args.ms.split(",")]:
        cands = [r for r in datos if r["m"] == m and "upper" in r and r.get("certificado")]
        cands.sort(key=lambda r: r["F"])
        for idx, r in enumerate(cands[:args.por_m]):
            adj = rebuild(m, r["upper"])
            F, dg = r["F"], r["grado_testigo"]
            dmax = max(adj[v].bit_count() for v in range(m))
            print(f"\nm={m} idx={idx}: F={F} certificado, testigo en d={dg}", flush=True)
            # SAT esperado
            rc, _, tc = cpsat_at_least(adj, m, dg, F, args.time)
            fila = {"m": m, "idx": idx, "tipo": "SAT", "cpsat_s": round(tc, 2)}
            linea = f"  SAT   d={dg:2} k={F:2}:  cpsat {rc:9} {tc:6.2f}s"
            for nom, S_ in solvers:
                rs, _, ts = sat_at_least(adj, m, dg, F, S_, args.time)
                fila[nom + "_s"] = round(ts, 2)
                linea += f"   {nom} {rs:9} {ts:6.2f}s"
                if rs != "testigo":
                    errores += 1
            if rc != "testigo":
                errores += 1
            print(linea, flush=True)
            res.append(fila)
            # UNSAT esperado en todos los grados
            tot = {nom: 0.0 for nom, _ in solvers}
            tot["cpsat"] = 0.0
            falla = False
            for d in range(dmax + 1):
                rc, _, tc = cpsat_at_least(adj, m, d, F + 1, args.time)
                tot["cpsat"] += tc
                if rc != "infactible":
                    errores += 1
                    falla = True
                for nom, S_ in solvers:
                    rs, _, ts = sat_at_least(adj, m, d, F + 1, S_, args.time)
                    tot[nom] += ts
                    if rs != "infactible":
                        errores += 1
                        falla = True
            linea = f"  UNSAT k={F + 1:2} (todos los d):  cpsat {tot['cpsat']:6.1f}s"
            for nom, _ in solvers:
                linea += f"   {nom} {tot[nom]:6.1f}s"
            if falla:
                linea += "   *** CON FALLAS ***"
            print(linea, flush=True)
            res.append({"m": m, "idx": idx, "tipo": "UNSAT_todos_d",
                        **{k2: round(v, 1) for k2, v in tot.items()}})
            with open(args.out, "w", encoding="utf-8") as fh:
                json.dump(res, fh, indent=1)
    print(f"\nerrores de veredicto: {errores}", flush=True)
    if errores == 0:
        u = [x for x in res if x["tipo"] == "UNSAT_todos_d"]
        tc = sum(x["cpsat"] for x in u)
        print("UNSAT total: cpsat {:.1f}s".format(tc), flush=True)
        for nom, _ in solvers:
            tn = sum(x[nom] for x in u)
            print(f"             {nom} {tn:.1f}s  ratio vs cpsat {tc / max(tn, 0.01):.2f}x",
                  flush=True)


if __name__ == "__main__":
    main()
