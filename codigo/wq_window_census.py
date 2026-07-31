"""Censo de la ventana W_q: el conteo real sigue al primer momento, o lo dominan degenerados?

Contexto (ver documentos/refutacion_marco_cruce_2026-07-30.md). El criterio terminal consume
conjuntos q-modulares de tamano <= q+3, no de tamano maximo. El funcional correcto es

    W_q(G) = max{|U| : U q-modular, |U| <= q+3},    F(G) >= min(W_q, q+1)

y #82 es equivalente a W_q = omega(log n) para un solo q = omega(log n).

El argumento a favor de este terreno es de conteo: la cantidad esperada de conjuntos
q-modulares de tamano m ~ q es

    E[N_{q,m}] ~ C(n,m) * q * q^{-m} = C(n,m) * q^{1-m}

que para m ~ q ~ polylog es (n/q^2)^q >> 1, muy lejos del umbral apretado e*n/q de los
conjuntos de tamano lineal.

PERO hay una advertencia dura ya medida: en la auditoria de Fourier, el conteo de soportes
4-modulares resulto ser EXACTAMENTE el numero de conjuntos independientes en todo host no
completo testeado, con la masa en soportes de tamano <= 2. Si eso se repite en la ventana,
entonces W_q ~ max(omega, alpha) y no le ganamos nada a Ramsey: cliques y conjuntos
independientes son q-modulares para todo q, gratis.

Este script decide eso. Para cada grafo y cada q mide, por enumeracion exacta:
  - N_{q,m}    = cantidad de conjuntos q-modulares de tamano m, para m en la ventana
  - degenerados = cuantos de esos son clique o conjunto independiente
  - genuinos    = el resto (los que aportan algo nuevo)
  - ratio       = N_{q,m} observado / prediccion de primer momento
  - W_q y min(W_q, q+1) contra F exacto

Salida incremental en resultados_funsearch/wq_window_census.json.
"""
import argparse
import itertools
import json
import math
import os
import random
import time

OUT = "resultados_funsearch/wq_window_census.json"


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def census(adj, n, qs, window_lo=-2, window_hi=3, m_cap=None):
    """Censo exacto por (q, m) en la ventana [q+window_lo, q+window_hi]."""
    ms = set()
    for q in qs:
        for m in range(max(1, q + window_lo), min(n, q + window_hi) + 1):
            ms.add(m)
    ms = sorted(m for m in ms if m_cap is None or m <= m_cap)

    tally = {}   # (q, m) -> [total, degenerados, genuinos, regulares]
    for m in ms:
        for S in itertools.combinations(range(n), m):
            smask = 0
            for v in S:
                smask |= 1 << v
            degs = [(adj[v] & smask).bit_count() for v in S]
            es_clique = all(d == m - 1 for d in degs)
            es_indep = all(d == 0 for d in degs)
            es_reg = len(set(degs)) == 1
            for q in qs:
                if not (q + window_lo <= m <= q + window_hi):
                    continue
                if len({d % q for d in degs}) == 1:
                    t = tally.setdefault((q, m), [0, 0, 0, 0])
                    t[0] += 1
                    if es_clique or es_indep:
                        t[1] += 1
                    else:
                        t[2] += 1
                    if es_reg:
                        t[3] += 1
    return tally


def F_exact(adj, n):
    best = 0
    for s in range(1, 1 << n):
        if s.bit_count() <= best:
            continue
        deg = -1
        ok = True
        for v in bits(s):
            d = (adj[v] & s).bit_count()
            if deg < 0:
                deg = d
            elif d != deg:
                ok = False
                break
        if ok:
            best = s.bit_count()
    return best


def omega_alpha(adj, n):
    full = (1 << n) - 1
    comp = [full ^ adj[v] ^ (1 << v) for v in range(n)]

    def maxclique(a):
        best = 0
        for s in range(1, 1 << n):
            if s.bit_count() <= best:
                continue
            if all((a[v] & s) == (s ^ (1 << v)) for v in bits(s)):
                best = s.bit_count()
        return best
    return maxclique(adj), maxclique(comp)


def random_graph(n, p, rng):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def paley(q):
    sq = {(x * x) % q for x in range(1, q)}
    adj = [0] * q
    for i in range(q):
        for j in range(i + 1, q):
            if (i - j) % q in sq:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


