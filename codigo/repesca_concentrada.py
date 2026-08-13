"""Repesca CONCENTRADA: un punto, todos los workers, y log por consulta (d,k).

2026-08-13. Autopsia de la repesca anterior: 4 puntos en paralelo dieron 1,8 threads
efectivos cada uno, --ilp-time quedo en 1e8 (sin tope por consulta) y lb0 en 1, asi que
en 22,5 h de reloj y 40,5 h de CPU por punto NINGUNO paso de la primera consulta dura
y no hubo una sola linea de log. Lo que cambia acá:

  (1) UN punto a la vez con todos los workers -> ~8x el computo sobre la MISMA consulta.
  (2) lb0 = F_previo: va derecho a k = F+1 (la direccion UNSAT, la unica que falta;
      el testigo de F ya existe, por eso F_previo es una cota inferior valida).
  (3) log por consulta: se ve en que (d,k) esta y cuanto tardo cada una.
  (4) PARIDAD (gratis y exacta): un grafo d-regular con d IMPAR tiene una cantidad PAR
      de vertices. Entonces, para d impar, "existe inducido d-regular de tamano >= k"
      con k impar es equivalente a pedir tamano >= k+1. Se refuerza el modelo sin
      perder soluciones.

Uso:  python repesca_concentrada.py resultados_funsearch/transicion_heterogeneidad.json \
          --idx 95 --workers 14 [--ilp-time 0]     (0 = sin tope por consulta)
"""
import argparse
import json
import os
import time

from exact_F_cpsat import at_least
from repesca_certificados import rebuild


def certificar(adj, n, lb0, workers, tlim, log):
    """(F, certificado, grado). Igual que certified_F pero con log y paridad."""
    dmax = max(adj[v].bit_count() for v in range(n))
    lb, dbest = max(1, lb0), 0
    while True:
        k = lb + 1
        mejora = False
        indecisos = []
        orden = sorted(range(dmax + 1), key=lambda d: abs(d - dmax / 3))
        for j, d in enumerate(orden):
            kk = k + 1 if (d % 2 == 1 and k % 2 == 1) else k   # paridad
            t0 = time.time()
            r, S = at_least(adj, n, d, kk, tlim, workers)
            dt = time.time() - t0
            log(f"  [{j+1}/{len(orden)}] d={d} k={kk} -> {r}  {dt:.1f}s")
            if r == "testigo":
                lb, dbest, mejora = len(S), d, True
                log(f"  TESTIGO: |S|={len(S)} d={d}  => lb sube a {lb}")
                break
            if r == "indeciso":
                indecisos.append(d)
        if mejora:
            continue
        if indecisos:
            log(f"  k={k}: quedaron INDECISOS d={indecisos} -> NO se certifica")
        else:
            log(f"  k={k}: infactible en TODOS los d -> F={lb} CERTIFICADO")
        return lb, (not indecisos), dbest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--idx", type=int, required=True)
    ap.add_argument("--workers", type=int, default=14)
    ap.add_argument("--ilp-time", type=float, default=0.0,
                    help="tope por consulta en segundos; 0 = sin tope")
    args = ap.parse_args()
    tlim = args.ilp_time if args.ilp_time > 0 else 1e9

    res = json.load(open(args.json, encoding="utf-8"))
    r = res[args.idx]
    m = r["m"]

    def log(s):
        print(s, flush=True)

    log(f"idx={args.idx} m={m} h={r['h']} s={r['muestra']} F_previo={r['F']} "
        f"workers={args.workers} tope_por_consulta="
        f"{'sin tope' if args.ilp_time <= 0 else f'{args.ilp_time:.0f}s'}")
    adj = rebuild(m, int(r["grafo_hex"], 16))
    dmax = max(a.bit_count() for a in adj)
    log(f"dmax={dmax}  arranca en lb0={r['F']} => primera k={r['F']+1}")
    t0 = time.time()
    F, cert, dg = certificar(adj, m, r["F"], args.workers, tlim, log)
    seg = round(time.time() - t0, 1)
    out = {"idx": args.idx, "m": m, "h": r["h"], "muestra": r["muestra"],
           "F": F, "certificado": bool(cert), "grado_testigo": dg,
           "segundos_extra": seg, "F_previo": r["F"], "modo": "concentrada"}
    dst = os.path.join(os.path.dirname(args.json),
                       f"repesca_punto_{args.idx}.json")
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    log(f"idx={args.idx}: F={F} "
        f"{'CERTIFICADO' if cert else 'sin certificar'} ({seg}s) -> {dst}")


if __name__ == "__main__":
    main()
