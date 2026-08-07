"""Benchmark CP-SAT vs Gurobi en la pregunta central: existe inducido d-regular >= k?

Por que puede ganar CP-SAT: la pregunta es factibilidad combinatoria pura con implicaciones
reificadas (x_v = 1 ==> deg_S(v) = d), y la direccion CARA del proyecto es probar
INFACTIBILIDAD (los timeouts nunca refutan). CP-SAT prueba UNSAT por clause learning, que en
problemas asi suele superar al branch-and-bound MILP. Ademas paraleliza gratis.

Protocolo (regla del proyecto: validar indice por indice contra su JSON, nunca asumir):
  * instancias con F CERTIFICADO de spread1_certified.json;
  * por instancia: (a) existe >= F con el grado del testigo (esperado SAT),
                   (b) existe >= F+1 para TODO grado (esperado UNSAT en todos);
  * los mismos queries van a Gurobi (exact_F_gurobi.at_least) y a CP-SAT, con el mismo
    limite de tiempo, midiendo tiempo por query;
  * cualquier discrepancia de veredicto se reporta como ERROR (y no se sigue).

Correr con prioridad Idle: es un benchmark, no una carrera contra los decisivos.

Uso: python bench_cpsat.py --ms 28,32,36 --por-m 2 --time 120
"""
import argparse
import json
import time

from ortools.sat.python import cp_model

from exact_F_gurobi import at_least as gurobi_at_least
from refute_half import rebuild


def cpsat_at_least(adj, n, d, k, time_limit=120.0, workers=2):
    """('testigo', S) | ('infactible', None) | ('indeciso', None) — mismo contrato que Gurobi."""
    degs = [adj[v].bit_count() for v in range(n)]
    if d >= n or k > n or sum(1 for g in degs if g >= d) < k:
        return "infactible", None, 0.0
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{v}") for v in range(n)]
    for v in range(n):
        nbrs = [u for u in range(n) if adj[v] >> u & 1]
        if len(nbrs) < d:
            m.Add(x[v] == 0)
            continue
        m.Add(sum(x[u] for u in nbrs) == d).OnlyEnforceIf(x[v])
    m.Add(sum(x) >= k)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = workers
    t0 = time.time()
    st = solver.Solve(m)
    dt = time.time() - t0
    if st == cp_model.OPTIMAL or st == cp_model.FEASIBLE:
        S = [v for v in range(n) if solver.Value(x[v])]
        mask = 0
        for v in S:
            mask |= 1 << v
        # verificacion a mano, nunca se confia en el solver
        if len(S) >= k and all((adj[v] & mask).bit_count() == d for v in S):
            return "testigo", S, dt
        return "indeciso", None, dt
    if st == cp_model.INFEASIBLE:
        return "infactible", None, dt
    return "indeciso", None, dt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--ms", default="28,32,36")
    ap.add_argument("--por-m", type=int, default=2)
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--out", default="resultados_funsearch/bench_cpsat.json")
    args = ap.parse_args()
    datos = json.load(open(args.entrada, encoding="utf-8"))
    res = []
    errores = 0
    for m in [int(x) for x in args.ms.split(",")]:
        cands = [r for r in datos if r["m"] == m and "upper" in r and r.get("certificado")]
        cands.sort(key=lambda r: r["F"])
        for idx, r in enumerate(cands[:args.por_m]):
            adj = rebuild(m, r["upper"])
            F, dg = r["F"], r["grado_testigo"]
            dmax = max(adj[v].bit_count() for v in range(m))
            print(f"\nm={m} idx={idx}: F={F} certificado, testigo en d={dg}", flush=True)

            # (a) SAT esperado: existe >= F en el grado del testigo
            t0 = time.time()
            rg, _ = gurobi_at_least(adj, m, dg, F, args.time)
            tg = time.time() - t0
            rc, _, tc = cpsat_at_least(adj, m, dg, F, args.time)
            ok = rg == "testigo" and rc == "testigo"
            if not ok:
                errores += 1
            print(f"  SAT   d={dg:2} k={F:2}:  gurobi {rg:10} {tg:7.2f}s   "
                  f"cpsat {rc:10} {tc:7.2f}s  {'OK' if ok else '*** ERROR ***'}", flush=True)
            res.append({"m": m, "idx": idx, "tipo": "SAT", "d": dg, "k": F,
                        "gurobi": [rg, round(tg, 2)], "cpsat": [rc, round(tc, 2)]})

            # (b) UNSAT esperado: existe >= F+1 para cada grado
            tot_g = tot_c = 0.0
            peor_g = peor_c = 0.0
            falla = False
            for d in range(dmax + 1):
                t0 = time.time()
                rg, _ = gurobi_at_least(adj, m, d, F + 1, args.time)
                tg = time.time() - t0
                rc, _, tc = cpsat_at_least(adj, m, d, F + 1, args.time)
                tot_g += tg
                tot_c += tc
                peor_g = max(peor_g, tg)
                peor_c = max(peor_c, tc)
                if rg != "infactible" or rc != "infactible":
                    errores += 1
                    falla = True
                    print(f"  *** d={d}: gurobi={rg} cpsat={rc} — no era infactible o "
                          f"hubo timeout: revisar ***", flush=True)
            print(f"  UNSAT k={F + 1:2} (todos los d):  gurobi total {tot_g:7.1f}s "
                  f"peor {peor_g:6.1f}s   cpsat total {tot_c:7.1f}s peor {peor_c:6.1f}s"
                  f"   {'' if not falla else '*** CON FALLAS ***'}", flush=True)
            res.append({"m": m, "idx": idx, "tipo": "UNSAT_todos_d", "k": F + 1,
                        "gurobi_total_s": round(tot_g, 1), "cpsat_total_s": round(tot_c, 1),
                        "gurobi_peor_s": round(peor_g, 1), "cpsat_peor_s": round(peor_c, 1)})
            with open(args.out, "w", encoding="utf-8") as fh:
                json.dump(res, fh, indent=1)
    print(f"\nerrores de veredicto: {errores}", flush=True)
    if errores == 0:
        g = sum(x["gurobi_total_s"] for x in res if x["tipo"] == "UNSAT_todos_d")
        c = sum(x["cpsat_total_s"] for x in res if x["tipo"] == "UNSAT_todos_d")
        print(f"UNSAT total (la direccion cara): gurobi {g:.1f}s  cpsat {c:.1f}s  "
              f"ratio {g / max(c, 0.01):.2f}x", flush=True)


if __name__ == "__main__":
    main()
