"""Resumen del test adversarial de la dicotomia: tabla por m (A-2/A-3), desde
adv_dicotomia/base_m*.txt y adv_dicotomia/<ver>/*_best.json.
Uso: python vara_adv_resumen.py [v3]
"""
import glob
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(AQUI, "resultados_funsearch", "adv_dicotomia")


def leer_base(m):
    d = {}
    for l in open(os.path.join(D, f"base_m{m}.txt")):
        k, v = l.strip().split("=", 1)
        d[k] = v
    tl = [float(x) for x in d["tasa_lam_oos"].split(",")]
    ta = [float(x) for x in d["tasa_agg_oos"].split(",")]
    return {"hom": int(float(d["hom_med"])), "sum_nF": float(d["sum_nF_med"]),
            "tl_min": min(tl), "tl_med": sorted(tl)[len(tl) // 2], "tl_max": max(tl),
            "ta_med": sorted(ta)[len(ta) // 2]}


def main():
    ver = sys.argv[1] if len(sys.argv) > 1 else "v3"
    print(f"== test adversarial de la dicotomia, {ver}: tasa_lam OUT-OF-SAMPLE del estado FINAL (k=6, w=2)\n")
    print(f"{'m':>3} {'corrida':>14} {'paso':>5} {'hom':>4} {'sum_nF':>7} {'tasa_lam':>9} {'tasa_agg':>9} {'piso':>6} {'gain':>7}  | gnp: min/med/max")
    for m in (28, 32, 40, 48):
        try:
            b = leer_base(m)
        except FileNotFoundError:
            continue
        files = sorted(glob.glob(os.path.join(D, ver, f"*_m{m}_s*_best.json")))
        if not files:
            continue
        print(f"{m:>3} {'gnp (20)':>14} {'':>5} {b['hom']:>4} {int(b['sum_nF']):>7} {b['tl_med']:>9.4f} {b['ta_med']:>9.4f} {'':>6} {'':>7}  | {b['tl_min']:.3f}/{b['tl_med']:.3f}/{b['tl_max']:.3f}")
        for f in files:
            j = json.load(open(f))
            nombre = os.path.basename(f).replace("_best.json", "")
            o = j["final_oos"]
            gain = o["tasa_lam"] - b["tl_max"]
            marca = "  <== gain>=0,05" if gain >= 0.05 and nombre.startswith(("adv", "cayley")) else ""
            print(f"{m:>3} {nombre:>14} {j['paso']:>5} {j['final_stats']['hom']:>4} {o['sum_nF']:>7} {o['tasa_lam']:>9.4f} {o['tasa_agg']:>9.4f} {o['piso']:>6.3f} {gain:>+7.3f}{marca}")
        print()


if __name__ == "__main__":
    main()
