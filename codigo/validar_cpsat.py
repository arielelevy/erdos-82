"""Validacion de exact_F_cpsat contra los F certificados guardados, indice por indice.

Protocolo identico al de validar_gurobi: recomputar certified_F con el backend nuevo sobre
instancias cuyo F exacto ya esta certificado, y exigir coincidencia EXACTA de valor y de
bandera de certificado. Cualquier discrepancia invalida el backend. Solo despues de 10/10
se usa en corridas reales.

Uso: python validar_cpsat.py --cuantas 10
"""
import argparse
import json
import time

from exact_F_cpsat import certified_F
from refute_half import rebuild


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--cuantas", type=int, default=10)
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--presupuesto", type=float, default=1800.0)
    args = ap.parse_args()
    datos = json.load(open(args.entrada, encoding="utf-8"))
    cands = [r for r in datos if r.get("certificado") and "upper" in r]
    # variedad: ordenar por (m, F) e ir salteando para cubrir tamanos y regimenes
    cands.sort(key=lambda r: (r["m"], r["F"]))
    paso = max(1, len(cands) // args.cuantas)
    sel = cands[::paso][:args.cuantas]
    fallas = 0
    for i, r in enumerate(sel):
        adj = rebuild(r["m"], r["upper"])
        t0 = time.time()
        F, cert, dg = certified_F(adj, r["m"], None, args.time, args.presupuesto)
        dt = time.time() - t0
        ok = (F == r["F"]) and cert
        if not ok:
            fallas += 1
        print(f"{i:2}: m={r['m']:3} F_guardado={r['F']:3} F_cpsat={F:3} "
              f"cert={'si' if cert else 'NO'}  [{dt:6.1f}s]  "
              f"{'OK' if ok else '*** DISCREPANCIA ***'}", flush=True)
    print(f"\n{len(sel) - fallas}/{len(sel)} coinciden. "
          f"{'VALIDADO' if fallas == 0 else 'NO USAR: revisar'}", flush=True)


if __name__ == "__main__":
    main()
