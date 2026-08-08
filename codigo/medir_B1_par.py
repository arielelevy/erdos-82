"""medir_B1 paralelo (multiprocessing): condicionales del Lema B1 por conteo exhaustivo.

Mismo contrato que medir_B1.py pero repartiendo por los dos primeros elementos de S
entre todos los cores (fork: la adyacencia se comparte). Para m=32 (C(32,14) = 4.7e8)
y m=36 (C(36,15) = 5.6e9) en la VM de 80 cores.

Uso:
  python medir_B1_par.py --m 32 --workers 79
  python medir_B1_par.py --m 36 --workers 79
"""
import argparse
import json
import math
import multiprocessing as mp
import random
from itertools import combinations

_ADJ = None
_PAR = None


def rebuild(m, upper):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def gnp_half(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def _init(adj, m, y, r):
    global _ADJ, _PAR
    _ADJ = adj
    _PAR = (m, y, r)


def _tarea(par):
    v1, v2 = par
    m, y, r = _PAR
    adj = _ADJ
    N = [0] * (y + 1)
    base = (1 << v1) | (1 << v2)
    a1, a2 = adj[v1], adj[v2]
    for resto in combinations(range(v2 + 1, m), y - 2):
        mask = base
        for v in resto:
            mask |= 1 << v
        if (a1 & mask).bit_count() != r:
            continue
        N[1] += 1
        if (a2 & mask).bit_count() != r:
            continue
        N[2] += 1
        j = 2
        for v in resto:
            if (adj[v] & mask).bit_count() != r:
                break
            j += 1
            N[j] += 1
    return N


def contar_par(adj, m, y, r, workers):
    pares = [(v1, v2) for v1 in range(m - y + 1)
             for v2 in range(v1 + 1, m - y + 2)]
    N = [0] * (y + 1)
    with mp.Pool(workers, initializer=_init, initargs=(adj, m, y, r)) as pool:
        for Nt in pool.imap_unordered(_tarea, pares, chunksize=1):
            for j in range(y + 1):
                N[j] += Nt[j]
    N[0] = math.comb(m, y)
    return N


def reporte(nombre, adj, m, y, workers):
    degs = [adj[v].bit_count() for v in range(m)]
    d_medio = sum(degs) / m
    r_centro = round(d_medio * (y - 1) / (m - 1))
    candidatos = sorted({r for r in (r_centro - 1, r_centro, r_centro + 1)
                         if 0 <= r < y and (y * r) % 2 == 0})
    filas = []
    for r in candidatos:
        N = contar_par(adj, m, y, r, workers)
        c = [N[j] / N[j - 1] if N[j - 1] else float("nan") for j in range(1, y + 1)]
        cs = [round(x * math.sqrt(y), 3) for x in c]
        filas.append({"grafo": nombre, "m": m, "y": y, "r": r, "N_y": N[y],
                      "c_sqrt_y": cs})
        print(f"{nombre} m={m} y={y} r={r}  N_y={N[y]}")
        print(f"   c_j*sqrt(y): {cs}", flush=True)
    return filas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--dir", default="resultados_funsearch")
    ap.add_argument("--y", type=int, default=None)
    ap.add_argument("--workers", type=int, default=79)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    m = args.m
    y = args.y or round(1.4 * m ** (2 / 3))
    out = args.out or f"{args.dir}/medir_B1_m{m}.json"

    res = []
    cert = json.load(open(f"{args.dir}/spread1_certified.json", encoding="utf-8"))
    cands = sorted((r for r in cert if r["m"] == m and r.get("certificado")
                    and "upper" in r), key=lambda r: r["F"])[:2]
    for i, rec in enumerate(cands):
        res += reporte(f"cert_m{m}_F{rec['F']}_{i}", rebuild(m, rec["upper"]), m, y,
                       args.workers)
    try:
        adv = json.load(open(f"{args.dir}/adversarial_spread1_m{m}_d{m // 2 - 2}.json",
                             encoding="utf-8"))
        res += reporte(f"adv_m{m}", rebuild(m, adv["upper"]), m, y, args.workers)
    except FileNotFoundError:
        pass
    res += reporte(f"gnp_m{m}", gnp_half(m, 101), m, y, args.workers)

    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
