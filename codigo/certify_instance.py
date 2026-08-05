"""Certifica F en una instancia guardada, con presupuesto grande. Decide floor(m/2).

Motivo. En m = 20, 24, 28 el minimo CERTIFICADO de F sobre grafos de spread 1 se sienta
exactamente en floor(m/2). En m = 36, regimen denso (d = 14, 15), la escalada se detiene en
F >= 14..17 con floor(m/2) = 18, pero SIN certificar: son cotas inferiores y no refutan nada.

Refutar F >= floor(m/2) exige la direccion CARA: infactibilidad probada para TODO grado en
k = floor(m/2). Este script toma una instancia concreta del JSON y le da presupuesto grande.

Salida posible:
  * F certificado < floor(m/2)  -> REFUTA la conjetura lineal;
  * F certificado >= floor(m/2) -> la conjetura sobrevive en esta instancia;
  * indeciso                    -> no concluye nada (y NO se lee como refutacion).

Uso:
  python certify_instance.py --m 36 --dmax-primero --ilp-time 600 --presupuesto 36000
"""
import argparse
import json
import os
import random
import time

from exact_F_fast import certified_F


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
    ap.add_argument("--cuantas", type=int, default=3,
                    help="cuantas instancias (las de F mas bajo) certificar")
    ap.add_argument("--ilp-time", type=float, default=600.0)
    ap.add_argument("--presupuesto", type=float, default=36000.0)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    out = args.out or f"resultados_funsearch/certify_m{args.m}.json"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    datos = json.load(open(args.entrada, encoding="utf-8"))
    cands = [r for r in datos if r["m"] == args.m and "upper" in r]
    if not cands:
        print(f"sin instancias de m={args.m} en {args.entrada}")
        return 1
    cands.sort(key=lambda r: r["F"])
    cands = cands[:args.cuantas]
    objetivo = args.m // 2
    print(f"m={args.m}: objetivo floor(m/2)={objetivo}. "
          f"{len(cands)} instancias, F previo {[c['F'] for c in cands]}", flush=True)
    prng = random.Random(7)
    res = []
    for i, r in enumerate(cands):
        adj = rebuild(args.m, r["upper"])
        degs = sorted(adj[v].bit_count() for v in range(args.m))
        assert max(degs) - min(degs) <= 1, "la instancia no tiene spread <= 1"
        t0 = time.time()
        F, cert, d = certified_F(adj, args.m, prng, args.ilp_time, args.presupuesto)
        rec = {"m": args.m, "d_huesped": min(degs), "F": F, "certificado": bool(cert),
               "grado_testigo": d, "objetivo": objetivo,
               "refuta_mitad": bool(cert and F < objetivo),
               "segundos": round(time.time() - t0, 1)}
        res.append(rec)
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1)
        estado = ("REFUTA floor(m/2)" if rec["refuta_mitad"]
                  else ("sobrevive" if cert else "INDECISO, no concluye"))
        print(f"  instancia {i} (d={min(degs)}): F={F} {'cert' if cert else 'sin cert'}"
              f"  -> {estado}   [{rec['segundos']}s]", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
