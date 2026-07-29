"""Espectro de rango de las polarizaciones cuadraticas del bit alto mod 4.

Reformulacion exacta (verificada): para x en {0,1}^V y q_v(x)=|N(v) cap supp(x)| mod 4,

    q_v(x) = L_v(x) + 2 Q_v(x),   L_v(x)=(Ax)_v,   Q_v(x)=sum_{u<u' in N(v)} x_u x_u'

con L_v F_2-lineal y Q_v F_2-cuadratica. Para W subconjunto de V la combinacion
Q_W = sum_{v in W} Q_v tiene polarizacion

    B_W(x,y) = sum_{v in W} L_v(x)L_v(y) + <x,y>_{supp(A 1_W)}

cuya matriz es  N_W = A_W^T A_W  con la diagonal anulada, es decir

    (N_W)_{u,u'} = |N(u) cap N(u') cap W| mod 2   (u != u'),   (N_W)_{u,u} = 0.

N_W es alternante, luego rank(N_W) es par y las sumas de Gauss cuadraticas sobre F_2
valen exactamente  sum_x (-1)^{Q_W(x)+lineal} = 0  o  +-2^{n-rank/2}.

min_{W != vacio} rank(N_W) es la cantidad que decide si el bit alto se equidistribuye.
Un colapso del rango minimo identifica la familia dura; un piso lineal en n da mecanismo.

Salida incremental en resultados_funsearch/quad_rank_spectrum.json.
"""
import argparse
import json
import os
import random
import time

OUT = "resultados_funsearch/quad_rank_spectrum.json"


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def f2_rank(rows, n):
    """Rango sobre F_2 de una lista de filas dadas como enteros."""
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


def polarization_rows(adj, W):
    """Filas de N_W = A_W^T A_W con diagonal anulada, como enteros."""
    n = len(adj)
    rows = []
    for u in range(n):
        acc = 0
        for v in bits(adj[u] & W):
            acc ^= adj[v]
        rows.append(acc & ~(1 << u))
    return rows


def rank_NW(adj, W):
    return f2_rank(polarization_rows(adj, W), len(adj))


def m4_exact(adj):
    """Mayor soporte inducido con grados en un residuo comun mod 4 (fuerza bruta)."""
    n = len(adj)
    best, best_set = 0, 0
    for s in range(1, 1 << n):
        if s.bit_count() <= best:
            continue
        res = -1
        ok = True
        for v in bits(s):
            r = (adj[v] & s).bit_count() & 3
            if res < 0:
                res = r
            elif r != res:
                ok = False
                break
        if ok:
            best, best_set = s.bit_count(), s
    return best, best_set


def clique_and_independent(adj):
    """max(omega, alpha) por fuerza bruta: el piso gratuito de M_4."""
    n = len(adj)
    full = (1 << n) - 1
    comp = [full ^ adj[v] ^ (1 << v) for v in range(n)]

    def max_clique(a):
        best = 0
        for s in range(1, 1 << n):
            if s.bit_count() <= best:
                continue
            if all((a[v] & s) == (s ^ (1 << v)) for v in bits(s)):
                best = s.bit_count()
        return best

    return max_clique(adj), max_clique(comp)