# los tres contraejemplos verificados al cruce afilado: F chico, M_q maximo
CONTRAEJEMPLOS = [
    ("contraej A n=14 (1^4,8^10)", 14,
     [512, 4096, 8192, 2048, 8160, 12240, 14256, 15216, 15600, 11505, 15216, 6072,
      11730, 6116]),
    ("contraej B n=14 (4^12,12^2)", 14,
     [4110, 10753, 12321, 12305, 13320, 12356, 13344, 13056, 14464, 12418, 12368,
      12546, 12285, 8190]),
    ("contraej C n=16 (4^12,13^4)", 16,
     [28674, 28673, 45064, 45060, 53280, 53264, 57472, 57408, 61440, 61440, 61440,
      61440, 61247, 57295, 49139, 32764]),
]


def run_graph(name, adj, n, qs, args, results, save):
    t0 = time.time()
    F = F_exact(adj, n)
    om, al = omega_alpha(adj, n)
    tally = census(adj, n, qs, args.window_lo, args.window_hi, args.m_cap)

    Wq = {}
    for (q, m), t in tally.items():
        if m <= q + 3 and t[0] > 0:
            Wq[q] = max(Wq.get(q, 0), m)
    mejor = max((min(w, q + 1) for q, w in Wq.items()), default=0)

    rec = {"grafo": name, "n": n, "F": F, "omega": om, "alpha": al,
           "piso_libre": max(om, al), "W_q": Wq,
           "max_q_min(W_q,q+1)": mejor, "segundos": round(time.time() - t0, 1),
           "celdas": []}
    for (q, m) in sorted(tally):
        total, degen, genu, reg = tally[(q, m)]
        pred = math.comb(n, m) * q * (q ** -m)
        rec["celdas"].append({
            "q": q, "m": m, "N": total, "degenerados": degen, "genuinos": genu,
            "regulares": reg,
            "prediccion_1er_momento": round(pred, 4),
            "ratio_obs_pred": round(total / pred, 3) if pred > 0 else None,
            "frac_genuinos": round(genu / total, 3) if total else None,
        })
    results.append(rec)
    save()

    print(f"\n### {name}   n={n}  F={F}  omega={om} alpha={al} "
          f"piso={max(om,al)}  max_q min(W_q,q+1)={mejor}")
    print("   q   m       N   degen  genuin   regul   pred_1M   N/pred  frac_genuin")
    for c in rec["celdas"]:
        print(f"  {c['q']:3d} {c['m']:3d} {c['N']:7d} {c['degenerados']:7d}"
              f" {c['genuinos']:7d} {c['regulares']:7d} {c['prediccion_1er_momento']:9.3f}"
              f" {str(c['ratio_obs_pred']):8s} {str(c['frac_genuinos']):11s}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", type=int, nargs="+", default=[14, 16, 18])
    ap.add_argument("--qs", type=int, nargs="+", default=[4, 5, 6, 7, 8, 9, 10])
    ap.add_argument("--window-lo", type=int, default=-2)
    ap.add_argument("--window-hi", type=int, default=3)
    ap.add_argument("--m-cap", type=int, default=12,
                    help="tope de tamano para mantener C(n,m) manejable")
    ap.add_argument("--reps", type=int, default=2)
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

    print("=== contraejemplos verificados (F chico, M_q maximo) ===")
    for name, n, adj in CONTRAEJEMPLOS:
        qs = [q for q in args.qs if q <= n]
        run_graph(name, adj, n, qs, args, results, save)

    print("\n=== Paley (quasi-aleatorio, Ramsey-like) ===")
    for q in (13, 17):
        qs = [qq for qq in args.qs if qq <= q]
        run_graph(f"Paley {q}", paley(q), q, qs, args, results, save)

    print("\n=== aleatorios ===")
    for n in args.ns:
        for p_label, p in (("p=1/2", 0.5), ("p=1/5", 0.2)):
            for rep in range(args.reps):
                adj = random_graph(n, p, rng)
                qs = [q for q in args.qs if q <= n]
                run_graph(f"aleatorio {p_label} n={n} #{rep}", adj, n, qs,
                          args, results, save)

    save()
    print(f"\nguardado en {args.out}  ({round(time.time() - t0, 1)} s)")


if __name__ == "__main__":
    main()
