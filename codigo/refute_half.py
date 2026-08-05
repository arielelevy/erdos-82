"""Refuta (o no) F >= floor(m/2) preguntando SOLO lo que hace falta.

Optimizacion de direccion. certified_F escala k desde una cota inferior y pide infactibilidad en
cada nivel: paga toda la escalera. Pero para refutar F >= floor(m/2) alcanza UNA pregunta,

    existe un inducido regular de tamano >= floor(m/2)?

Si la respuesta es infactibilidad PROBADA para todo grado, entonces F < floor(m/2) y la conjetura
lineal cae. Si aparece un testigo, la conjetura sobrevive en esa instancia. Un timeout deja el
caso indeciso y NO se lee como refutacion.

Es el mismo costo que un solo nivel de la escalera, no el de calcular F exacto.

Uso: python refute_half.py --m 36 --ilp-time 1200
"""
import argparse
import json
import os
import random
import time

from exact_F_fast import exists_regular_at_least


def rebuild(m, upper):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--cuantas", type=int, default=6)
    ap.add_argument("--ilp-time", type=float, default=1200.0)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    out = args.out or f"resultados_funsearch/refute_half_m{args.m}.json"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    datos = json.load(open(args.entrada, encoding="utf-8"))
    cands = [r for r in datos if r["m"] == args.m and "upper" in r]
    cands.sort(key=lambda r: r["F"])
    cands = cands[:args.cuantas]
    k = args.m // 2
    print(f"m={args.m}: la pregunta es si existe regular de tamano >= {k}. "
          f"{len(cands)} instancias, F previo {[c['F'] for c in cands]}", flush=True)
    prng = random.Random(11)
    res = []
    for i, r in enumerate(cands):
        adj = rebuild(args.m, r["upper"])
        degs = sorted(adj[v].bit_count() for v in range(args.m))
        assert max(degs) - min(degs) <= 1
        t0 = time.time()
        hay = exists_regular_at_least(adj, args.m, k, args.ilp_time, prng)
        veredicto = {True: "existe: la conjetura sobrevive aca",
                     False: "NO EXISTE (certificado): REFUTA F >= floor(m/2)",
                     None: "indeciso: no concluye"}[hay]
        rec = {"m": args.m, "d_huesped": min(degs), "F_previo": r["F"], "k": k,
               "existe_regular_k": hay, "veredicto": veredicto,
               "refuta": hay is False, "segundos": round(time.time() - t0, 1)}
        res.append(rec)
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1)
        print(f"  instancia {i} (d={min(degs)}, F previo {r['F']}): {veredicto}"
              f"   [{rec['segundos']}s]", flush=True)
        if hay is False:
            print(f"\n*** F >= floor(m/2) REFUTADA en m={args.m} ***", flush=True)
            return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
