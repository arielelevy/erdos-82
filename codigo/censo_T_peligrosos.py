"""Censo de T peligrosos sobre la muestra de McKay: la premisa del argumento de conteo.

El argumento que mata la extension por un vertice depende de UN numero: la cantidad de
clausulas (T de tamano 6 con spread inducido <= 1) por grafo. Con c clausulas, la esperanza
de vecindades sobrevivientes es 2^29 (1 - 1/64)^c, que cruza 1 en c ~ 1277. Medido sobre 66
grafos: 4736-4937. Este censo lo mide sobre decenas de miles de la muestra publica
(regsub_ge7.29some.g6.gz) SIN ningun solver: contar es combinatoria pura.

Si min(c) >> 1277 sobre todo el censo, la premisa queda establecida a escala de la muestra.

Uso: python censo_T_peligrosos.py --cuantos 10000 --desde 0
"""
import argparse
import json
import math
import os
import time

from extend_rge7_n30 import leer_g6, peligrosos
from half_degree_set import save


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="../datos/regsub_ge7.29some.g6.gz")
    ap.add_argument("--cuantos", type=int, default=10000)
    ap.add_argument("--desde", type=int, default=0, help="offset para particionar en procesos")
    ap.add_argument("--out", default="resultados_funsearch/censo_T_peligrosos.json")
    args = ap.parse_args()
    out = args.out if args.desde == 0 else args.out.replace(".json", f"_{args.desde}.json")
    grafos = [a for (_, a) in leer_g6(args.entrada, args.desde + args.cuantos)[args.desde:]]
    n = 29
    umbral = math.log(2 ** n) / math.log(64.0 / 63.0)
    print(f"censo de {len(grafos)} grafos (desde {args.desde}); umbral de conteo ~ {umbral:.0f}",
          flush=True)
    cs = []
    t0 = time.time()
    for i, adj in enumerate(grafos):
        c = len(peligrosos(adj, n, 6))
        cs.append(c)
        if (i + 1) % 200 == 0:
            print(f"  {i + 1}: min={min(cs)} max={max(cs)} media={sum(cs) / len(cs):.0f} "
                  f"[{time.time() - t0:.0f}s]", flush=True)
            save(out, {"n": n, "umbral": round(umbral), "procesados": len(cs),
                       "min": min(cs), "max": max(cs),
                       "media": round(sum(cs) / len(cs), 1),
                       "bajo_umbral": sum(1 for x in cs if x <= umbral)})
    save(out, {"n": n, "umbral": round(umbral), "procesados": len(cs),
               "min": min(cs), "max": max(cs), "media": round(sum(cs) / len(cs), 1),
               "bajo_umbral": sum(1 for x in cs if x <= umbral),
               "percentiles": {p: sorted(cs)[int(len(cs) * p / 100)]
                               for p in (1, 5, 50, 95, 99)}})
    print(f"\nFINAL: {len(cs)} grafos | min={min(cs)} max={max(cs)} "
          f"media={sum(cs) / len(cs):.0f} | bajo umbral ({umbral:.0f}): "
          f"{sum(1 for x in cs if x <= umbral)}", flush=True)


if __name__ == "__main__":
    main()
