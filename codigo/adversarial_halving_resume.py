"""Continua el recocido de adversarial_halving desde el mejor grafo guardado en el JSON.
Uso: python adversarial_halving_resume.py --m 36 --pasos 400 --T0 0.03"""
import argparse
import json
import math
import random
import time

from adversarial_halving import retencion_halving, voltear, save


def cargar(path, m):
    d = json.load(open(path))
    assert d["m"] == m
    upper = d["upper"]
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj, d["mejor_retencion_halving"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=36)
    ap.add_argument("--pasos", type=int, default=400)
    ap.add_argument("--ilp-time", type=float, default=30.0)
    ap.add_argument("--T0", type=float, default=0.03)
    ap.add_argument("--seed", type=int, default=99)
    ap.add_argument("--prev-pasos", default="?", help="pasos de la corrida previa (para procedencia verificable)")
    args = ap.parse_args()
    m = args.m
    path = f"resultados_funsearch/adversarial_halving_m{m}.json"
    prng = random.Random(args.seed)

    adj, mejor_previo = cargar(path, m)
    cur, s0, obj, cert = retencion_halving(adj, m, args.ilp_time)
    assert cert
    print(f"m={m}: RESUME desde retencion = {cur:.4f} (json decia {mejor_previo})  "
          f"[spread {s0} -> <= {obj}]", flush=True)
    mejor, mejor_adj, mejor_info = cur, list(adj), (s0, obj)
    aceptados = descartados = 0
    t0 = time.time()
    for paso in range(args.pasos):
        T = args.T0 * (1 - paso / args.pasos) + 0.003
        cand = voltear(adj, m, prng)
        val, s0c, objc, certc = retencion_halving(cand, m, args.ilp_time)
        if not certc:
            descartados += 1
            continue
        delta = val - cur
        if delta <= 0 or prng.random() < math.exp(-delta / max(T, 1e-9)):
            adj, cur = cand, val
            aceptados += 1
            if cur < mejor:
                mejor, mejor_adj, mejor_info = cur, list(adj), (s0c, objc)
                marca = "   <-- POR DEBAJO DE 0.5" if mejor < 0.5 else ""
                print(f"  paso {paso:4}: NUEVA MINIMA = {mejor:.4f} "
                      f"[spread {s0c} -> {objc}]{marca}", flush=True)
        if paso % 20 == 0:
            save(path, {"m": m, "mejor_retencion_halving": round(mejor, 4),
                        "spread_origen": mejor_info[0], "objetivo": mejor_info[1],
                        "pasos": f"{args.prev_pasos}+{paso + 1} (resume)", "aceptados": aceptados,
                        "descartados_timeout": descartados,
                        "upper": [1 if mejor_adj[i] >> j & 1 else 0
                                  for i in range(m) for j in range(i + 1, m)],
                        "segundos": round(time.time() - t0, 1)})
    save(path, {"m": m, "mejor_retencion_halving": round(mejor, 4),
                "spread_origen": mejor_info[0], "objetivo": mejor_info[1],
                "pasos": f"{args.prev_pasos}+{args.pasos} (resume)", "aceptados": aceptados,
                "descartados_timeout": descartados,
                "upper": [1 if mejor_adj[i] >> j & 1 else 0
                          for i in range(m) for j in range(i + 1, m)],
                "segundos": round(time.time() - t0, 1)})
    print(f"\nFINAL RESUME m={m}: retencion adversarial = {mejor:.4f}  "
          f"(umbral 0.5; pred. mecanismo 0.707; techo cond. 0.841)", flush=True)


if __name__ == "__main__":
    main()
