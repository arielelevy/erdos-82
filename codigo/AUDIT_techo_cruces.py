"""AUDITORIA independiente del reclamo del referee sobre B11 (techo 1,3 sqrt m).

Objetos, definidos sin ambiguedad:
  p_eq(y)  = P(G(y,1/2) es regular)  (probabilidad de que el inducido sea regular)
  N_y      = C(m,y) * p_eq(y)        (primer momento en G(m,1/2) / perfil PLANO)
  PISO     = sqrt(C(m,y))            (piso de fluctuacion L2 de Phi; el blanco de (P-2'))

  CRUCE A (Fourier / L2):  N_y >= sqrt(C(m,y))  <=>  C(m,y)*p_eq^2 >= 1
  CRUCE B (primer momento): N_y >= 1            <=>  C(m,y)*p_eq   >= 1

Se calcula p_eq de tres formas y se cruzan:
  (1) EXACTO por enumeracion de grafos regulares etiquetados (DP con memo), y <= 12
  (2) formula del repo (R1_switchings.py:112): 2*sum_{d: yd par} b_d^y, b_d=C(y-1,d)/2^{y-1}
  (3) LCLT exacto con covarianza Sigma=(1/4)[(y-2)I+J] y correccion de red 2
"""
import math
from functools import lru_cache

# ---------------------------------------------------------------- (1) EXACTO
def num_graphs_degseq(deg):
    """# de grafos simples etiquetados con secuencia de grados deg (tupla)."""
    @lru_cache(maxsize=None)
    def rec(ds):
        ds = tuple(sorted(ds, reverse=True))
        if not ds:
            return 1
        if ds[0] == 0:
            return 1 if all(d == 0 for d in ds) else 0
        if sum(ds) % 2:
            return 0
        # tomar el vertice de mayor grado, elegir sus d vecinos entre el resto
        d0 = ds[0]
        rest = ds[1:]
        n = len(rest)
        if d0 > n:
            return 0
        total = 0
        # enumerar subconjuntos de tamano d0 del resto
        for mask in range(1 << n):
            if bin(mask).count("1") != d0:
                continue
            nd = list(rest)
            ok = True
            for i in range(n):
                if mask >> i & 1:
                    nd[i] -= 1
                    if nd[i] < 0:
                        ok = False
                        break
            if ok:
                total += rec(tuple(nd))
        return total
    return rec(tuple(deg))


