"""Como SON los conjuntos regulares maximos en grafos de spread 1?

Sabemos que F ~ 1.4 m^{2/3} ahi, pero nunca miramos la estructura de los testigos. Si
tienen patron (grado del testigo, relacion con los grados del host, bloques, vecindades
comunes), eso dicta la forma de la demostracion de T1 — y sugiere el algoritmo.

Mide, por cada testigo optimo:
  * d' = grado del regular inducido, y su razon d'/d contra el grado del host;
  * |S|/m y |S|/m^{2/3};
  * como se reparte S entre las dos clases de grado del host (d y d+1);
  * densidad interna de S contra la del host;
  * distancia de Hamming media entre vecindades DENTRO de S vs en el host;
  * si S es "localmente greedy": cuantos vertices de fuera podrian agregarse sin romper.

Uso: python anatomia_testigos.py --ms 24,28,32 --por-m 3
"""
import argparse
import json
import math
import os
import random

from exact_F_cpsat import at_least, certified_F
from refute_half import rebuild


def analiza(adj, m, S, d_reg):
    mask = 0
    for v in S:
        mask |= 1 << v
    degs = [adj[v].bit_count() for v in range(m)]
    d0 = min(degs)
    en_baja = sum(1 for v in S if degs[v] == d0)
    # distancia de Hamming media entre vecindades
    def dist(u, v):
        return (adj[u] ^ adj[v]).bit_count()
    pares_S = [(S[i], S[j]) for i in range(len(S)) for j in range(i + 1, len(S))]
    dS = sum(dist(u, v) for u, v in pares_S) / max(len(pares_S), 1)
    otros = random.sample(range(m), min(m, 12))
    pares_G = [(otros[i], otros[j]) for i in range(len(otros))
               for j in range(i + 1, len(otros))]
    dG = sum(dist(u, v) for u, v in pares_G) / max(len(pares_G), 1)
    e_int = sum((adj[v] & mask).bit_count() for v in S) // 2
    dens_S = 2 * e_int / (len(S) * (len(S) - 1)) if len(S) > 1 else 0
    dens_G = sum(degs) / (m * (m - 1))
    # cuantos de afuera tienen exactamente d_reg vecinos en S (candidatos a extender)
    cand = sum(1 for v in range(m) if not (mask >> v & 1)
               and (adj[v] & mask).bit_count() == d_reg)
    return {"S": len(S), "d_reg": d_reg, "d_host": d0,
            "razon_grados": round(d_reg / d0, 3) if d0 else None,
            "S_sobre_m": round(len(S) / m, 3),
            "S_sobre_m23": round(len(S) / m ** (2 / 3), 3),
            "frac_clase_baja": round(en_baja / len(S), 3),
            "dist_media_en_S": round(dS, 1), "dist_media_host": round(dG, 1),
            "densidad_S": round(dens_S, 3), "densidad_host": round(dens_G, 3),
            "candidatos_a_extender": cand}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--ms", default="24,28,32")
    ap.add_argument("--por-m", type=int, default=3)
    ap.add_argument("--time", type=float, default=60.0)
    ap.add_argument("--out", default="resultados_funsearch/anatomia_testigos.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    datos = json.load(open(args.entrada, encoding="utf-8"))
    res = []
    print(f"{'m':>3} {'F':>3} {'d_host':>7} {'d_reg':>6} {'d_reg/d':>8} {'S/m^2/3':>8} "
          f"{'%clase baja':>11} {'dist en S':>10} {'dist host':>10} {'ext':>4}",
          flush=True)
    for m in [int(x) for x in args.ms.split(",")]:
        cands = [r for r in datos if r["m"] == m and r.get("certificado") and "upper" in r]
        cands.sort(key=lambda r: r["F"])
        for r in cands[:args.por_m]:
            adj = rebuild(m, r["upper"])
            F, cert, dg = certified_F(adj, m, None, args.time, 600.0)
            if not cert:
                continue
            # recuperar el testigo de tamano F con grado dg
            estado, S = at_least(adj, m, dg, F, args.time)
            if estado != "testigo":
                continue
            a = analiza(adj, m, S, dg)
            a["m"] = m
            res.append(a)
            with open(args.out, "w", encoding="utf-8") as fh:
                json.dump(res, fh, indent=1)
            print(f"{m:3} {F:3} {a['d_host']:7} {a['d_reg']:6} "
                  f"{str(a['razon_grados']):>8} {a['S_sobre_m23']:8.2f} "
                  f"{a['frac_clase_baja']:11.2f} {a['dist_media_en_S']:10.1f} "
                  f"{a['dist_media_host']:10.1f} {a['candidatos_a_extender']:4}",
                  flush=True)
    if res:
        print("\nresumen:", flush=True)
        rz = [x["razon_grados"] for x in res if x["razon_grados"]]
        print(f"  d_reg/d_host: media {sum(rz) / len(rz):.3f}  "
              f"rango [{min(rz):.2f}, {max(rz):.2f}]", flush=True)
        fr = [x["frac_clase_baja"] for x in res]
        print(f"  fraccion de S en la clase de grado bajo: media {sum(fr) / len(fr):.3f}",
              flush=True)
        ds = [x["dist_media_en_S"] / x["dist_media_host"] for x in res
              if x["dist_media_host"]]
        print(f"  dist(S)/dist(host): media {sum(ds) / len(ds):.3f}  "
              f"(<1 => las vecindades DENTRO del testigo son mas parecidas)", flush=True)


if __name__ == "__main__":
    main()
