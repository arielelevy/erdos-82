"""Paso 0 de la rama del lift: hay espacio dentro del coset de Gallai?

Reformulacion (ver sesion 2026-07-30). Sobre F_2, con A la adyacencia (diagonal nula),
d_v = deg(v) mod 2 y D = diag(d), la condicion "V = V1 union V2 con ambos lados todo-par"
es EXACTAMENTE el sistema lineal

    (A + D) y = d ,      y = indicador de V1.

Es soluble siempre: (A+D)1 = 0, y para z en ker(A+D) vale
0 = z^T(A+D)z = z^T A z + sum d_v z_v = 0 + <d,z>, luego d perp ker, luego d en im.
Eso es Gallai. El conjunto de soluciones es un COSET completo

    Y = y0 + K ,   K = ker(A+D) ,   |Y| = 2^dim K

y todo elemento del coset es un vector 0/1 legitimo (sobre F_2 no se paga por ser
indicador: ahi muere la objecion que mato la ruta F_p).

Mod 4 pasa a ser un problema de LEVANTAMIENTO dentro de ese coset. Para y en Y y
V1 = supp(y), sea g_v = |N(v) cap V1| SOBRE Z. Gallai da g_v par para v en V1. El acarreo
es c_v = (g_v mod 4)/2 en F_2, y

    V1 induce todos los grados = 0 mod 4   <=>   c_v = 0 para todo v en V1.

Este script mide si hay libertad para conseguirlo:

  (a) DISTRIBUCION DE corank(A+D) sobre F_2. Si el corank es 1 salvo o(1) de los casos,
      el coset tiene un solo elemento efectivo (y0 y su complemento son la MISMA
      particion) y la rama de dos partes esta cerrada por conteo de dimensiones.
      Es Gauss-Jordan, escala lejos.

  (b) SATISFACIBILIDAD EXHAUSTIVA sobre el coset, para n chico: maximo numero de
      ecuaciones de acarreo satisfechas simultaneamente en V1 (y en V2), comparado con
      |V1|. Si el maximo alcanza |V1| el lift funciona y M_4 >= |V1| >= n/2 en esa
      instancia. Se compara contra M_4 exacto.

Salida incremental en resultados_funsearch/gallai_lift_corank.json.
"""
import argparse
import json
import os
import random
import time

OUT = "resultados_funsearch/gallai_lift_corank.json"


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


# --------------------------------------------------------------- algebra lineal F_2

def solve_and_kernel(rows, n, rhs):
    """Resuelve rows*y = rhs sobre F_2. Devuelve (y0, base_del_kernel) o (None, base).

    rows[v] es un entero cuyo bit u vale (A+D)_{v,u}. rhs es un entero (bit v = rhs_v).
    """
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
    # inconsistencia: fila nula en las primeras n columnas con rhs 1
    mask_n = (1 << n) - 1
    for i in range(len(aug)):
        if (aug[i] & mask_n) == 0 and (aug[i] >> n & 1):
            return None, None, r
    # solucion particular: variables libres en 0
    y0 = 0
    for col, i in pivot_of_col.items():
        if aug[i] >> n & 1:
            y0 |= 1 << col
    # base del kernel: una por columna libre
    free = [c for c in range(n) if c not in pivot_of_col]
    basis = []
    for fc in free:
        z = 1 << fc
        for col, i in pivot_of_col.items():
            if aug[i] >> fc & 1:
                z |= 1 << col
        basis.append(z)
    return y0, basis, r


def gallai_system(adj, n):
    """Filas de A + D sobre F_2, y el lado derecho d."""
    rows = []
    d = 0
    for v in range(n):
        dv = adj[v].bit_count() & 1
        rows.append(adj[v] ^ (dv << v))
        d |= dv << v
    return rows, d


# --------------------------------------------------------------- acarreo y M_4

def carry_unsat(adj, S):
    """Cuantos v en S violan |N(v) cap S| = 0 mod 4, y cuantos lo cumplen."""
    ok = bad = 0
    for v in bits(S):
        if (adj[v] & S).bit_count() % 4 == 0:
            ok += 1
        else:
            bad += 1
    return ok, bad


def all_even(adj, S):
    return all((adj[v] & S).bit_count() % 2 == 0 for v in bits(S))


