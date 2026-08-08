"""Repesca de los puntos NO certificados de la grilla de transicion.

Corre SOLO despues de que termine transicion_heterogeneidad.py (ese proceso
reescribe el JSON entero en cada guardado y pisaria lo que se escriba aca).

Relee cada registro con certificado=false, reconstruye el grafo desde grafo_hex
(bit k = par k-esimo i<j row-major) y vuelve a decidir F con mas presupuesto.
Actualiza F, certificado, grado_testigo, F_sobre_pred y segundos en el lugar,
con guardado incremental despues de cada punto.

Uso (segundo plano, con log):
  python repesca_certificados.py resultados_funsearch/transicion_heterogeneidad.json \
      --ilp-time 600 --presupuesto 3600 --workers 14
"""
import argparse
import json
import time

from exact_F_cpsat import certified_F
from half_degree_set import save


def rebuild(m, cod):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--ilp-time", type=float, default=600.0)
    ap.add_argument("--presupuesto", type=float, default=3600.0)
    ap.add_argument("--workers", type=int, default=14)
    args = ap.parse_args()
    res = json.load(open(args.json, encoding="utf-8"))
    pend = [i for i, r in enumerate(res) if not r["certificado"]]
    print(f"{len(pend)} puntos sin certificar de {len(res)}", flush=True)
    for i in pend:
        r = res[i]
        m = r["m"]
        adj = rebuild(m, int(r["grafo_hex"], 16))
        t0 = time.time()
        F, cert, dg = certified_F(adj, m, None, args.ilp_time, args.presupuesto,
                                  workers=args.workers)
        seg = round(time.time() - t0, 1)
        if F < r["F"]:
            # la corrida anterior ya habia probado F >= r["F"]: no retroceder
            print(f"  m={m} h={r['h']} s={r['muestra']}: F={F} < previo {r['F']}, "
                  f"se conserva el previo como cota; cert=False", flush=True)
            r["segundos"] = r["segundos"] + seg
            save(args.json, res)
            continue
        r["F"], r["certificado"], r["grado_testigo"] = F, bool(cert), dg
        r["F_sobre_pred"] = round(F / r["prediccion"], 3)
        r["segundos"] = r["segundos"] + seg
        save(args.json, res)
        print(f"  m={m} h={r['h']} s={r['muestra']}: F={F} "
              f"{'CERTIFICADO' if cert else 'sigue sin certificar'} ({seg}s)",
              flush=True)
    tot = sum(1 for r in res if r["certificado"])
    print(f"\ncertificados: {tot}/{len(res)}", flush=True)


if __name__ == "__main__":
    main()
