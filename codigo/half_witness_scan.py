"""Testea F >= floor(m/2) en grafos de spread 1 a m grande, por la direccion BARATA.

Hallazgo que motiva esto (spread1_certified.py, F exacto certificado):

    m=20: min F = 10 = floor(m/2)      m=24: 12 = floor(m/2)      m=28: 14 = floor(m/2)

y eso barriendo d hasta el tope permitido por la reduccion de complemento (d+1 <= (m-1)/2), o
sea incluyendo el regimen denso d ~ m/2, que es el duro. El minimo se sienta EXACTAMENTE en
floor(m/2) en tres valores de m, y m^{2/3} queda muy por debajo (9.2 contra 14 en m=28). O sea
que la prediccion "va a caer a m^{2/3}" era equivocada: el spread aditivo 1 fuerza F lineal.

La asimetria que hace esto barato. Para CONFIRMAR F >= floor(m/2) alcanza exhibir un inducido
regular de tamano floor(m/2) y verificarlo: direccion facil del ILP, y un timeout no invalida
nada. Solo REFUTAR exige optimalidad certificada. Entonces la conjetura se puede testear a m
mucho mayor que el rango donde F es computable.

Salida: para cada (m, d) dice si se hallo testigo de tamano floor(m/2). Un "NO HALLADO" no
refuta; marca un candidato que hay que certificar aparte con spread1_certified.py.

Uso: python half_witness_scan.py --ns 40,48,56,64,80 --muestras 3
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np

from exact_F_fast import exists_regular_at_least, greedy_regular
from spread1_certified import spread1_graph


def save(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1)
    # os.replace falla con PermissionError en Windows si otro proceso tiene el archivo
    # abierto un instante (indexador, antivirus, una lectura de estado). Sin reintento eso
    # mata una corrida de horas por un lock de milisegundos.
    for intento in range(40):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.25 * (intento + 1))
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="40,48,56,64,80")
    ap.add_argument("--muestras", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--ilp-time", type=float, default=30.0)
    ap.add_argument("--out", default="resultados_funsearch/half_witness_scan.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    prng = random.Random(args.seed)
    res = []
    for m in [int(x) for x in args.ns.split(",")]:
        k = m // 2
        dmax = max(2, (m - 3) // 2)
        ds = sorted({dmax, dmax - 1, dmax - 2, max(2, dmax // 2), max(2, dmax // 4)})
        print(f"\nm={m}: objetivo floor(m/2)={k}   (m^(2/3)={m ** (2 / 3):.1f}, "
              f"2log2m={2 * math.log2(m):.1f}); d hasta {dmax}", flush=True)
        for d in ds:
            for s in range(args.muestras):
                adj, b = spread1_graph(m, d, rng)
                if adj is None:
                    continue
                t0 = time.time()
                # greedy primero: si ya alcanza, no se gasta ILP
                g = max((greedy_regular(adj, m, dd, prng, tries=4)
                         for dd in range(0, min(m, 2 * k))), default=0)
                if g >= k:
                    hay = True
                else:
                    hay = exists_regular_at_least(adj, m, k, args.ilp_time, prng)
                etiqueta = {True: "testigo OK", False: "NO EXISTE (certificado)",
                            None: "no hallado (indeciso)"}[hay]
                rec = {"m": m, "d": d, "b": b, "objetivo": k, "greedy": g,
                       "resultado": etiqueta, "segundos": round(time.time() - t0, 1)}
                res.append(rec)
                save(args.out, res)
                marca = "" if hay is True else "   <-- CANDIDATO, certificar"
                print(f"  d={d:3} b={b:3} greedy={g:3} -> {etiqueta}"
                      f"  [{rec['segundos']}s]{marca}", flush=True)
    ok = sum(1 for r in res if r["resultado"] == "testigo OK")
    print(f"\ntestigos de tamano floor(m/2) hallados: {ok}/{len(res)}")
    for r in res:
        if r["resultado"] != "testigo OK":
            print(f"  candidato: m={r['m']} d={r['d']} -> {r['resultado']}")


if __name__ == "__main__":
    main()
