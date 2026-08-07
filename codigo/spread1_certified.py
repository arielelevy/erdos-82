"""Test decisivo de "grados en {d, d+1} ==> F >= c*m", con F exacto CERTIFICADO.

Por que este test antes de intentar el teorema. Los datos de spread acotado daban
min F/n = 0.500 exacto a n=32, plano en n, y de ahi salio la conjetura F >= floor(m/2). Pero
esos numeros vienen de un recocido con 250 pasos y 2 reinicios. Y hay una razon fuerte para
dudar: si d ~ m/2 el grafo tiene densidad ~1/2 y grados casi constantes, o sea es casi-regular
pseudoaleatorio, y ahi el primer momento pone el mayor inducido regular en ~m^{2/3}, MUY por
debajo de m/2. Si eso se confirma, F >= floor(m/2) es falsa y no hay que gastar tiempo en
demostrarla.

Reduccion previa que se usa: F(H) = F(complemento H) y el complemento de un grafo con grados
{d, d+1} tiene grados {m-2-d, m-1-d}, tambien de hueco 1. Luego WLOG d+1 <= (m-1)/2. El caso
facil es d chico (Caro-Wei da alpha >= m/(d+2), ya lineal); el caso duro es d ~ m/2, que es
justo donde este script mide.

Direccion del solver: F exacto y certificado por factibilidad con umbral (exact_F_fast). Un
timeout se reporta como NO certificado y no se usa para refutar nada.

Uso:
  python spread1_certified.py --ns 20,24,28,32 --muestras 6
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np

from exact_F_gurobi import certified_F
from scale_separation import havel_hakimi, shuffle_double_swaps


def spread1_graph(m, d, rng, sweeps=25):
    """Grafo aleatorio con grados en {d, d+1}, mezclado por dobles intercambios."""
    # cuantos vertices de grado d+1: la suma tiene que ser par
    for b in list(rng.permutation(m + 1)):
        b = int(b)
        if (m * d + b) % 2:
            continue
        if b == 0 or b == m:
            continue                      # regular: F = m, no informa
        target = [d + 1] * b + [d] * (m - b)
        adj = havel_hakimi(target, m, rng)
        if adj is None:
            continue
        adj, _ = shuffle_double_swaps(adj, m, rng, sweeps)
        ds = sorted(adj[v].bit_count() for v in range(m))
        if ds != sorted(target):
            continue
        return adj, b
    return None, None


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
    ap.add_argument("--ns", default="20,24,28,32")
    ap.add_argument("--muestras", type=int, default=6,
                    help="grafos por (m, d)")
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--ilp-time", type=float, default=25.0)
    ap.add_argument("--presupuesto", type=float, default=600.0)
    ap.add_argument("--out", default="resultados_funsearch/spread1_certified.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    prng = random.Random(args.seed)
    res = []
    for m in [int(x) for x in args.ns.split(",")]:
        # WLOG d+1 <= (m-1)/2 por complemento; el caso duro es d cerca del tope
        dmax = max(2, (m - 3) // 2)
        ds = sorted({max(2, dmax - k) for k in (0, 1, 2, dmax // 2, dmax - 2)})
        print(f"\nm={m}: WLOG d+1 <= (m-1)/2, o sea d <= {dmax}. "
              f"referencias: m/2={m / 2:.1f}  m^(2/3)={m ** (2 / 3):.1f}  "
              f"2log2m={2 * math.log2(m):.1f}", flush=True)
        for d in ds:
            mejor = None
            for s in range(args.muestras):
                adj, b = spread1_graph(m, d, rng)
                if adj is None:
                    continue
                t0 = time.time()
                F, cert, dg = certified_F(adj, m, prng, args.ilp_time, args.presupuesto)
                rec = {"m": m, "d": d, "b_grado_d_mas_1": b, "F": F,
                       "certificado": bool(cert), "grado_testigo": dg,
                       "F_sobre_m": F / m, "mitad": m // 2,
                       "m_dos_tercios": m ** (2 / 3), "dos_log2m": 2 * math.log2(m),
                       "viola_mitad": bool(cert and F < m // 2),
                       "segundos": round(time.time() - t0, 1),
                       "upper": [1 if adj[i] >> j & 1 else 0
                                 for i in range(m) for j in range(i + 1, m)]}
                res.append(rec)
                if cert and (mejor is None or F < mejor):
                    mejor = F
                marca = "" if not cert else ("  <-- VIOLA floor(m/2)" if F < m // 2 else "")
                print(f"  d={d:3} b={b:3} F={F:3} {'cert' if cert else 'SIN CERT'}"
                      f"  F/m={F / m:.3f}{marca}", flush=True)
                save(args.out, res)
            if mejor is not None:
                print(f"  d={d:3}: mejor F certificado = {mejor}"
                      f"  (floor(m/2)={m // 2})", flush=True)
    viol = [r for r in res if r["viola_mitad"]]
    print(f"\ncertificados: {sum(1 for r in res if r['certificado'])}/{len(res)}")
    print(f"violaciones de F >= floor(m/2): {len(viol)}")
    for r in viol[:10]:
        print(f"  m={r['m']} d={r['d']} F={r['F']} < {r['mitad']}"
              f"   (m^2/3={r['m_dos_tercios']:.1f})")


if __name__ == "__main__":
    main()
