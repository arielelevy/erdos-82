"""Escala de F en grafos de spread 1 a m grande: decide si (BOOT) tiene margen.

Por que decide. (BOOT') pide que la clase de ventana estrecha cumpla F >= 4.26 sqrt(m), que es
cualquier constante por encima de la de Dyson-McKay. Entonces:

    F ~ c*m      -> margen enorme, (BOOT') muy plausible
    F ~ m^{2/3}  -> margen m^{1/6}, (BOOT') plausible
    F ~ sqrt(m)  -> SIN margen, (BOOT) muerta

O sea que el caso malo es uno solo, y la pregunta es si F sigue a m^{2/3} o cae a sqrt(m).

Direccion del solver: la BARATA. Se buscan testigos regulares y se verifican a mano, asi que
todo lo reportado es una cota INFERIOR valida de F, y un timeout solo la debilita. Eso es lo que
permite llegar a m = 128, muy por encima de donde F es computable exactamente. Refutar necesitaba
la direccion cara (y ya se hizo en m = 32, 36); medir la escala no.

Datos previos, con F exacto certificado (spread1_certified.py):
    m=20 -> 10    m=24 -> 12    m=28 -> 14      (= floor(m/2) exacto)
    m=32 -> [14,15]   m=36 -> [14,17]           (floor(m/2) REFUTADO en los dos)

Uso: python spread1_scaling.py --ns 48,64,96,128 --muestras 3
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np

from scale_separation import lower_bound_F
from spread1_certified import spread1_graph


def save(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1)
    for intento in range(40):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.25 * (intento + 1))
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="48,64,96,128")
    ap.add_argument("--muestras", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--ilp-time", type=float, default=60.0)
    ap.add_argument("--presupuesto", type=float, default=1800.0)
    ap.add_argument("--out", default="resultados_funsearch/spread1_scaling.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    prng = random.Random(args.seed)
    res = []

    def log(s):
        print(s, flush=True)

    for m in [int(x) for x in args.ns.split(",")]:
        raiz = math.sqrt(m)
        dostercios = m ** (2 / 3)
        # el regimen duro es d cerca del tope que permite la reduccion por complemento
        dmax = max(2, (m - 3) // 2)
        ds = sorted({dmax, max(2, int(0.75 * dmax)), max(2, dmax // 2)})
        log(f"\nm={m}: sqrt(m)={raiz:.1f}  m^(2/3)={dostercios:.1f}  0.4m={0.4 * m:.1f}"
            f"  2log2m={2 * math.log2(m):.1f}   d en {ds}")
        for d in ds:
            for s in range(args.muestras):
                adj, b = spread1_graph(m, d, rng)
                if adj is None:
                    continue
                t0 = time.time()
                F_lb, d_star, agotado = lower_bound_F(adj, m, prng, args.ilp_time, 0, log,
                                                      presupuesto=args.presupuesto)
                rec = {"m": m, "d": d, "b": b, "F_lb": F_lb, "grado": d_star,
                       "F_lb_sobre_m": F_lb / m, "F_lb_sobre_raiz": F_lb / raiz,
                       "F_lb_sobre_dostercios": F_lb / dostercios,
                       "presupuesto_agotado": agotado,
                       "segundos": round(time.time() - t0, 1)}
                res.append(rec)
                save(args.out, res)
                log(f"  m={m} d={d} b={b}: F >= {F_lb} (grado {d_star})"
                    f"   F/m={F_lb / m:.3f}  F/sqrt(m)={F_lb / raiz:.2f}"
                    f"  F/m^(2/3)={F_lb / dostercios:.2f}  [{rec['segundos']}s]")
    log("\n" + f"{'m':>4} {'mejor F_lb':>10} {'F/m':>7} {'F/sqrt(m)':>10} {'F/m^(2/3)':>10}")
    porm = {}
    for r in res:
        porm[r["m"]] = max(porm.get(r["m"], 0), r["F_lb"])
    for m in sorted(porm):
        F = porm[m]
        log(f"{m:4} {F:10} {F / m:7.3f} {F / math.sqrt(m):10.2f} {F / m ** (2 / 3):10.2f}")
    log("\nLectura: F/sqrt(m) creciendo => hay margen para (BOOT'); F/sqrt(m) plano en ~4.26")
    log("=> sin margen y (BOOT) muere. F_lb es cota inferior, asi que un F/sqrt(m) alto es firme;")
    log("un F/sqrt(m) bajo puede ser debilidad de la busqueda y no informa.")


if __name__ == "__main__":
    main()
