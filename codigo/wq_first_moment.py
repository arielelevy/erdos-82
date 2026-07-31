"""Primer momento de W_q: subgrafos inducidos REGULARES chicos, y quien domina el conteo.

Por que regulares y no q-modulares: en la ventana del criterio terminal |U| <= q los grados
inducidos viven en [0, m-1] con m <= q, asi que "todos congruentes mod q" fuerza grados
IGUALES. En esa ventana W_q cuenta exactamente subgrafos inducidos regulares de tamano <= q.

Pregunta del proximo paso 1 de CLAUDE.md: el conteo esta dominado por cliques y conjuntos
independientes (caso en que W_q ~ max(omega,alpha) y no le ganamos a Ramsey), o por conjuntos
regulares de grado intermedio (caso en que el terreno de 4bis es bueno)?

Un m-subconjunto de G(n,1/2) induce G(m,1/2) exactamente, asi que
    E[#m-subconjuntos regulares] = C(n,m) * P(G(m,1/2) regular)
y el conteo se parte por grado d. Los degenerados son d=0 (independiente) y d=m-1 (clique),
cada uno con probabilidad exacta 2^{-C(m,2)}.

Exacto por enumeracion completa para m <= 7 (2^21 grafos), Monte Carlo vectorizado arriba.
Guardado incremental en resultados_funsearch/wq_first_moment.json.
"""
import argparse
import json
import math
import os
import time

import numpy as np


def exact_regular_profile(m):
    """P(G(m,1/2) es d-regular) exacta para cada d, por enumeracion de los 2^C(m,2)."""
    pairs = [(i, j) for i in range(m) for j in range(i + 1, m)]
    total = 1 << len(pairs)
    counts = np.zeros(m, dtype=np.int64)
    for code in range(total):
        deg = [0] * m
        c = code
        for i, j in pairs:
            if c & 1:
                deg[i] += 1
                deg[j] += 1
            c >>= 1
        d0 = deg[0]
        if all(d == d0 for d in deg):
            counts[d0] += 1
    return counts / total, total


def mc_regular_profile(m, samples, chunk, rng):
    """P(G(m,1/2) es d-regular) por Monte Carlo vectorizado."""
    npairs = m * (m - 1) // 2
    iu = np.triu_indices(m, 1)
    counts = np.zeros(m, dtype=np.int64)
    done = 0
    while done < samples:
        k = min(chunk, samples - done)
        bits = rng.integers(0, 2, size=(k, npairs), dtype=np.int8)
        adj = np.zeros((k, m, m), dtype=np.int8)
        adj[:, iu[0], iu[1]] = bits
        adj += adj.transpose(0, 2, 1)
        deg = adj.sum(axis=2)
        reg = (deg == deg[:, :1]).all(axis=1)
        if reg.any():
            for d in deg[reg, 0]:
                counts[d] += 1
        done += k
    return counts / samples, samples


def log10_binom(n, k):
    return (math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)) / math.log(10)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m-exact-max", type=int, default=7)
    ap.add_argument("--m-max", type=int, default=11)
    ap.add_argument("--samples", type=int, default=40_000_000)
    ap.add_argument("--chunk", type=int, default=200_000)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="resultados_funsearch/wq_first_moment.json")
    args = ap.parse_args()

    rng = np.random.default_rng(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rows = []
    print("P(G(m,1/2) regular) por grado, y cuota de los degenerados (d=0 y d=m-1)")
    print(f"{'m':>3} {'modo':>10} {'P(reg)':>12} {'P(degen)':>12} {'P(no-degen)':>12}"
          f" {'no-degen/degen':>15}  perfil por d")
    for m in range(3, args.m_max + 1):
        t0 = time.time()
        if m <= args.m_exact_max:
            prof, nsamp = exact_regular_profile(m)
            modo = "exacto"
        else:
            prof, nsamp = mc_regular_profile(m, args.samples, args.chunk, rng)
            modo = "MC"
        p_all = float(prof.sum())
        p_deg = float(prof[0] + prof[m - 1])
        p_nod = p_all - p_deg
        ratio = (p_nod / p_deg) if p_deg > 0 else float("inf")
        perfil = " ".join(f"d{d}:{prof[d]:.3g}" for d in range(m) if prof[d] > 0)
        rows.append({"m": m, "modo": modo, "muestras_o_total": int(nsamp),
                     "P_regular": p_all, "P_degenerado": p_deg,
                     "P_no_degenerado": p_nod, "ratio_nodegen_degen": ratio,
                     "perfil": {int(d): float(prof[d]) for d in range(m) if prof[d] > 0},
                     "P_teorico_degenerado": 2 * 2.0 ** (-m * (m - 1) / 2),
                     "segundos": round(time.time() - t0, 1)})
        print(f"{m:3d} {modo:>10} {p_all:12.4g} {p_deg:12.4g} {p_nod:12.4g}"
              f" {ratio:15.4g}  {perfil}")
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args), "perfiles": rows}, fh, indent=1)

    print()
    print("E[#m-subconjuntos regulares] = C(n,m) * P, en log10. "
          "Ventana de Ramsey: max(omega,alpha) ~ 2 log2 n")
    print(f"{'n':>10} {'2log2n':>7}  " + "  ".join(f"m={r['m']:<2d}" for r in rows))
    table = []
    for n in (100, 1000, 10 ** 4, 10 ** 6, 10 ** 9):
        cells, entry = [], {"n": n, "ramsey_2log2n": 2 * math.log2(n)}
        for r in rows:
            m = r["m"]
            if m > n:
                cells.append("    -")
                continue
            lg = log10_binom(n, m) + math.log10(r["P_regular"]) if r["P_regular"] > 0 else None
            lgn = (log10_binom(n, m) + math.log10(r["P_no_degenerado"])
                   if r["P_no_degenerado"] > 0 else None)
            entry[f"log10_E_m{m}"] = lg
            entry[f"log10_E_nodegen_m{m}"] = lgn
            cells.append(f"{lg:6.1f}" if lg is not None else "    -")
        table.append(entry)
        print(f"{n:10d} {2 * math.log2(n):7.1f}  " + "  ".join(cells))
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump({"parametros": vars(args), "perfiles": rows,
                   "primer_momento": table}, fh, indent=1)
    print(f"\nguardado en {args.out}")


if __name__ == "__main__":
    main()
