"""Rama 7: leer POR QUE los refutadores no tienen regular inducido de tamano >= floor(m/2).

Nuestras refutaciones certificadas (refute_half m=32 y m=36) probaron infactibilidad y nadie
leyo el certificado. Con Gurobi eso ahora es una llamada: computeIIS() devuelve un subsistema
infactible IRREDUCIBLE — que vertices y que ecuaciones de grado bastan para prohibir el
conjunto regular grande. Ese nucleo es la obstruccion, y entenderla es como se encuentran
construcciones (el lado alcanzable, la cota superior).

Seleccion de instancias: se reproduce EXACTAMENTE la de refute_half.py (filtrar por m, ordenar
por F, tomar las primeras --cuantas) y se toma el indice registrado en su JSON. Nunca asumir el
veredicto: antes de pedir el IIS se re-verifica que el modelo es INFEASIBLE.

Direccion del solver: el IIS solo se computa sobre status INFEASIBLE probado. Un timeout del
solve o del IIS se registra como indeciso y no se interpreta.

Uso:
  python iis_refuters.py --m 32 --indice 4
  python iis_refuters.py --m 36 --indice 0
"""
import argparse
import json
import os
import time

import gurobipy as gp
from gurobipy import GRB

import exact_F_gurobi as eg
from refute_half import rebuild


def iis_para_grado(adj, n, d, k, time_solve, time_iis):
    """Resuelve 'existe d-regular inducido de tamano >= k'; si es INFEASIBLE, extrae el IIS.

    Devuelve un registro con status y, si hubo IIS, los vertices del nucleo.
    """
    degs = [adj[v].bit_count() for v in range(n)]
    elegibles = sum(1 for g in degs if g >= d)
    if d >= n or k > n or elegibles < k:
        return {"d": d, "status": "infactible_combinatoria",
                "detalle": f"solo {elegibles} vertices con grado >= {d}"}
    m, x, card = eg._modelo_por_grado(adj, n, d)
    card.RHS = k
    m.Params.TimeLimit = time_solve
    m.optimize()
    if m.Status == GRB.OPTIMAL and m.SolCount > 0:
        S = [v for v in range(n) if x[v].X > 0.5]
        return {"d": d, "status": "testigo", "S": S}
    if m.Status != GRB.INFEASIBLE:
        return {"d": d, "status": "indeciso", "gurobi_status": int(m.Status)}

    # INFEASIBLE probado: recien aca se pide el nucleo irreducible
    m.Params.TimeLimit = time_iis
    try:
        m.computeIIS()
    except gp.GurobiError as e:
        return {"d": d, "status": "iis_fallo", "error": str(e)}
    if not m.IISMinimal:
        # IIS parcial por tiempo: sigue siendo un subsistema infactible valido, solo no minimo
        minimal = False
    else:
        minimal = True

    nucleo_indicadoras = []
    for gc in m.getGenConstrs():
        if gc.IISGenConstr:
            binvar, _, _, _, _ = m.getGenConstrIndicator(gc)
            # el nombre es "x[v]"
            v = int(binvar.VarName.split("[")[1].rstrip("]"))
            nucleo_indicadoras.append(v)
    lineales = []
    for c in m.getConstrs():
        if c.IISConstr:
            lineales.append(c.ConstrName)
    cotas = [int(v.VarName.split("[")[1].rstrip("]"))
             for v in m.getVars() if v.IISLB or v.IISUB]
    return {"d": d, "status": "IIS", "iis_minimal": minimal,
            "vertices_indicadoras": sorted(nucleo_indicadoras),
            "n_indicadoras": len(nucleo_indicadoras),
            "restricciones_lineales": lineales,
            "vertices_por_cotas": sorted(cotas)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--indice", type=int, required=True,
                    help="indice en el orden de refute_half (sort por F, primeras --cuantas)")
    ap.add_argument("--cuantas", type=int, default=6)
    ap.add_argument("--time-solve", type=float, default=1800.0)
    ap.add_argument("--time-iis", type=float, default=1800.0)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    out = args.out or f"resultados_funsearch/iis_refuter_m{args.m}.json"

    datos = json.load(open(args.entrada, encoding="utf-8"))
    cands = [r for r in datos if r["m"] == args.m and "upper" in r]
    cands.sort(key=lambda r: r["F"])
    cands = cands[:args.cuantas]
    r = cands[args.indice]
    adj = rebuild(args.m, r["upper"])
    degs = sorted(adj[v].bit_count() for v in range(args.m))
    assert max(degs) - min(degs) <= 1
    k = args.m // 2
    dmax = max(degs)
    print(f"m={args.m} indice={args.indice}: F_previo={r['F']}, grados {degs[0]}/{degs[-1]}, "
          f"pregunta: regular >= {k}", flush=True)

    res = {"m": args.m, "indice": args.indice, "F_previo": r["F"], "k": k,
           "d_huesped": degs[0], "grados": [degs[0], degs[-1]], "por_grado": []}
    for d in range(dmax + 1):
        t0 = time.time()
        rec = iis_para_grado(adj, args.m, d, k, args.time_solve, args.time_iis)
        rec["segundos"] = round(time.time() - t0, 1)
        res["por_grado"].append(rec)
        if rec["status"] == "IIS":
            print(f"  d={d:3}: IIS {'minimo' if rec['iis_minimal'] else 'PARCIAL'} con "
                  f"{rec['n_indicadoras']} indicadoras, vertices "
                  f"{rec['vertices_indicadoras']}, lineales {rec['restricciones_lineales']}"
                  f"   [{rec['segundos']}s]", flush=True)
        else:
            print(f"  d={d:3}: {rec['status']}   [{rec['segundos']}s]", flush=True)
        if rec["status"] == "testigo":
            print(f"  *** TESTIGO en d={d}: contradice la refutacion guardada — revisar "
                  f"seleccion de instancia ***", flush=True)
        tmp = out + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1)
        os.replace(tmp, out)

    # resumen transversal: en cuantos grados aparece cada vertice en el nucleo
    from collections import Counter
    cnt = Counter()
    for rec in res["por_grado"]:
        if rec["status"] == "IIS":
            cnt.update(rec["vertices_indicadoras"])
    print("\nfrecuencia de cada vertice en los nucleos IIS (vertice: cuantos grados):", flush=True)
    print("  ", dict(sorted(cnt.items(), key=lambda kv: -kv[1])), flush=True)


if __name__ == "__main__":
    main()
