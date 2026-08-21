"""Minimizacion ADVERSARIAL de F sobre grafos de spread 1: la serie 1.4 m^{2/3} es real?

La pregunta (nota_reduccion_retencion §3-4). Todas nuestras mediciones de spread 1 se
hicieron sobre grafos ALEATORIOS de la clase (Havel-Hakimi + intercambios). Si el minimo
verdadero de la clase sigue ~1.4 m^{2/3}, la serie es real; si un adversario encuentra
grafos de spread 1 con F ~ c*sqrt(m), el ultimo escalon de la escalera cuesta sqrt(m) y
la ruta queda pegada al techo de Dyson-McKay.

Metodo: recocido sobre el espacio de grafos con secuencia de grados fija (dobles
intercambios: quitar (a,b),(c,d), poner (a,d),(c,b) — preserva TODOS los grados, luego
nunca sale de la clase spread 1), con fitness = F EXACTO CERTIFICADO (CP-SAT).

Direccion del solver: solo se acepta un movimiento si el F del candidato esta
certificado; un timeout descarta el movimiento (no se lee como F chico, que seria el
error clasico de direccion en minimizacion).

Uso: python adversarial_spread1.py --m 28 --pasos 400 --ilp-time 20
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np

from exact_F_cpsat import certified_F
from half_degree_set import save
from scale_separation import havel_hakimi


def aristas(adj, m):
    return [(i, j) for i in range(m) for j in range(i + 1, m) if adj[i] >> j & 1]


def doble_intercambio(adj, m, rng, intentos=60):
    """Un doble intercambio aleatorio que preserva todos los grados. Devuelve adj nuevo."""
    E = aristas(adj, m)
    for _ in range(intentos):
        (a, b), (c, d) = rng.sample(E, 2)
        if len({a, b, c, d}) < 4:
            continue
        # quitar (a,b),(c,d) y poner (a,d),(c,b) si no existen
        if (adj[a] >> d & 1) or (adj[c] >> b & 1):
            continue
        nuevo = list(adj)
        nuevo[a] &= ~(1 << b); nuevo[b] &= ~(1 << a)
        nuevo[c] &= ~(1 << d); nuevo[d] &= ~(1 << c)
        nuevo[a] |= 1 << d; nuevo[d] |= 1 << a
        nuevo[c] |= 1 << b; nuevo[b] |= 1 << c
        return nuevo
    return None


def grafo_inicial(m, d, rng):
    for b in list(rng.permutation(m + 1)):
        b = int(b)
        if b in (0, m) or (m * d + b) % 2:
            continue
        adj = havel_hakimi([d + 1] * b + [d] * (m - b), m, rng)
        if adj is not None:
            return adj
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=28)
    ap.add_argument("--d", type=int, default=None, help="por defecto el denso: (m-3)//2")
    ap.add_argument("--pasos", type=int, default=400)
    ap.add_argument("--ilp-time", type=float, default=20.0)
    ap.add_argument("--T0", type=float, default=1.2)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    m = args.m
    d = args.d if args.d is not None else max(2, (m - 3) // 2)
    out = args.out or f"resultados_funsearch/adversarial_spread1_m{m}_d{d}.json"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    prng = random.Random(args.seed)

    adj = grafo_inicial(m, d, rng)
    if adj is None:
        print(f"no se pudo generar spread 1 con m={m}, d={d}")
        return
    F, cert, dg = certified_F(adj, m, None, args.ilp_time, 600.0)
    if not cert:
        print(f"el inicial no certifico en {args.ilp_time}s: subir --ilp-time")
        return
    ref23, refsq = 1.4 * m ** (2 / 3), math.sqrt(m)
    print(f"m={m} d={d}: F inicial (aleatorio) = {F}   "
          f"1.4m^(2/3)={ref23:.1f}  sqrt(m)={refsq:.1f}  2log2(m)={2 * math.log2(m):.1f}",
          flush=True)

    mejor, mejor_adj = F, list(adj)
    hist = []
    aceptados = descartados = 0
    t0 = time.time()
    for paso in range(args.pasos):
        T = args.T0 * (1 - paso / args.pasos) + 0.05
        cand = doble_intercambio(adj, m, prng)
        if cand is None:
            continue
        Fc, certc, _ = certified_F(cand, m, None, args.ilp_time, 300.0)
        if not certc:
            descartados += 1          # timeout NUNCA se lee como F chico
            continue
        delta = Fc - F
        if delta <= 0 or prng.random() < math.exp(-delta / max(T, 1e-9)):
            adj, F = cand, Fc
            aceptados += 1
            if F < mejor:
                mejor, mejor_adj = F, list(adj)
                # verificacion a mano del grado: sigue siendo spread 1?
                degs = sorted(x.bit_count() for x in adj)
                assert degs[-1] - degs[0] <= 1, "salio de la clase spread 1"
                print(f"  paso {paso:4}: NUEVO MINIMO F={mejor}  "
                      f"(F/m^(2/3)={mejor / m ** (2 / 3):.2f}  F/sqrt(m)={mejor / refsq:.2f})",
                      flush=True)
        hist.append({"paso": paso, "F": F, "mejor": mejor})
        if paso % 25 == 0:
            save(out, {"m": m, "d": d, "F_inicial_aleatorio": None, "mejor": mejor,
                       "pasos": paso + 1, "aceptados": aceptados,
                       "descartados_timeout": descartados,
                       "ratio_23": round(mejor / m ** (2 / 3), 3),
                       "ratio_sqrt": round(mejor / refsq, 3),
                       "upper": [1 if mejor_adj[i] >> j & 1 else 0
                                 for i in range(m) for j in range(i + 1, m)],
                       "segundos": round(time.time() - t0, 1), "hist": hist[-50:]})
    save(out, {"m": m, "d": d, "mejor": mejor, "pasos": args.pasos,
               "aceptados": aceptados, "descartados_timeout": descartados,
               "ratio_23": round(mejor / m ** (2 / 3), 3),
               "ratio_sqrt": round(mejor / refsq, 3),
               "upper": [1 if mejor_adj[i] >> j & 1 else 0
                         for i in range(m) for j in range(i + 1, m)],
               "segundos": round(time.time() - t0, 1), "hist": hist[-50:]})
    print(f"\nFINAL m={m} d={d}: min F adversarial = {mejor}  "
          f"F/m^(2/3) = {mejor / m ** (2 / 3):.3f}  F/sqrt(m) = {mejor / refsq:.3f}  "
          f"[{aceptados} aceptados, {descartados} descartados por timeout]", flush=True)


if __name__ == "__main__":
    main()
