"""Dicotomia candidata: colapso de rango de co-paridad  <=>  estructura casi-gemela.

Objeto: N_W con (N_W)_{u,u'} = |N(u) cap N(u') cap W| mod 2 (u != u'), diagonal cero.
Es la polarizacion de la combinacion Q_W = sum_{v in W} Q_v del bit alto de mod 4.

Dos modos de colapso conocidos:
  (a) W = {v} con d(v) chico: rank = d(v) o d(v)-1. Piso global delta(G)-1.
      Rama ya cerrada por la reduccion por core (baja degeneracion).
  (b) todos los co-grados pares: N_V = 0. Ejemplo K_{m,m} con m par, que es un blow-up,
      es decir el caso facil por Prop B (gemelos).

PREGUNTA QUE DECIDE: existe un grafo con delta grande Y libre de casi-gemelos donde
algun W grande colapsa el rango? Si no existe, la dicotomia
    rango alto (sumas de Gauss chicas)  vs  casi-gemelos (maquinaria FK/blow-up)
cubre todos los casos. Si existe, ese grafo es el enemigo y hay que mirarlo de frente.

Salida incremental en resultados_funsearch/quad_rank_dichotomy.json.
"""
import argparse
import json
import os
import random
import time

OUT = "resultados_funsearch/quad_rank_dichotomy.json"


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def f2_rank(rows, n):
    rows = [r for r in rows if r]
    rank = 0
    for col in range(n):
        piv = None
        for i in range(rank, len(rows)):
            if rows[i] >> col & 1:
                piv = i
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pivot = rows[rank]
        for i in range(rank + 1, len(rows)):
            if rows[i] >> col & 1:
                rows[i] ^= pivot
        rank += 1
    return rank


def rank_NW(adj, W):
    n = len(adj)
    rows = []
    for u in range(n):
        acc = 0
        for v in bits(adj[u] & W):
            acc ^= adj[v]
        rows.append(acc & ~(1 << u))
    return f2_rank(rows, n)


def twin_distance(adj):
    """min sobre pares de |N(u) simdif N(u')| descontando u,u' mismos."""
    n = len(adj)
    best = n + 1
    arg = None
    for u in range(n):
        for v in range(u + 1, n):
            d = ((adj[u] ^ adj[v]) & ~(1 << u) & ~(1 << v)).bit_count()
            if d < best:
                best, arg = d, (u, v)
    return best, arg


def degrees(adj):
    return [a.bit_count() for a in adj]


