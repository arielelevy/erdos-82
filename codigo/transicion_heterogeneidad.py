"""La transicion sistematico <-> fluctuante: F exacto contra la prediccion sin parametros.

Teoria (paper §4-5.5). En el modelo por tipos con semiancho h (tipos uniformes en
[1/2-h, 1/2+h], arista con prob (a_i+a_j)/2), optimizando ventana contra deriva:

    ventana de ancho delta  ->  m*delta/(2h) vertices  y  tope por deriva  (2/delta)^2
    igualando:  delta = 2 (h/m)^{1/4}   ==>   F ~ sqrt(m/h)

y el conteo homogeneo capa en m^{2/3}. Prediccion FINAL, sin constantes libres:

    F(m, h)  ~  min( m^{2/3},  sqrt(m/h) )        [cruce en h = m^{-1/3}]

h = 0 es G(m,1/2) (heterogeneidad puramente FLUCTUANTE, F ~ m^{2/3} por KSW);
h grande es Dyson-McKay (heterogeneidad SISTEMATICA, F ~ sqrt(m)).

Este script mide F EXACTO CERTIFICADO (CP-SAT) sobre la grilla (m, h) y lo compara.
Si la curva se sigue, el Teorema B queda validado cuantitativamente sobre grafos reales.

Direccion del solver: solo valores certificados entran en la comparacion; los timeouts se
reportan como cota inferior y se marcan.

Uso (VM, 16 cores):
  python transicion_heterogeneidad.py --ms 28,36,44,52 --hs 0,0.05,0.1,0.2,0.3 \
         --muestras 3 --ilp-time 300 --presupuesto 3600
"""
import argparse
import json
import math
import os
import random
import time

from exact_F_cpsat import certified_F
from half_degree_set import save


def grafo_tipos(m, h, prng):
    """Modelo por tipos: a_i ~ U[1/2-h, 1/2+h], arista ij con prob (a_i+a_j)/2."""
    a = [0.5 - h + 2 * h * prng.random() for _ in range(m)]
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if prng.random() < (a[i] + a[j]) / 2:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj, a


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ms", default="28,36,44")
    ap.add_argument("--hs", default="0,0.05,0.1,0.2,0.3")
    ap.add_argument("--muestras", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--ilp-time", type=float, default=300.0)
    ap.add_argument("--presupuesto", type=float, default=3600.0)
    ap.add_argument("--out", default="resultados_funsearch/transicion_heterogeneidad.json")
    ap.add_argument("--workers", type=int, default=2,
                    help="hilos de CP-SAT por punto (paraleliza solo)")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    res = []
    print(f"{'m':>4} {'h':>6} {'F':>4} {'cert':>5} {'m^(2/3)':>8} {'sqrt(m/h)':>10} "
          f"{'prediccion':>11} {'F/pred':>7} {'spread':>7}", flush=True)
    for m in [int(x) for x in args.ms.split(",")]:
        for h in [float(x) for x in args.hs.split(",")]:
            for s in range(args.muestras):
                adj, a = grafo_tipos(m, h, prng)
                degs = [adj[v].bit_count() for v in range(m)]
                t0 = time.time()
                F, cert, dg = certified_F(adj, m, None, args.ilp_time, args.presupuesto,
                                          workers=args.workers)
                p23 = m ** (2 / 3)
                psq = math.sqrt(m / h) if h > 0 else float("inf")
                pred = min(p23, psq)
                # el grafo, auto-contenido: bit k del entero = par k-esimo (i<j, row-major)
                cod = 0
                k = 0
                for i in range(m):
                    for j in range(i + 1, m):
                        if (adj[i] >> j) & 1:
                            cod |= 1 << k
                        k += 1
                rec = {"m": m, "h": h, "muestra": s, "F": F, "certificado": bool(cert),
                       "grado_testigo": dg, "grafo_hex": hex(cod),
                       "m23": round(p23, 2),
                       "sqrt_m_sobre_h": None if h == 0 else round(psq, 2),
                       "prediccion": round(pred, 2), "F_sobre_pred": round(F / pred, 3),
                       "spread_grados": max(degs) - min(degs),
                       "segundos": round(time.time() - t0, 1)}
                res.append(rec)
                save(args.out, res)
                print(f"{m:4} {h:6.2f} {F:4} {'si' if cert else 'NO':>5} {p23:8.1f} "
                      f"{(psq if h > 0 else float('inf')):10.1f} {pred:11.1f} "
                      f"{F / pred:7.3f} {max(degs) - min(degs):7}", flush=True)
    print("\nresumen: F/prediccion medio por (m, h)  [solo certificados]", flush=True)
    agg = {}
    for r in res:
        if r["certificado"]:
            agg.setdefault((r["m"], r["h"]), []).append(r["F_sobre_pred"])
    for (m, h), v in sorted(agg.items()):
        print(f"  m={m:3} h={h:.2f}: F/pred = {sum(v) / len(v):.3f}  (n={len(v)})",
              flush=True)
    print("\nlectura: F/pred ~ constante en toda la grilla => la teoria del Teorema B")
    print("describe grafos reales y la transicion sistematico<->fluctuante es la correcta.",
          flush=True)


if __name__ == "__main__":
    main()
