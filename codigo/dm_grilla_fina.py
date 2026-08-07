"""Grilla FINA de confirmacion del peor-mu: el numero que va al paper.

Diferencias contra la exploracion (dm_peor_mu):
  * grilla de lambda mas densa (nl = 21), bins mas finos (nb = 41);
  * mas arranques (10) y rondas (12) por punto — confianza de minimo global;
  * chequeo de CONVERGENCIA de discretizacion en el punto binding: c*_min con
    nb = 25, 33, 41 debe estabilizarse (es la evidencia empirica para el argumento
    Lipschitz + discretizacion de la version rigurosa).

Corre con gurobipy (LP de transporte + QP NonConvex); la licencia pip alcanza
(<= 41 variables por QP). Pensado para la VM con los 16 cores libres.

Uso: python dm_grilla_fina.py --alphas 0.05,0.08,0.10,0.12 --nl 21 --nb 41
"""
import argparse
import json
import math
import os

import numpy as np

from dm_peor_mu import c_star_min


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alphas", default="0.05,0.08,0.10,0.12")
    ap.add_argument("--nl", type=int, default=21)
    ap.add_argument("--nb", type=int, default=41)
    ap.add_argument("--arranques", type=int, default=10)
    ap.add_argument("--rondas", type=int, default=12)
    ap.add_argument("--out", default="resultados_funsearch/dm_grilla_fina.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    res = {"puntos": [], "convergencia": [], "final": None}
    print(f"{'alpha':>6} {'lambda':>7} {'c*_min':>8} {'factor_k':>9}", flush=True)
    resultados = {}
    binding = {}
    for alpha in [float(a) for a in args.alphas.split(",")]:
        fac_max, l_bind = 0.0, None
        for l in np.linspace(alpha, 1 - alpha, args.nl):
            l = float(l)
            c = c_star_min(alpha, l, nb=args.nb, rondas=args.rondas,
                           arranques=args.arranques)
            fac = math.sqrt(2.0 / ((1 - 2 * alpha) ** 2 * c * l * (1 - l)))
            if fac > fac_max:
                fac_max, l_bind = fac, l
            res["puntos"].append({"alpha": alpha, "lambda": round(l, 4),
                                  "c_star": round(c, 5), "factor": round(fac, 5)})
            print(f"{alpha:6.3f} {l:7.3f} {c:8.4f} {fac:9.4f}", flush=True)
            with open(args.out + ".tmp", "w") as fh:
                json.dump(res, fh, indent=1)
            os.replace(args.out + ".tmp", args.out)
        A = math.sqrt(math.e * fac_max)
        resultados[alpha] = A
        binding[alpha] = l_bind
        print(f"  alpha={alpha:.3f}:  binding lambda={l_bind:.3f}  A = {A:.4f}", flush=True)
    a_opt = min(resultados, key=lambda a: resultados[a])
    print(f"\nOPTIMO: alpha={a_opt}  A = {resultados[a_opt]:.4f}  "
          f"(binding lambda={binding[a_opt]:.3f})", flush=True)
    # convergencia de discretizacion en el punto binding del optimo
    print("\nconvergencia de discretizacion en el binding:", flush=True)
    for nb in (25, 33, 41):
        c = c_star_min(a_opt, binding[a_opt], nb=nb, rondas=args.rondas,
                       arranques=args.arranques)
        fac = math.sqrt(2.0 / ((1 - 2 * a_opt) ** 2 * c * binding[a_opt]
                               * (1 - binding[a_opt])))
        A = math.sqrt(math.e * fac)
        res["convergencia"].append({"nb": nb, "c_star": round(c, 5), "A": round(A, 5)})
        print(f"  nb={nb:3}: c*={c:.5f}  A={A:.5f}", flush=True)
    res["final"] = {"alpha_opt": a_opt, "A": round(resultados[a_opt], 5),
                    "lambda_binding": round(binding[a_opt], 4), "DM": 4.2557}
    with open(args.out + ".tmp", "w") as fh:
        json.dump(res, fh, indent=1)
    os.replace(args.out + ".tmp", args.out)
    print(f"\nA FINAL (numerico, pendiente rigorizacion) = {resultados[a_opt]:.4f} "
          f"contra 4.2557 de DM", flush=True)


if __name__ == "__main__":
    main()
