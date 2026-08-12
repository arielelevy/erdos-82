"""Lado Python (CP-SAT) del benchmark de solver CP-SAT vs JuMP+HiGHS/SCIP.

Replica el protocolo de bench_cpsat.py, con Julia como retador en vez de Gurobi:
  * instancias con F CERTIFICADO de spread1_certified.json;
  * por instancia: (a) existe >= F en el grado del testigo   -> esperado SAT
                   (b) existe >= F+1 para TODO grado         -> esperado UNSAT en todos;
  * las MISMAS consultas se exportan a texto plano para que Julia resuelva exactamente
    las mismas; cualquier discrepancia de veredicto se reporta como ERROR.

La direccion CARA es (b): probar infactibilidad. Un timeout NUNCA cuenta como "no existe"
(regla del proyecto), asi que se etiqueta 'indeciso' y se reporta aparte.

Uso: python bench_solver_py.py --ms 20,24,28 --por-m 2 --time 120
"""
import argparse
import json
import time

from bench_cpsat import cpsat_at_least
from refute_half import rebuild


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--ms", default="20,24,28")
    ap.add_argument("--por-m", type=int, default=2)
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--workers", type=int, default=2)
    args = ap.parse_args()

    datos = json.load(open(args.entrada, encoding="utf-8"))
    instancias, consultas, res = [], [], []
    for m in [int(x) for x in args.ms.split(",")]:
        cands = [r for r in datos
                 if r["m"] == m and "upper" in r and r.get("certificado")]
        cands.sort(key=lambda r: r["F"])
        for idx, r in enumerate(cands[:args.por_m]):
            adj = rebuild(m, r["upper"])
            F, dg = r["F"], r["grado_testigo"]
            dmax = max(adj[v].bit_count() for v in range(m))
            ii = len(instancias)
            instancias.append({"i": ii, "m": m, "idx": idx, "F": F, "dg": dg,
                               "adj": [str(a) for a in adj]})
            consultas.append({"i": ii, "tipo": "SAT", "d": dg, "k": F})
            for d in range(dmax + 1):
                consultas.append({"i": ii, "tipo": "UNSAT", "d": d, "k": F + 1})
            print(f"m={m} idx={idx}: F={F} certificado, testigo en d={dg}, "
                  f"dmax={dmax} -> {dmax + 2} consultas", flush=True)

    print(f"\n{len(instancias)} instancias, {len(consultas)} consultas. "
          f"CP-SAT workers={args.workers}, time={args.time}s\n", flush=True)

    print(f"{'i':>3s} {'m':>3s} {'tipo':>6s} {'d':>3s} {'k':>3s} "
          f"{'veredicto':>11s} {'seg':>8s} {'esperado':>10s}")
    errores = 0
    for q in consultas:
        inst = instancias[q["i"]]
        adj = [int(a) for a in inst["adj"]]
        r, S, dt = cpsat_at_least(adj, inst["m"], q["d"], q["k"],
                                  args.time, args.workers)
        esp = "testigo" if q["tipo"] == "SAT" else "infactible"
        ok = (r == esp)
        if not ok:
            errores += 1
        print(f"{q['i']:3d} {inst['m']:3d} {q['tipo']:>6s} {q['d']:3d} {q['k']:3d} "
              f"{r:>11s} {dt:8.3f} {esp:>10s}"
              f"{'' if ok else '   *** ERROR ***'}", flush=True)
        q["cpsat"] = r
        q["cpsat_s"] = dt
        res.append({**q, "m": inst["m"]})

    salida = {"instancias": instancias, "consultas": res,
              "workers": args.workers, "time_limit": args.time,
              "errores_veredicto": errores}
    with open("resultados_funsearch/bench_solver_py.json", "w") as f:
        json.dump(salida, f, indent=1)

    # volcado plano para Julia: cero dependencias de parser
    with open("resultados_funsearch/bench_solver.txt", "w") as f:
        f.write(f"TIME {args.time}\n")
        f.write(f"INSTANCIAS {len(instancias)}\n")
        for it in instancias:
            f.write("I {} {} {} {} {}\n".format(
                it["i"], it["m"], it["F"], it["dg"], " ".join(it["adj"])))
        f.write(f"CONSULTAS {len(res)}\n")
        for q in res:
            f.write("Q {} {} {} {} {} {!r}\n".format(
                q["i"], q["tipo"], q["d"], q["k"], q["cpsat"], q["cpsat_s"]))

    tsat = sum(q["cpsat_s"] for q in res if q["tipo"] == "SAT")
    tuns = sum(q["cpsat_s"] for q in res if q["tipo"] == "UNSAT")
    print(f"\nerrores de veredicto CP-SAT: {errores}")
    print(f"CP-SAT total: SAT {tsat:.2f}s  UNSAT (la direccion cara) {tuns:.2f}s  "
          f"peor {max(q['cpsat_s'] for q in res):.2f}s")


if __name__ == "__main__":
    main()
