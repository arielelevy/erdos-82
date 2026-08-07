"""Rama 9b: Motzkin-Straus sobre el simplex RECORTADO, Delta ∩ {x <= 1/k}.

Por que. Toda la dificultad de la Rama 9 es que los maximos de MS tienen soporte chico
(cliques) y los KKT de soporte grande son sillas que nadie garantiza alcanzar. El tope
x <= 1/k fuerza soporte >= k POR CONSTRUCCION, y el KKT parte el soporte en dos capas:

    vertices en el techo (x_v = 1/k):        (Ax)_v >= lambda
    vertices libres (0 < x_v < 1/k):         (Ax)_v = lambda   exacto

La capa libre es un conjunto fraccionariamente regular RELATIVO a x. La familia interpola
entre MS (k=1) y "todo el grafo regular" (k=n). Pregunta empirica: al barrer k sobre
instancias con F certificado, cambia la estructura del maximizador en k = F? Si la capa
libre se vacia (todo al techo) exactamente cuando k <= F, el maximizador ES el conjunto
regular y el tope es un mecanismo de redondeo.

Metodo: ascenso por gradiente proyectado con multi-arranque (la no-convexidad es el objeto de
estudio: los maximos LOCALES son el dato). La proyeccion a Delta ∩ [0,1/k] es water-filling
por biseccion. Sin solver: m <= 36, todo numpy.

Uso:
  python capped_simplex_scan.py --entrada resultados_funsearch/spread1_certified.json \
         --ms 28,32,36 --restarts 60
"""
import argparse
import json
import os
import time

import numpy as np

from half_degree_set import save
from refute_half import rebuild


def proj_capped_simplex(y, c):
    """Proyeccion euclidea de y sobre {x >= 0, sum x = 1, x <= c} (water-filling)."""
    lo, hi = y.min() - 1.0, y.max()
    for _ in range(80):
        tau = 0.5 * (lo + hi)
        s = np.clip(y - tau, 0.0, c).sum()
        if s > 1.0:
            lo = tau
        else:
            hi = tau
    return np.clip(y - 0.5 * (lo + hi), 0.0, c)


def ascent(A, k, rng, iters=800, eta0=0.5):
    n = A.shape[0]
    c = 1.0 / k
    x = rng.dirichlet(np.ones(n))
    x = proj_capped_simplex(x, c)
    eta = eta0
    val = x @ A @ x
    for t in range(iters):
        g = 2.0 * (A @ x)
        x2 = proj_capped_simplex(x + eta * g, c)
        v2 = x2 @ A @ x2
        if v2 >= val - 1e-12:
            x, val = x2, v2
        else:
            eta *= 0.5
            if eta < 1e-9:
                break
    return x, val


def clasificar(A, x, k, tol=1e-6):
    """Capas del punto: techo, libre, cero; y (Ax) sobre la capa libre."""
    c = 1.0 / k
    techo = np.where(x >= c - tol)[0]
    cero = np.where(x <= tol)[0]
    libre = np.array([v for v in range(len(x)) if tol < x[v] < c - tol])
    Ax = A @ x
    out = {"soporte": int((x > tol).sum()), "techo": len(techo),
           "libre": len(libre), "cero": len(cero)}
    if len(libre):
        out["Ax_libre_std"] = float(Ax[libre].std())
        out["Ax_libre_media"] = float(Ax[libre].mean())
    # si TODO el soporte esta en el techo, el punto es 1_S/k: chequear regularidad de G[S]
    if len(libre) == 0 and len(techo) == k:
        S = techo
        sub = A[np.ix_(S, S)]
        degs = sub.sum(1)
        out["uniforme_0_1"] = True
        out["G_S_regular"] = bool(degs.max() == degs.min())
        out["grado_inducido"] = int(degs[0]) if out["G_S_regular"] else None
    else:
        out["uniforme_0_1"] = False
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--entrada", default="resultados_funsearch/spread1_certified.json")
    ap.add_argument("--ms", default="28,32,36")
    ap.add_argument("--por-m", type=int, default=2, help="instancias por m (las de F minimo)")
    ap.add_argument("--restarts", type=int, default=60)
    ap.add_argument("--iters", type=int, default=800)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="resultados_funsearch/capped_simplex_scan.json")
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
            F = r["F"]
            print(f"\nm={m} idx={idx}: F={'=' if r.get('certificado') else '>='}{F}, "
                  f"barrido k=2..{m}", flush=True)
            for k in range(2, m + 1):
                best_v, best_x = -1.0, None
                for _ in range(args.restarts):
                    x, v = ascent(A, k, rng, args.iters)
                    if v > best_v:
                        best_v, best_x = v, x
                info = clasificar(A, best_x, k)
                rec = {"m": m, "idx": idx, "F_ref": F, "cert": bool(r.get("certificado")),
                       "k": k, "valor": round(best_v, 6), **info}
                res.append(rec)
                save(args.out, res)
                marca = " <== k=F" if k == F else ""
                extra = (f" G[S] {'REGULAR d=' + str(info['grado_inducido']) if info.get('G_S_regular') else 'no reg'}"
                         if info["uniforme_0_1"] else
                         f" libre={info['libre']} std={info.get('Ax_libre_std', -1):.4f}")
                print(f"  k={k:3} val={best_v:.5f} soporte={info['soporte']:3} "
                      f"techo={info['techo']:3}{extra}{marca}", flush=True)
    print("\nlisto", flush=True)


if __name__ == "__main__":
    main()