def bucketed_min_rank(adj, samples, rng, buckets=(1, 2, 3)):
    """Minimo del rango por tamano de W, en cuartos de n, mas W = V."""
    n = len(adj)
    edges = [(0, n // 4), (n // 4, n // 2), (n // 2, 3 * n // 4), (3 * n // 4, n + 1)]
    out = {}
    mins = [None] * len(edges)
    args = [None] * len(edges)
    total = (1 << n) - 1
    if n <= 16:
        it = range(1, 1 << n)
    else:
        it = (rng.randrange(1, 1 << n) for _ in range(samples))
    for W in it:
        k = W.bit_count()
        for i, (lo, hi) in enumerate(edges):
            if lo < k <= hi:
                r = rank_NW(adj, W)
                if mins[i] is None or r < mins[i]:
                    mins[i], args[i] = r, W
                break
    for i, (lo, hi) in enumerate(edges):
        out[f"rank_min_|W|_en_({lo},{hi}]"] = mins[i]
        out[f"argmin_|W|_en_({lo},{hi}]"] = None if args[i] is None else args[i].bit_count()
    out["rank_N_V"] = rank_NW(adj, total)
    return out


# --------------------------------------------------------------------------- familias

def complete_bipartite(m1, m2):
    n = m1 + m2
    left = (1 << m1) - 1
    right = ((1 << n) - 1) ^ left
    return [right if v < m1 else left for v in range(n)]


def complete_multipartite(parts):
    n = sum(parts)
    adj = [0] * n
    idx, blocks = 0, []
    for p in parts:
        blocks.append(list(range(idx, idx + p)))
        idx += p
    for bi, b in enumerate(blocks):
        outside = 0
        for bj, c in enumerate(blocks):
            if bi != bj:
                for w in c:
                    outside |= 1 << w
        for v in b:
            adj[v] = outside
    return adj


def random_regular(n, d, rng, tries=400):
    """Grafo d-regular simple por emparejamiento del modelo de configuracion."""
    if n * d % 2:
        d -= 1
    for _ in range(tries):
        stubs = [v for v in range(n) for _ in range(d)]
        rng.shuffle(stubs)
        adj = [0] * n
        ok = True
        for i in range(0, len(stubs), 2):
            a, b = stubs[i], stubs[i + 1]
            if a == b or adj[a] >> b & 1:
                ok = False
                break
            adj[a] |= 1 << b
            adj[b] |= 1 << a
        if ok:
            return adj
    return None


def random_min_degree(n, p, delta, rng, tries=600):
    for _ in range(tries):
        adj = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < p:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
        if min(degrees(adj)) >= delta:
            return adj
    return None


def twin_free_min_degree(n, p, delta, twin_min, rng, tries=3000):
    """Aleatorio con grado minimo y distancia de casi-gemelo grandes a la vez."""
    for _ in range(tries):
        adj = random_min_degree(n, p, delta, rng, tries=1)
        if adj is None:
            continue
        if twin_distance(adj)[0] >= twin_min:
            return adj
    return None


def paley(q):
    squares = {(x * x) % q for x in range(1, q)}
    adj = [0] * q
    for i in range(q):
        for j in range(i + 1, q):
            if (i - j) % q in squares:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def hypercube(k):
    n = 1 << k
    return [sum(1 << (v ^ (1 << b)) for b in range(k)) for v in range(n)]


def families(rng):
    fams = []
    for m in (4, 5, 6, 7, 8):
        fams.append((f"K_{{{m},{m}}}", complete_bipartite(m, m)))
    fams.append(("K_{4,4,4} multipartito", complete_multipartite([4, 4, 4])))
    fams.append(("K_{3,3,3,3} multipartito", complete_multipartite([3, 3, 3, 3])))
    for n, d in ((12, 4), (14, 4), (14, 6), (16, 6), (16, 8)):
        g = random_regular(n, d, rng)
        if g:
            fams.append((f"{d}-regular aleatorio n={n}", g))
    for n, delta in ((12, 4), (14, 5), (16, 6)):
        g = random_min_degree(n, 0.5, delta, rng)
        if g:
            fams.append((f"aleatorio n={n} delta>={delta}", g))
    for n, delta, tw in ((12, 4, 4), (14, 5, 5), (16, 6, 6)):
        g = twin_free_min_degree(n, 0.5, delta, tw, rng)
        if g:
            fams.append((f"libre-gemelos n={n} delta>={delta} tw>={tw}", g))
    for q in (13, 17):
        fams.append((f"Paley {q}", paley(q)))
    fams.append(("hipercubo Q_4", hypercube(4)))
    return fams


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--samples", type=int, default=40000)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    results = []
    cols = ("familia".ljust(30) + "  n  delta  Delta   tw  rk(N_V)"
            "  rmin(Q1) rmin(Q2) rmin(Q3) rmin(Q4)")
    print(cols)
    print("-" * len(cols))
    for name, adj in families(rng):
        t0 = time.time()
        n = len(adj)
        deg = degrees(adj)
        tw, twarg = twin_distance(adj)
        rec = {"familia": name, "n": n, "delta": min(deg), "Delta": max(deg),
               "twin_distance": tw, "twin_pair": twarg}
        rec.update(bucketed_min_rank(adj, args.samples, rng))
        rec["segundos"] = round(time.time() - t0, 2)
        results.append(rec)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args), "resultados": results}, fh, indent=1)
        qs = [rec[k] for k in rec if k.startswith("rank_min_|W|")]
        print(f"{name[:30].ljust(30)} {n:2d} {min(deg):6d} {max(deg):6d} {tw:4d}"
              f" {rec['rank_N_V']:8d}"
              + "".join(f" {(-1 if q is None else q):8d}" for q in qs))
    print(f"\nguardado en {args.out}")


if __name__ == "__main__":
    main()