def m4_exact(adj, n):
    """Mayor soporte inducido con todos los grados en un residuo comun mod 4."""
    best = 0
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
            best = s.bit_count()
    return best


def lift_scan(adj, n, y0, basis, cap_dim=20):
    """Recorre el coset y0 + span(basis) midiendo el acarreo en ambos lados."""
    k = len(basis)
    full = (1 << n) - 1
    if k > cap_dim:
        return {"dim_K": k, "recorrido": "omitido", "2^k": None}
    exitos = 0
    total = 0
    lift_max = 0        # lado mas grande con acarreo COMPLETAMENTE nulo
    lado_max = 0        # lado mas grande del coset (>= n/2 siempre existe)
    bad_min_grande = None   # minimo de ecuaciones violadas entre lados de tamano >= n/2
    ok_frac_max = 0.0   # mejor fraccion de acarreo satisfecho en un lado >= n/2
    for m in range(1 << k):
        y = y0
        mm = m
        i = 0
        while mm:
            if mm & 1:
                y ^= basis[i]
            mm >>= 1
            i += 1
        for S in (y, full ^ y):
            if S == 0:
                continue
            assert all_even(adj, S), "el coset debe dar lados todo-par"
            total += 1
            ok, bad = carry_unsat(adj, S)
            size = S.bit_count()
            lado_max = max(lado_max, size)
            if bad == 0:
                exitos += 1
                lift_max = max(lift_max, size)
            if 2 * size >= n:
                if bad_min_grande is None or bad < bad_min_grande:
                    bad_min_grande = bad
                ok_frac_max = max(ok_frac_max, ok / size)
    return {"dim_K": k, "recorrido": "exhaustivo", "2^k": 1 << k,
            "lados_evaluados": total, "lifts_exitosos": exitos,
            "lift_max": lift_max, "lado_max": lado_max,
            "acarreo_malo_min_lado_grande": bad_min_grande,
            "acarreo_ok_frac_max_lado_grande": round(ok_frac_max, 4)}


# --------------------------------------------------------------- familias

def random_graph(n, p, rng):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def is_twin_free(adj, n):
    seen = set()
    for v in range(n):
        a = adj[v]
        b = adj[v] | (1 << v)
        if a in seen or b in seen:
            return False
        seen.add(a)
        seen.add(b)
    return True


def is_regular(adj, n):
    ds = {adj[v].bit_count() for v in range(n)}
    return len(ds) == 1


def cycle(n):
    return [(1 << ((v + 1) % n)) | (1 << ((v - 1) % n)) for v in range(n)]


def complete(n):
    return [((1 << n) - 1) ^ (1 << v) for v in range(n)]


def hypercube(k):
    n = 1 << k
    adj = [0] * n
    for v in range(n):
        for b in range(k):
            adj[v] |= 1 << (v ^ (1 << b))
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


# --------------------------------------------------------------- main

