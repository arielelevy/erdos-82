"""Lado Python del benchmark Python vs Julia sobre el nucleo de k-swaps.

Metrica: PARES (T_out, T_in) evaluados por segundo, sobre entradas identicas
(mismo host, mismo S, mismo k, ambos EXHAUSTIVOS). Es la unica comparacion
apples-to-apples: mismo trabajo, mismo resultado (ya validado, 0 mismatch).

Se fuerza tope_pares alto para que Python no submuestree.
"""
import json
import time
from math import comb

import medir_kswaps as MK

PUNTOS = [  # (host_i, y, k)
    (0, 10, 1), (0, 10, 2), (0, 10, 3),
    (3, 10, 3), (3, 8, 3),
    (4, 10, 3), (4, 6, 3),
]


def main():
    d = json.load(open("resultados_funsearch/kswaps_inputs.json"))
    hosts = [(h["nombre"], h["m"], [int(a) for a in h["adj"]]) for h in d["hosts"]]
    # primera muestra de S de cada punto, para que Julia use exactamente la misma
    Sde = {}
    for p in d["puntos"]:
        Sde[(p["host_i"], p["y"], p["k"])] = p["S"][0]

    print(f"{'host':14s} {'y':>3s} {'k':>2s} {'pares':>12s} "
          f"{'obs':>10s} {'seg':>9s} {'pares/s':>12s}")
    filas = []
    for hi, y, k in PUNTOS:
        nombre, m, adj = hosts[hi]
        S = Sde[(hi, y, k)]
        pares = comb(y, k) * comb(m - y, k)
        t0 = time.perf_counter()
        obs = MK.contar_kswaps(adj, m, S, k, None, tope_pares=10 ** 9)
        dt = time.perf_counter() - t0
        print(f"{nombre:14s} {y:3d} {k:2d} {pares:12d} {obs:10.0f} "
              f"{dt:9.3f} {pares/dt:12.0f}")
        filas.append({"host_i": hi, "nombre": nombre, "m": m, "y": y, "k": k,
                      "S": S, "pares": pares, "obs": obs, "seg": dt,
                      "pares_s": pares / dt})

    # --- Bench B: throughput del greedy (candidatos evaluados / segundo) ---
    # Python evalua muestras=4000 movimientos por paso; medimos su ritmo real.
    import random
    print(f"\n{'host':14s} {'y':>3s} {'k':>2s} {'evals':>10s} {'seg':>9s} "
          f"{'evals/s':>12s}")
    greedy = []
    for hi, y, k in ((3, 10, 1), (3, 10, 3), (3, 10, 4)):
        nombre, m, adj = hosts[hi]
        rng = random.Random(82)
        MUES, TOPE = 4000, 40
        t0 = time.perf_counter()
        ev = 0
        for _ in range(3):
            # instrumentamos contando pasos: greedy_k no lo expone, lo recalculamos
            e, pasos = MK.greedy_k(adj, m, y, k, rng, tope_pasos=TOPE,
                                   muestras=MUES)
            ev += max(pasos, 1) * MUES
        dt = time.perf_counter() - t0
        print(f"{nombre:14s} {y:3d} {k:2d} {ev:10d} {dt:9.3f} {ev/dt:12.0f}")
        greedy.append({"host_i": hi, "y": y, "k": k, "evals": ev, "seg": dt})

    with open("resultados_funsearch/bench_kswaps_py.json", "w") as f:
        json.dump({"conteo": filas, "greedy": greedy}, f, indent=1)
    with open("resultados_funsearch/bench_kswaps_py.txt", "w") as f:
        for r in filas:
            f.write("B {} {} {} {} {} {!r} {}\n".format(
                r["host_i"], r["y"], r["k"], r["pares"], int(r["obs"]),
                r["seg"], ",".join(str(v) for v in r["S"])))
        for r in greedy:
            f.write("G {} {} {} {} {!r}\n".format(
                r["host_i"], r["y"], r["k"], r["evals"], r["seg"]))

    tot_p = sum(f["pares"] for f in filas)
    tot_s = sum(f["seg"] for f in filas)
    print(f"\nTOTAL python conteo: {tot_p} pares en {tot_s:.3f} s "
          f"=> {tot_p/tot_s:.0f} pares/s")


if __name__ == "__main__":
    main()
