"""Busqueda adversarial: existe un grafo donde la ventana W_q se vacia?

El censo (wq_window_census.py) midio el conteo de la ventana en grafos aleatorios, en
Paley y en los tres contraejemplos verificados. Para una cota inferior en el PEOR CASO
eso no alcanza: hace falta el minimo sobre todos los grafos.

Objetivo. Para q en un rango alrededor de log n, contar los conjuntos q-modulares U con

    q <= |U| <= q+3        (la ventana que el criterio terminal consume)
    |U| >  max(omega, alpha)   (que SUPEREN el piso libre de Ramsey)

La segunda condicion es la que importa: todo sub-clique y todo sub-conjunto independiente
es q-modular para todo q, asi que los conjuntos de tamano <= max(omega,alpha) son gratis y
no cuentan como mejora. Se minimiza por annealing sobre grafos (toggle de arista).

FALSADOR. Si algun grafo lleva ese conteo a CERO simultaneamente para todo q del rango
(ancho >= 3), la ruta W_q muere igual que las cinco anteriores: significaria que existen
grafos donde la ventana esta vacia y F = max(omega,alpha), o sea Ramsey y nada mas.
Si el minimo se queda positivo y crece con n, hay un enunciado de conteo en el peor caso
que vale la pena intentar probar.

Se registra ademas, para cada grafo visitado que mejore el record:
  F exacto, omega, alpha, el espectro alcanzable S_q, los HUECOS del espectro, y la
  dispersion (max deg - min deg) del mejor conjunto modular -- porque el criterio de
  dispersion (U q-modular con spread < q  =>  G[U] regular) es estrictamente mas fuerte
  que |U| <= q, y los tres contraejemplos lo fallan por exactamente 1.

Vectorizado con numpy sobre los 2^n subconjuntos a la vez. Salida incremental en
resultados_funsearch/wq_adversarial.json.
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np

OUT = "resultados_funsearch/wq_adversarial.json"


def popcount_table(n):
    p = np.zeros(1 << n, dtype=np.int16)
    for i in range(1, 1 << n):
        p[i] = p[i >> 1] + (i & 1)
    return p


def analyse(adj, n, qs, pc, S):
    """Todo de una pasada: F, omega, alpha, espectro por q, dispersion."""
    size = pc
    refx = np.full(1 << n, -1, np.int16)
    okx = np.ones(1 << n, dtype=bool)
    mind = np.full(1 << n, 32767, np.int16)
    maxd = np.full(1 << n, -1, np.int16)
    ref = {q: np.full(1 << n, -1, np.int16) for q in qs}
    okm = {q: np.ones(1 << n, dtype=bool) for q in qs}

    for v in range(n):
        inS = ((S >> v) & 1).astype(bool)
        d = pc[adj[v] & S]
        first = inS & (refx < 0)
        refx[first] = d[first]
        cmp_ = inS & ~first
        okx &= ~(cmp_ & (d != refx))
        np.minimum(mind, np.where(inS, d, 32767), out=mind)
        np.maximum(maxd, np.where(inS, d, -1), out=maxd)
        for q in qs:
            r = (d % q).astype(np.int16)
            f2 = inS & (ref[q] < 0)
            ref[q][f2] = r[f2]
            c2 = inS & ~f2
            okm[q] &= ~(c2 & (r != ref[q]))

    nonempty = size > 0
    reg = okx & nonempty
    F = int(size[reg].max())
    is_clique = reg & (refx == size - 1)
    is_indep = reg & (refx == 0)
    omega = int(size[is_clique].max())
    alpha = int(size[is_indep].max())
    floor = max(omega, alpha)
    spread = np.where(nonempty, maxd - mind, -1)

    por_q = {}
    for q in qs:
        m = okm[q] & nonempty
        win = m & (size >= q) & (size <= q + 3) & (size > floor)
        # criterio de dispersion: q-modular con spread < q  =>  regular
        disp = m & (spread >= 0) & (spread < q) & (size > floor)
        por_q[q] = {
            "ventana_sobre_piso": int(win.sum()),
            "dispersion_sobre_piso": int(disp.sum()),
            "W_q": int(size[m & (size <= q + 3)].max()) if (m & (size <= q + 3)).any() else 0,
            "M_q": int(size[m].max()),
            "espectro": sorted(set(int(x) for x in np.unique(size[m]))),
        }
    return {"F": F, "omega": omega, "alpha": alpha, "piso": floor, "por_q": por_q}


def score(res, qs):
    """Lo que se minimiza: total de testigos de ventana que superan el piso."""
    return sum(res["por_q"][q]["ventana_sobre_piso"] for q in qs)


def huecos(espectro, piso, q):
    """Huecos del espectro entre el piso y q+3 (la ventana que hay que llenar)."""
    lo, hi = piso + 1, q + 3
    return [m for m in range(lo, hi + 1) if m not in espectro]


def random_graph(n, p, rng):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def toggle(adj, i, j):
    adj[i] ^= 1 << j
    adj[j] ^= 1 << i


def anneal(n, qs, args, rng, results, save):
    pc = popcount_table(n)
    S = np.arange(1 << n, dtype=np.int64)

    adj = random_graph(n, 0.5, rng)
    res = analyse(adj, n, qs, pc, S)
    cur = score(res, qs)
    best, best_adj, best_res = cur, list(adj), res
    ceros = []
    t0 = time.time()

    print(f"\n=== n={n}  q en {qs}  {args.steps} pasos ===")
    print(f"  inicio: score={cur}  F={res['F']} piso={res['piso']}"
          f"  ventana/q=" + ",".join(str(res['por_q'][q]['ventana_sobre_piso']) for q in qs))

    for step in range(args.steps):
        T = args.t0 * (args.t1 / args.t0) ** (step / max(1, args.steps - 1))
        i, j = rng.sample(range(n), 2)
        toggle(adj, i, j)
        r2 = analyse(adj, n, qs, pc, S)
        c2 = score(r2, qs)
        if c2 <= cur or rng.random() < math.exp(-(c2 - cur) / max(T, 1e-9)):
            cur, res = c2, r2
            if c2 < best:
                best, best_adj, best_res = c2, list(adj), r2
                vac = [q for q in qs if r2["por_q"][q]["ventana_sobre_piso"] == 0]
                print(f"  paso {step:5d}  T={T:6.3f}  score={c2:6d}  F={r2['F']:3d}"
                      f"  piso={r2['piso']:3d}  q vacios={vac}")
                if len(vac) >= args.vacio_ancho:
                    ceros.append({"paso": step, "adj": list(adj),
                                  "qs_vacios": vac, "res": r2})
                    print(f"    *** VENTANA VACIA en {len(vac)} valores de q "
                          f"-- posible falsador ***")
        else:
            toggle(adj, i, j)

    rec = {"n": n, "qs": qs, "pasos": args.steps,
           "score_final_min": best, "adj_best": best_adj,
           "F": best_res["F"], "omega": best_res["omega"],
           "alpha": best_res["alpha"], "piso": best_res["piso"],
           "segundos": round(time.time() - t0, 1),
           "por_q": {}, "eventos_ventana_vacia": len(ceros)}
    for q in qs:
        p = best_res["por_q"][q]
        rec["por_q"][q] = {
            "ventana_sobre_piso": p["ventana_sobre_piso"],
            "dispersion_sobre_piso": p["dispersion_sobre_piso"],
            "W_q": p["W_q"], "M_q": p["M_q"],
            "min_W_q_q+1": min(p["W_q"], q + 1),
            "huecos_en_ventana": huecos(p["espectro"], best_res["piso"], q),
            "espectro": p["espectro"],
        }
    if ceros:
        rec["falsadores"] = [{"qs_vacios": c["qs_vacios"], "adj": c["adj"],
                              "F": c["res"]["F"], "piso": c["res"]["piso"]}
                             for c in ceros[:5]]
    results.append(rec)
    save()

    print(f"  MINIMO n={n}: score={best}  F={best_res['F']}  piso={best_res['piso']}"
          f"  max_q min(W_q,q+1)="
          f"{max(min(best_res['por_q'][q]['W_q'], q + 1) for q in qs)}")
    print("   q  ventana>piso  disp>piso   W_q   M_q  huecos en ventana")
    for q in qs:
        p = rec["por_q"][q]
        print(f"  {q:2d} {p['ventana_sobre_piso']:12d} {p['dispersion_sobre_piso']:10d}"
              f" {p['W_q']:5d} {p['M_q']:5d}  {p['huecos_en_ventana']}")
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", type=int, nargs="+", default=[16, 18])
    ap.add_argument("--qs", type=int, nargs="+", default=[5, 6, 7, 8])
    ap.add_argument("--steps", type=int, default=1200)
    ap.add_argument("--t0", type=float, default=8.0)
    ap.add_argument("--t1", type=float, default=0.15)
    ap.add_argument("--restarts", type=int, default=2)
    ap.add_argument("--vacio-ancho", type=int, default=3,
                    help="cuantos q vacios simultaneos cuentan como falsador")
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    results = []
    t0 = time.time()

    def save():
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args),
                       "segundos": round(time.time() - t0, 1),
                       "resultados": results}, fh, indent=1)

    for n in args.ns:
        qs = [q for q in args.qs if q <= n]
        for r in range(args.restarts):
            print(f"\n########## n={n} restart {r} ##########")
            anneal(n, qs, args, rng, results, save)

    save()
    tot = sum(r["eventos_ventana_vacia"] for r in results)
    print(f"\n=== RESUMEN ===")
    print(f"eventos de ventana vacia (>= {args.vacio_ancho} valores de q): {tot}")
    for r in results:
        print(f"  n={r['n']} score_min={r['score_final_min']} F={r['F']} "
              f"piso={r['piso']} vacios={r['eventos_ventana_vacia']}")
    print(f"\nguardado en {args.out}  ({round(time.time() - t0, 1)} s)")


if __name__ == "__main__":
    main()