def part_a(args, rng, results, save):
    """Distribucion de corank(A+D) a escala."""
    print("=== (a) corank(A+D) sobre F_2 ===")
    print("familia            n   muestras  corank: min  mediana  max   "
          "frac(corank=1)  frac(corank>=3)")
    for p_label, p in (("p=1/2", 0.5), ("p=1/5", 0.2), ("p=log n/n", None)):
        for n in args.corank_n:
            coranks = []
            tf = 0
            for _ in range(args.samples):
                pp = p if p is not None else min(0.9, (n.bit_length() + 1) / n)
                adj = random_graph(n, pp, rng)
                if args.twin_free_only and not is_twin_free(adj, n):
                    continue
                if is_regular(adj, n):
                    continue
                tf += 1
                rows, d = gallai_system(adj, n)
                y0, basis, rank = solve_and_kernel(rows, n, d)
                assert y0 is not None, "Gallai debe ser soluble siempre"
                coranks.append(n - rank)
            if not coranks:
                continue
            coranks.sort()
            rec = {
                "parte": "a", "familia": f"aleatorio {p_label}", "n": n,
                "muestras": len(coranks),
                "corank_min": coranks[0],
                "corank_mediana": coranks[len(coranks) // 2],
                "corank_max": coranks[-1],
                "frac_corank_1": sum(1 for c in coranks if c == 1) / len(coranks),
                "frac_corank_ge3": sum(1 for c in coranks if c >= 3) / len(coranks),
                "corank_medio": sum(coranks) / len(coranks),
            }
            results.append(rec)
            save()
            print(f"aleatorio {p_label:9s} {n:4d} {len(coranks):9d}"
                  f"   {rec['corank_min']:4d} {rec['corank_mediana']:8d}"
                  f" {rec['corank_max']:5d}   {rec['frac_corank_1']:12.3f}"
                  f"  {rec['frac_corank_ge3']:14.3f}")

    print("\nfamilias estructuradas:")
    fams = [("ciclo C_n", cycle), ("completo K_n", complete)]
    for name, fn in fams:
        for n in (8, 12, 16, 24, 32, 48, 64):
            adj = fn(n)
            rows, d = gallai_system(adj, n)
            y0, basis, rank = solve_and_kernel(rows, n, d)
            rec = {"parte": "a", "familia": name, "n": n, "corank": n - rank}
            results.append(rec)
            print(f"  {name:14s} n={n:3d}  corank={n - rank}")
    for k in (3, 4, 5, 6):
        adj = hypercube(k)
        n = 1 << k
        rows, d = gallai_system(adj, n)
        y0, basis, rank = solve_and_kernel(rows, n, d)
        results.append({"parte": "a", "familia": f"hipercubo Q_{k}", "n": n,
                        "corank": n - rank})
        print(f"  hipercubo Q_{k}   n={n:3d}  corank={n - rank}")
    for q in (13, 17, 29, 37, 53):
        adj = paley(q)
        rows, d = gallai_system(adj, q)
        y0, basis, rank = solve_and_kernel(rows, q, d)
        results.append({"parte": "a", "familia": f"Paley {q}", "n": q,
                        "corank": q - rank})
        print(f"  Paley {q:2d}       n={q:3d}  corank={q - rank}")
    save()


def part_b(args, rng, results, save):
    """Satisfacibilidad exhaustiva del acarreo sobre el coset, n chico."""
    print("\n=== (b) lift exhaustivo sobre el coset ===")
    print("familia          n  dimK    2^k  lado_max  lift_max  malo_min  ok_frac  M_4")
    for n in args.lift_n:
        for p_label, p in (("p=1/2", 0.5), ("p=1/5", 0.2)):
            for rep in range(args.lift_reps):
                adj = random_graph(n, p, rng)
                if is_regular(adj, n):
                    continue
                rows, d = gallai_system(adj, n)
                y0, basis, rank = solve_and_kernel(rows, n, d)
                rec = {"parte": "b", "familia": f"aleatorio {p_label}", "n": n,
                       "rep": rep, "corank": n - rank}
                rec.update(lift_scan(adj, n, y0, basis, args.cap_dim))
                if n <= args.m4_limit:
                    rec["M_4"] = m4_exact(adj, n)
                results.append(rec)
                save()
                print(f"aleatorio {p_label:6s} {n:3d} {rec['dim_K']:5d}"
                      f" {str(rec.get('2^k')):6s} {rec.get('lado_max', -1):9d}"
                      f" {rec.get('lift_max', -1):9d}"
                      f" {str(rec.get('acarreo_malo_min_lado_grande')):9s}"
                      f" {rec.get('acarreo_ok_frac_max_lado_grande', -1):7.3f}"
                      f" {rec.get('M_4', -1):4d}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corank-n", type=int, nargs="+",
                    default=[8, 12, 16, 24, 32, 48, 64, 96, 128, 200])
    ap.add_argument("--samples", type=int, default=200)
    ap.add_argument("--lift-n", type=int, nargs="+", default=[8, 10, 12, 14, 16])
    ap.add_argument("--lift-reps", type=int, default=6)
    ap.add_argument("--m4-limit", type=int, default=16)
    ap.add_argument("--cap-dim", type=int, default=20)
    ap.add_argument("--twin-free-only", action="store_true", default=True)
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

    part_a(args, rng, results, save)
    part_b(args, rng, results, save)
    save()
    print(f"\nguardado en {args.out}  ({round(time.time() - t0, 1)} s)")


if __name__ == "__main__":
    main()
