"""Repesca de m=64: certificar los F de los puntos densos de boot64 (MAPA §4octies).

Los 12 puntos de la VM (boot64_d{15,28,29,30}_s{1,2,3}.json) son cotas inferiores
(cert=False). El minimo denso F=20 fija el ratio 1.250 de la serie F/m^{2/3}; certificarlo
convierte el piso en valor. Direccion del solver, como siempre: un testigo sube la cota,
INFEASIBLE en todos los grados a k=F+1 certifica F exacto, timeout = indeciso y NO concluye.

Procesa los puntos en orden de F creciente (el minimo primero, que es el que decide).

Uso (VM, 79 workers):
  python certify_boot64.py --dir resultados_funsearch --ds 28,29,30 \
      --ilp-time 1200 --presupuesto 21600 --workers 79
"""
import argparse
import glob
import json
import os
import time

from exact_F_cpsat import certified_F


def rebuild(m, upper):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="resultados_funsearch")
    ap.add_argument("--ds", default="28,29,30",
                    help="valores de d a certificar (denso primero; 15 es el ralo)")
    ap.add_argument("--ilp-time", type=float, default=1200.0)
    ap.add_argument("--presupuesto", type=float, default=21600.0,
                    help="tope de segundos por punto")
    ap.add_argument("--workers", type=int, default=79)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    ds = {int(x) for x in args.ds.split(",")}
    out = args.out or os.path.join(args.dir, "certify_boot64.json")

    puntos = []
    for path in sorted(glob.glob(os.path.join(args.dir, "boot64_d*_s*.json"))):
        r = json.load(open(path, encoding="utf-8"))
        if r["d"] in ds and "upper" in r:
            r["_archivo"] = os.path.basename(path)
            puntos.append(r)
    if not puntos:
        print("sin puntos que certificar")
        return 1
    puntos.sort(key=lambda r: (r["F"], r["d"]))
    print(f"{len(puntos)} puntos, F previos {[p['F'] for p in puntos]}", flush=True)

    res = []
    for p in puntos:
        m = p["m"]
        adj = rebuild(m, p["upper"])
        degs = sorted(adj[v].bit_count() for v in range(m))
        assert degs[-1] - degs[0] <= 1, f"{p['_archivo']}: spread > 1"
        t0 = time.time()
        F, cert, d_test = certified_F(adj, m, None, args.ilp_time,
                                      args.presupuesto, lb0=p["F"],
                                      workers=args.workers)
        rec = {"archivo": p["_archivo"], "m": m, "d": p["d"], "F_previo": p["F"],
               "F": F, "certificado": bool(cert), "grado_testigo": d_test,
               "F_sobre_m23": round(F / m ** (2 / 3), 3),
               "segundos": round(time.time() - t0, 1)}
        res.append(rec)
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(res, fh, indent=1)
        estado = "CERTIFICADO" if cert else "sin certificar (cota inferior)"
        print(f"  {p['_archivo']}: F {p['F']} -> {F}  {estado}  "
              f"ratio {rec['F_sobre_m23']}  [{rec['segundos']}s]", flush=True)
    ciertos = [r for r in res if r["certificado"]]
    if ciertos:
        print(f"minimo denso certificado: {min(r['F'] for r in ciertos)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
