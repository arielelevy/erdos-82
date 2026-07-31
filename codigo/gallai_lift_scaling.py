"""Escalado del deficit de acarreo sobre el coset de Gallai.

Continuacion de gallai_lift_corank.py, que midio dos cosas:
  (1) corank(A+D) sobre F_2 es O(1) para grafos genericos (mediana 2, maximo 5,
      plano en n hasta 200) => el coset de Gallai Y = y0 + ker(A+D) tiene O(1)
      elementos y el lift de dos partes a mod 4 no tiene grados de libertad;
  (2) pero el lift falla por 2..4 vertices, no por Theta(n).

(1) tiene un corolario operativo: como dim K = O(1), el coset se enumera COMPLETO a
cualquier n, sin costo exponencial. Este script explota eso para responder la pregunta
que decide la rama:

    el deficit minimo sobre el coset es O(1), log n, n^c o c*n ?

Si es O(1) o polylog, el Lema 7.1 (absorcion por >=3 vecinos privados, ya probado) lo
arregla localmente y M_4 >= n/2 - O(deficit) sale por esa via. Si crece linealmente,
la rama muere del todo.

DOS CORRECCIONES respecto del primer script:
  - En un lado todo-par de Gallai los grados son pares, luego el residuo comun mod 4
    solo puede ser 0 o 2. El acarreo c_v = (|N(v) cap S| mod 4)/2 debe ser CONSTANTE,
    no necesariamente cero. Deficit = min(#{c_v=1}, #{c_v=0}), no #{c_v != 0}.
  - Se barren todos los lados del coset de tamano >= n/2, no solo el mayor.

Salida incremental en resultados_funsearch/gallai_lift_scaling.json.
"""
import argparse
import json
import os
import random
import time

OUT = "resultados_funsearch/gallai_lift_scaling.json"


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def solve_and_kernel(rows, n, rhs):
    aug = [(rows[v] | ((rhs >> v & 1) << n)) for v in range(len(rows))]
    pivot_of_col = {}
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, len(aug)):
            if aug[i] >> col & 1:
                piv = i
                break
        if piv is None:
            continue
        aug[r], aug[piv] = aug[piv], aug[r]
        for i in range(len(aug)):
            if i != r and (aug[i] >> col & 1):
                aug[i] ^= aug[r]
        pivot_of_col[col] = r
        r += 1
    mask_n = (1 << n) - 1
    for i in range(len(aug)):
        if (aug[i] & mask_n) == 0 and (aug[i] >> n & 1):
            return None, None, r
    y0 = 0
    for col, i in pivot_of_col.items():
        if aug[i] >> n & 1:
            y0 |= 1 << col
    basis = []
    for fc in (c for c in range(n) if c not in pivot_of_col):
        z = 1 << fc
        for col, i in pivot_of_col.items():
            if aug[i] >> fc & 1:
                z |= 1 << col
        basis.append(z)
    return y0, basis, r


def gallai_system(adj, n):
    rows = []
    d = 0
    for v in range(n):
        dv = adj[v].bit_count() & 1
        rows.append(adj[v] ^ (dv << v))
        d |= dv << v
    return rows, d


def deficit(adj, S):
    """min(#{acarreo=1}, #{acarreo=0}) sobre S, y el chequeo de paridad."""
    c1 = c0 = 0
    for v in bits(S):
        g = (adj[v] & S).bit_count()
        if g & 1:
            return None, None, None      # el lado no es todo-par: bug
        if (g >> 1) & 1:
            c1 += 1
        else:
            c0 += 1
    return min(c1, c0), c0, c1


def random_graph_fast(n, p, rng):
    """G(n,p) con getrandbits para p=1/2, Bernoulli si no."""
    adj = [0] * n
    if abs(p - 0.5) < 1e-12:
        for i in range(n):
            row = rng.getrandbits(n - i - 1)
            for k, j in enumerate(range(i + 1, n)):
                if row >> k & 1:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
    else:
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < p:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
    return adj


def is_regular(adj, n):
    return len({adj[v].bit_count() for v in range(n)}) == 1


def coset_deficit(adj, n, y0, basis, cap_dim=22):
    """Minimo deficit sobre todos los lados del coset con |S| >= n/2."""
    k = len(basis)
    if k > cap_dim:
        return None
    full = (1 << n) - 1
    best = None
    best_size = 0
    grandes = 0
    for m in range(1 << k):
        y = y0
        mm, i = m, 0
        while mm:
            if mm & 1:
                y ^= basis[i]
            mm >>= 1
            i += 1
        for S in (y, full ^ y):
            size = S.bit_count()
            if size == 0 or 2 * size < n:
                continue
            grandes += 1
            dfc, c0, c1 = deficit(adj, S)
            assert dfc is not None, "lado del coset no todo-par: revisar el sistema"
            if best is None or dfc < best:
                best, best_size = dfc, size
    return {"dim_K": k, "lados_grandes": grandes,
            "deficit_min": best, "lado_del_min": best_size}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", type=int, nargs="+",
                    default=[32, 64, 128, 256, 512, 1024])
    ap.add_argument("--samples", type=int, default=40)
    ap.add_argument("--samples-big", type=int, default=12)
    ap.add_argument("--big-threshold", type=int, default=400)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    results = []
    t0 = time.time()

    def save():
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args), "segundos": round(time.time() - t0, 1),
                       "resultados": results}, fh, indent=1)

    print("familia        n   muestras  dimK_med  deficit: min mediana max  "
          "def/n_mediana  frac(def=0)")
    for p_label, p in (("p=1/2", 0.5), ("p=1/5", 0.2), ("p=logn/n", None)):
        for n in args.ns:
            reps = args.samples if n < args.big_threshold else args.samples_big
            defs, dims = [], []
            for _ in range(reps):
                pp = p if p is not None else min(0.9, (n.bit_length() + 1) / n)
                adj = random_graph_fast(n, pp, rng)
                if is_regular(adj, n):
                    continue
                rows, d = gallai_system(adj, n)
                y0, basis, rank = solve_and_kernel(rows, n, d)
                assert y0 is not None, "Gallai siempre soluble"
                rec = coset_deficit(adj, n, y0, basis)
                if rec is None:
                    continue
                defs.append(rec["deficit_min"])
                dims.append(rec["dim_K"])
            if not defs:
                continue
            defs.sort()
            dims.sort()
            rec = {"familia": f"aleatorio {p_label}", "n": n, "muestras": len(defs),
                   "dimK_mediana": dims[len(dims) // 2],
                   "deficit_min": defs[0],
                   "deficit_mediana": defs[len(defs) // 2],
                   "deficit_max": defs[-1],
                   "deficit_medio": round(sum(defs) / len(defs), 3),
                   "deficit_sobre_n_mediana": round(defs[len(defs) // 2] / n, 5),
                   "frac_deficit_cero": round(sum(1 for x in defs if x == 0) / len(defs), 3)}
            results.append(rec)
            save()
            print(f"aleatorio {p_label:8s} {n:5d} {len(defs):9d} {rec['dimK_mediana']:9d}"
                  f"  {rec['deficit_min']:9d} {rec['deficit_mediana']:7d}"
                  f" {rec['deficit_max']:4d}  {rec['deficit_sobre_n_mediana']:13.5f}"
                  f"  {rec['frac_deficit_cero']:11.3f}")

    save()
    print(f"\nguardado en {args.out}  ({round(time.time() - t0, 1)} s)")


if __name__ == "__main__":
    main()
