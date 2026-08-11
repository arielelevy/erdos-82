"""Mergea los sidecars de repesca_punto.py al JSON de la grilla.

repesca_punto.py escribe resultados_funsearch/repesca_punto_<idx>.json por punto, para
poder correrlos en paralelo sin que se pisen. Este los aplica al JSON principal.

REGLA (la misma que repesca_certificados.py): nunca retroceder. Si el sidecar trae F menor
que el F ya registrado, se conserva el previo y NO se marca certificado.

Uso:
  python merge_repesca.py resultados_funsearch/transicion_heterogeneidad.json [--aplicar]
Sin --aplicar solo muestra que haria.
"""
import argparse
import glob
import json
import os

from half_degree_set import save


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("json")
    ap.add_argument("--aplicar", action="store_true")
    args = ap.parse_args()
    res = json.load(open(args.json, encoding="utf-8"))
    d = os.path.dirname(args.json)
    cambios = 0
    for f in sorted(glob.glob(os.path.join(d, "repesca_punto_*.json"))):
        s = json.load(open(f, encoding="utf-8"))
        i = s["idx"]
        r = res[i]
        if r["certificado"]:
            print(f"  idx={i}: ya certificado en el JSON, sidecar ignorado")
            continue
        if s["F"] < r["F"]:
            print(f"  idx={i}: sidecar F={s['F']} < previo {r['F']} -> se conserva previo")
            continue
        print(f"  idx={i}: F {r['F']} -> {s['F']}  cert {r['certificado']} -> "
              f"{s['certificado']}  (+{s['segundos_extra']}s)")
        if args.aplicar:
            r["F"] = s["F"]
            r["certificado"] = s["certificado"]
            r["grado_testigo"] = s["grado_testigo"]
            r["F_sobre_pred"] = round(s["F"] / r["prediccion"], 3)
            r["segundos"] = r["segundos"] + s["segundos_extra"]
            cambios += 1
    if args.aplicar and cambios:
        save(args.json, res)
    tot = sum(1 for r in res if r["certificado"])
    print(f"certificados: {tot}/{len(res)}" + ("" if args.aplicar else "  (simulacion)"))


if __name__ == "__main__":
    main()
