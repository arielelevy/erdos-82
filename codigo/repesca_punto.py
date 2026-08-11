"""Certifica UN punto de la grilla, con salida a sidecar (paralelizable).

repesca_certificados.py reescribe el JSON entero despues de cada punto, asi que varios
procesos sobre el mismo archivo se pisan. Este toma un indice y escribe SOLO
    resultados_funsearch/repesca_punto_<idx>.json
que despues se mergea con merge_repesca.py. Asi se pueden correr los puntos pendientes en
paralelo mientras el proceso serial sigue con el suyo.

Uso (segundo plano, con log):
  python repesca_punto.py resultados_funsearch/transicion_heterogeneidad.json --idx 96 \
      --workers 3
"""
import argparse
import json
import os
import time

from exact_F_cpsat import certified_F
from repesca_certificados import rebuild


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--idx", type=int, required=True)
    ap.add_argument("--ilp-time", type=float, default=1e8)
    ap.add_argument("--presupuesto", type=float, default=1e8)
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()
    res = json.load(open(args.json, encoding="utf-8"))
    r = res[args.idx]
    m = r["m"]
    print(f"idx={args.idx} m={m} h={r['h']} s={r['muestra']} F_previo={r['F']} "
          f"cert_previo={r['certificado']} workers={args.workers}", flush=True)
    adj = rebuild(m, int(r["grafo_hex"], 16))
    t0 = time.time()
    F, cert, dg = certified_F(adj, m, None, args.ilp_time, args.presupuesto,
                              workers=args.workers)
    seg = round(time.time() - t0, 1)
    out = {"idx": args.idx, "m": m, "h": r["h"], "muestra": r["muestra"],
           "F": F, "certificado": bool(cert), "grado_testigo": dg,
           "segundos_extra": seg, "F_previo": r["F"]}
    dst = os.path.join(os.path.dirname(args.json),
                       f"repesca_punto_{args.idx}.json")
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(f"idx={args.idx}: F={F} {'CERTIFICADO' if cert else 'sin certificar'} "
          f"({seg}s) -> {dst}", flush=True)


if __name__ == "__main__":
    main()
