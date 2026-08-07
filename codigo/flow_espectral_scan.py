"""Rama 9c: flujo espectral — maximizar x^T (A - tau I) x sobre el simplex, barriendo tau.

Idea. En tau > lambda_max(A) el objetivo es concavo: maximo unico, soporte total. En tau = 0
es Motzkin-Straus: el maximo vive en una clique. Al bajar tau el soporte del maximizador se
achica por BIFURCACIONES discretas (cada tau critico expulsa vertices). El KKT en cada tramo:

    (Ax)_v = lambda + tau * x_v   para v en el soporte

o sea el soporte lleva estructura regular-ponderada con auto-lazo -tau. La leccion del
simplex recortado fue que el tope no fuerza regularidad; aca la pregunta es si los conjuntos
regulares aparecen como soportes (o capas de valores) DEL CAMINO, y en particular si el
redondeo natural es "redondear en la bifurcacion" en vez de en tau = 0.

Metodo: continuacion con warm start (bajar tau en grilla fina, re-ascender desde el x
anterior) + algunos reinicios frios por tau para detectar ramas perdidas. Sin solver, puro
numpy; los maximos locales son el objeto de estudio.

Uso: python flow_espectral_scan.py --ms 28,32,36 --pasos 80
"""
import argparse
import json
import os

import numpy as np

from half_degree_set import save
from refute_half import rebuild
from capped_simplex_scan import proj_capped_simplex


def ascent_simplex(M, x0, iters=600, eta0=0.3):
    x = x0.copy()
    eta = eta0
    val = x @ M @ x
    for _ in range(iters):
        g = 2.0 * (M @ x)
        x2 = proj_capped_simplex(x + eta * g, 1.0)
        v2 = x2 @ M @ x2
        if v2 >= val - 1e-13:
            x, val = x2, v2
        else:
            eta *= 0.5
            if eta < 1e-10:
                break
    return x, val


def analiza(A, x, tau, tol=1e-6):
    sop = np.where(x > tol)[0]
    out = {"tau": round(float(tau), 4), "soporte": len(sop)}
    if len(sop):
        sub = A[np.ix_(sop, sop)]
        degs = sub.sum(1)
        out["G_sop_regular"] = bool(len(sop) > 1 and degs.max() == degs.min())
        out["grado_sop"] = int(degs[0]) if out.get("G_sop_regular") else None
        # capas de valores de x (niveles casi iguales)
        xs = np.sort(x[sop])
        capas = 1 + int((np.diff(xs) > 1e-4).sum())
        out["capas_de_valores"] = capas
    return out, sop


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--ms", default="28,32,36")
    ap.add_argument("--por-m", type=int, default=2)
    ap.add_argument("--pasos", type=int, default=80)
    ap.add_argument("--reinicios", type=int, default=8)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="resultados_funsearch/flow_espectral.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    datos = json.load(open(args.entrada, encoding="utf-8"))
    res = []
    for m in [int(x) for x in args.ms.split(",")]:
        cands = [r for r in datos if r["m"] == m and "upper" in r]
        cands.sort(key=lambda r: r["F"])
        for idx, r in enumerate(cands[:args.por_m]):
            adj = rebuild(m, r["upper"])
            A = np.zeros((m, m))
            for i in range(m):
                for j in range(m):
                    if adj[i] >> j & 1:
                        A[i, j] = 1.0
            lmax = float(np.linalg.eigvalsh(A)[-1])
            print(f"\nm={m} idx={idx}: F_ref={r['F']} lambda_max={lmax:.2f}", flush=True)
            x = np.ones(m) / m
            regs_vistos = set()
            for paso in range(args.pasos, -1, -1):
                tau = lmax * paso / args.pasos
                M = A - tau * np.eye(m)
                x, val = ascent_simplex(M, x)          # warm start del tau anterior
                best_x, best_v = x, val
                for _ in range(args.reinicios):
                    x0 = rng.dirichlet(np.ones(m))
                    xc, vc = ascent_simplex(M, x0)
                    if vc > best_v + 1e-10:
                        best_x, best_v = xc, vc
                x = best_x
                info, sop = analiza(A, x, tau)
                info.update({"m": m, "idx": idx, "F_ref": r["F"],
                             "valor": round(float(best_v), 6)})
                res.append(info)
                if info.get("G_sop_regular") and len(sop) > 2:
                    clave = (len(sop), info["grado_sop"])
                    if clave not in regs_vistos:
                        regs_vistos.add(clave)
                        print(f"  tau={tau:7.3f} soporte={len(sop):3} "
                              f"REGULAR d={info['grado_sop']} capas={info['capas_de_valores']}"
                              f"{'  <== tamano F!' if len(sop) == r['F'] else ''}",
                              flush=True)
                elif paso % 10 == 0:
                    print(f"  tau={tau:7.3f} soporte={info['soporte']:3} "
                          f"capas={info.get('capas_de_valores', 0)}", flush=True)
                save(args.out, res)
            print(f"  regulares vistos en el camino: {sorted(regs_vistos, reverse=True)}",
                  flush=True)
    print("\nlisto", flush=True)


if __name__ == "__main__":
    main()
