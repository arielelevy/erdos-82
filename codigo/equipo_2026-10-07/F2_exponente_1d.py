"""F2 — Lema 1-D del exponente de la cota de ancho modular.

Enunciado que se certifica numéricamente (la prueba analítica va en la nota):
  Sea Q un grafo con k vértices y a, b en [0,1]^k con
     sum_{i in I} a_i <= 1  para todo independiente I de Q,
     sum_{i in C} b_i <= 1  para todo clique C de Q.
  Sea x_i = a_i b_i, S_t = {i : x_i > t}. Entonces hom(Q[S_t]) < 1/t, luego
     N(t) := |S_t| <= min(k, R(h,h) - 1),  h = ceil(1/t),  R(h,h) <= C(2h-2, h-1).
  Con M = max x_i y delta = 1 - M >= max_{i != 1} x_i:
     sum_i x_i^p <= (1-delta)^p + J_k(delta),   J_k(delta) = int_0^delta p t^{p-1} N_k(t) dt,
  y si M <= 1/2, sum_i x_i^p <= J_k(1/2).
  Criterio suficiente:  sup_{delta in (0,1/2]} [ J_k(delta) + (1-delta)^p ] <= 1.
  p*(k) := el menor p que lo cumple (bisección); se compara con log2(k) (C1).

Salida: tabla k, p*(k), log2 k, ln k / ln ln k, y el cociente p*/log2 k.
"""
import math, sys, json

def R_up(h):
    """Cota superior de Erdős–Szekeres: R(h,h) <= C(2h-2, h-1)."""
    if h <= 1:
        return 1
    return math.comb(2 * h - 2, h - 1)

def breakpoints(k):
    """Intervalos (1/h, 1/(h-1)] con N_k constante = min(k, R_up(h)-1), h >= 2.
    Devuelve lista de (lo, hi, N) hasta que N alcanza k (debajo, N = k constante)."""
    out = []
    h = 2
    while True:
        lo, hi = 1.0 / h, 1.0 / (h - 1)
        N = float(min(k, R_up(h) - 1))
        out.append((lo, hi, N))
        if N >= k:
            break
        h += 1
    # debajo de lo, N = k hasta t = 0
    return out

def J(k, p, delta, bps):
    """J_k(delta) = int_0^delta p t^{p-1} N_k(t) dt, N_k escalonada."""
    tot = 0.0
    last_lo = None
    for lo, hi, N in bps:
        a, b = lo, min(hi, delta)
        if b > a:
            tot += N * (b ** p - a ** p)
        last_lo = lo
    # tramo (0, last_lo] con N = k
    b = min(last_lo, delta)
    if b > 0:
        tot += float(k) * (b ** p)
    return tot

def worst(k, p, bps, grid=4000):
    """max sobre delta en (0, 1/2] de J_k(delta) + (1-delta)^p - 1."""
    deltas = set()
    for i in range(1, grid + 1):
        deltas.add(0.5 * i / grid)
    for lo, hi, N in bps:
        for d in (lo, hi):
            if 0 < d <= 0.5:
                deltas.add(d)
                deltas.add(min(0.5, d * 1.000001))
                deltas.add(d * 0.999999)
    best = -1e9
    for d in deltas:
        if d <= 0:
            continue
        v = J(k, p, d, bps) + (1 - d) ** p - 1
        if v > best:
            best = v
    return best

def p_star(k, tol=1e-3):
    bps = breakpoints(k)
    lo, hi = 1.0, 4.0
    while worst(k, hi, bps) > 0:
        lo, hi = hi, hi * 2
        if hi > 1e6:
            return float('inf')
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if worst(k, mid, bps) > 0:
            lo = mid
        else:
            hi = mid
        if hi - lo < tol:
            break
    return hi

if __name__ == "__main__":
    ks = [4, 5, 6, 8, 10, 16, 32, 64, 128, 256, 1024, 4096, 2**16, 2**20, 2**30,
          2**50, 2**100, 2**200, 2**400, 2**800, 2**1000]
    rows = []
    print(f"{'k':>12} {'p*(k)':>9} {'log2 k':>9} {'lnk/lnlnk':>10} {'p*/log2k':>9} {'p*/(lnk/lnlnk)':>14}")
    for k in ks:
        ps = p_star(k)
        l2 = math.log2(k)
        lnk = math.log(k)
        r = lnk / math.log(lnk) if lnk > 1 else float('nan')
        rows.append(dict(k_log2=l2, p_star=ps, log2k=l2, lnk_lnlnk=r))
        kstr = f"2^{int(round(l2))}" if k > 10**6 else str(k)
        print(f"{kstr:>12} {ps:9.3f} {l2:9.3f} {r:10.3f} {ps/l2:9.3f} {ps/r:14.3f}", flush=True)
    with open("codigo/equipo_2026-10-07/F2_resultados/exponente_1d.json", "w") as f:
        json.dump(rows, f, indent=1)