def spectrum(adj, exhaustive_limit=14, samples=20000, rng=None):
    """min y percentiles del rango sobre W no vacio."""
    n = len(adj)
    ranks = []
    singles = []
    for v in range(n):
        singles.append(rank_NW(adj, 1 << v))
    if n <= exhaustive_limit:
        mode = "exhaustivo"
        for W in range(1, 1 << n):
            ranks.append(rank_NW(adj, W))
    else:
        mode = f"muestreo({samples})"
        seen = set()
        for _ in range(samples):
            W = rng.randrange(1, 1 << n)
            if W in seen:
                continue
            seen.add(W)
            ranks.append(rank_NW(adj, W))
        for v in range(n):
            ranks.append(singles[v])
    ranks.sort()
    return {
        "modo": mode,
        "W_evaluados": len(ranks),
        "rank_min": ranks[0],
        "rank_p01": ranks[len(ranks) // 100],
        "rank_mediana": ranks[len(ranks) // 2],
        "rank_max": ranks[-1],
        "rank_min_singleton": min(singles),
        "frac_rank_menor_n_medios": sum(1 for r in ranks if r < n / 2) / len(ranks),
        "frac_rank_cero": sum(1 for r in ranks if r == 0) / len(ranks),
    }


def argmin_W(adj, exhaustive_limit=14):
    """Devuelve un W que minimiza el rango, si el barrido es exhaustivo."""
    n = len(adj)
    if n > exhaustive_limit:
        return None
    best, bestW = None, None
    for W in range(1, 1 << n):
        r = rank_NW(adj, W)
        if best is None or r < best or (r == best and W.bit_count() < bestW.bit_count()):
            best, bestW = r, W
    return {"rank": best, "W_size": bestW.bit_count(), "W_mask": bestW}


# --------------------------------------------------------------------------- familias

def random_graph(n, p, rng):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def random_eulerian(n, rng):
    """Todo-par aleatorio via el espacio ciclo, dimension C(n-1,2)."""
    adj = [0] * n
    parity = [0] * (n - 1)
    for i in range(n - 1):
        for j in range(i + 1, n - 1):
            if rng.random() < 0.5:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
                parity[i] ^= 1
                parity[j] ^= 1
    for i, odd in enumerate(parity):
        if odd:
            adj[i] |= 1 << (n - 1)
            adj[n - 1] |= 1 << i
    assert all(a.bit_count() % 2 == 0 for a in adj)
    return adj


def paley(q):
    """Grafo de Paley de orden q primo congruente con 1 mod 4."""
    squares = {(x * x) % q for x in range(1, q)}
    adj = [0] * q
    for i in range(q):
        for j in range(i + 1, q):
            if (i - j) % q in squares:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def complete(n):
    return [((1 << n) - 1) ^ (1 << v) for v in range(n)]


def cycle(n):
    return [(1 << ((v + 1) % n)) | (1 << ((v - 1) % n)) for v in range(n)]


def blow_up(adj, t):
    """Blow-up por t: cada vertice se reemplaza por t gemelos no adyacentes."""
    n = len(adj)
    out = [0] * (n * t)
    for u in range(n):
        for v in bits(adj[u]):
            for a in range(t):
                for b in range(t):
                    out[u * t + a] |= 1 << (v * t + b)
    return out


def families(rng, nmax):
    fams = []
    for n in range(6, nmax + 1):
        fams.append((f"aleatorio p=1/2 n={n}", random_graph(n, 0.5, rng), n))
        fams.append((f"aleatorio p=1/5 n={n}", random_graph(n, 0.2, rng), n))
        fams.append((f"todo-par n={n}", random_eulerian(n, rng), n))
    for n in (7, 9, 11, 13):
        if n <= nmax:
            fams.append((f"completo K_{n}", complete(n), n))
            fams.append((f"ciclo C_{n}", cycle(n), n))
    for q in (13, 17):
        if q <= nmax:
            fams.append((f"Paley {q}", paley(q), q))
    for base, t in ((cycle(5), 2), (cycle(4), 3), (complete(3), 4)):
        g = blow_up(base, t)
        if len(g) <= nmax:
            fams.append((f"blow-up n={len(g)}", g, len(g)))
    return fams


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=13)
    ap.add_argument("--exhaustive-limit", type=int, default=13)
    ap.add_argument("--samples", type=int, default=20000)
    ap.add_argument("--m4-limit", type=int, default=17,
                    help="orden maximo para calcular M_4 y max(omega,alpha) exactos")
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    results = []
    header = ("familia".ljust(24) + "  n  rank2A  M_4  max(w,a)  rmin  rmin1  rmed"
              "  fr<n/2  fr=0  argminW")
    print(header)
    print("-" * len(header))

    for name, adj, n in families(rng, args.nmax):
        t0 = time.time()
        rec = {"familia": name, "n": n}
        rec["rank2_A"] = f2_rank(list(adj), n)
        if n <= args.m4_limit:
            m4, m4set = m4_exact(adj)
            omega, alpha = clique_and_independent(adj)
            rec["M_4"] = m4
            rec["M_4_set"] = m4set
            rec["omega"] = omega
            rec["alpha"] = alpha
            rec["piso_libre"] = max(omega, alpha)
        rec.update(spectrum(adj, args.exhaustive_limit, args.samples, rng))
        am = argmin_W(adj, args.exhaustive_limit)
        if am:
            rec["argmin_W"] = am
        rec["segundos"] = round(time.time() - t0, 2)
        results.append(rec)
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args), "resultados": results}, fh, indent=1)
        print(f"{name[:24].ljust(24)} {n:2d} {rec['rank2_A']:6d}"
              f" {rec.get('M_4', -1):4d} {rec.get('piso_libre', -1):8d}"
              f" {rec['rank_min']:5d} {rec['rank_min_singleton']:6d}"
              f" {rec['rank_mediana']:5d}"
              f" {rec['frac_rank_menor_n_medios']:6.3f} {rec['frac_rank_cero']:5.3f}"
              f"  {rec.get('argmin_W', {}).get('W_size', -1)}")

    print(f"\nguardado en {args.out}")


if __name__ == "__main__":
    main()