def p_eq_exacto(y):
    tot = 0
    for d in range(y):
        if (y * d) % 2:
            continue
        tot += num_graphs_degseq([d] * y)
    return tot / 2.0 ** (y * (y - 1) // 2)


# ---------------------------------------------------------------- (2) repo
def p_eq_repo(y):
    b = [math.comb(y - 1, d) / 2.0 ** (y - 1) for d in range(y)]
    return 2 * sum(b[d] ** y for d in range(y) if (y * d) % 2 == 0)


# ---------------------------------------------------------------- (3) LCLT
def log_p_eq_lclt(y):
    """log p_eq via LCLT multivariado. Sigma = (1/4)[(y-2)I + J], red de covolumen 2."""
    if y < 4:
        return math.log(max(p_eq_exacto(y), 1e-300))
    # log[ 2 * (2pi)^{-y/2} * 2^y * (y-2)^{-(y-1)/2} * (2y-2)^{-1/2} ]
    c = (math.log(2.0) + y * math.log(2.0) - (y / 2) * math.log(2 * math.pi)
         - ((y - 1) / 2) * math.log(y - 2) - 0.5 * math.log(2 * y - 2))
    # sumar sobre d admisibles (y*d par) el factor exp(-2*y*delta^2/(y-1))
    s = 0.0
    mu = (y - 1) / 2.0
    for d in range(y):
        if (y * d) % 2:
            continue
        s += math.exp(-2.0 * y * (d - mu) ** 2 / (y - 1))
    return c + math.log(s)


def log_p_eq(y):
    return log_p_eq_lclt(y)


def log_comb(m, y):
    return (math.lgamma(m + 1) - math.lgamma(y + 1) - math.lgamma(m - y + 1))


# ---------------------------------------------------------------- cruces
def cruce(m, alpha, pe=log_p_eq):
    """mayor y con log C(m,y) * alpha_coef ... resuelve  log C + alpha*log p_eq >= 0
       alpha=1 -> primer momento (N_y>=1);  alpha=2 -> piso L2 (N_y>=sqrt(C))"""
    best = None
    lo, hi = 4, m - 1
    for y in range(4, min(m, 200000)):
        v = log_comb(m, y) + alpha * pe(y)
        if v >= 0:
            best = y
        elif best is not None and y > 8:
            break
    return best


if __name__ == "__main__":
    print("=== VALIDACION de p_eq: exacto vs repo vs LCLT ===")
    print(f"{'y':>3} {'exacto':>13} {'repo':>13} {'r/e':>7} {'LCLT':>13} {'L/e':>7}")
    for y in range(4, 11):
        pe = p_eq_exacto(y)
        pr = p_eq_repo(y)
        pl = math.exp(log_p_eq_lclt(y))
        print(f"{y:>3} {pe:>13.6e} {pr:>13.6e} {pr/pe:>7.3f} {pl:>13.6e} {pl/pe:>7.3f}")

    print("\n=== CRUCE A (piso L2 de Fourier): C(m,y)*p_eq^2 >= 1 ===")
    print(f"{'m':>8} {'y*_exacto':>10} {'/sqrt(m)':>9} {'y*_LCLT':>9} {'/sqrt(m)':>9}")
    for m in (20, 24, 28, 30):
        ya = cruce(m, 2, lambda y: math.log(max(p_eq_exacto(y), 1e-300)) if y <= 12
                   else log_p_eq_lclt(y))
        yl = cruce(m, 2, log_p_eq_lclt)
        print(f"{m:>8} {ya:>10} {ya/math.sqrt(m):>9.3f} {yl:>9} {yl/math.sqrt(m):>9.3f}")
    for m in (256, 1024, 4096, 100000, 1000000):
        yl = cruce(m, 2, log_p_eq_lclt)
        print(f"{m:>8} {'-':>10} {'-':>9} {yl:>9} {yl/math.sqrt(m):>9.3f}")

    print("\n=== CRUCE B (primer momento): C(m,y)*p_eq >= 1 ===")
    print(f"{'m':>8} {'y*':>8} {'/sqrt(m)':>9} {'/m^(2/3)':>9}")
    for m in (20, 24, 28, 30, 80, 256, 1024, 4096, 100000, 1000000):
        y = cruce(m, 1, log_p_eq_lclt)
        print(f"{m:>8} {y:>8} {y/math.sqrt(m):>9.3f} {y/m**(2/3):>9.3f}")

    print("\n=== exponente empirico del CRUCE B (regresion log-log) ===")
    ms = [256, 1024, 4096, 16384, 65536, 262144, 1000000]
    ys = [cruce(m, 1, log_p_eq_lclt) for m in ms]
    import statistics
    xs = [math.log(m) for m in ms]
    ls = [math.log(v) for v in ys]
    mx, my_ = statistics.mean(xs), statistics.mean(ls)
    b = sum((x - mx) * (l - my_) for x, l in zip(xs, ls)) / sum((x - mx) ** 2 for x in xs)
    print(f"  pendiente = {b:.4f}   (2/3 = 0.6667, 1/2 = 0.5)")
    for m, v in zip(ms, ys):
        print(f"    m={m:>8}  y*={v:>7}   y*/m^(2/3)={v/m**(2/3):.4f}")

    print("\n=== exponente empirico del CRUCE A ===")
    ys2 = [cruce(m, 2, log_p_eq_lclt) for m in ms]
    ls2 = [math.log(v) for v in ys2]
    my2 = statistics.mean(ls2)
    b2 = sum((x - mx) * (l - my2) for x, l in zip(xs, ls2)) / sum((x - mx) ** 2 for x in xs)
    print(f"  pendiente = {b2:.4f}")
    for m, v in zip(ms, ys2):
        print(f"    m={m:>8}  y*={v:>7}   y*/sqrt(m)={v/math.sqrt(m):.4f}")
