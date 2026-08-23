"""LA COTA DE SILLA para el Krawtchouk normalizado, y su verificacion.

|K_n^{(M)}(m)/C(M,n)| = |[z^n](1-z)^m(1+z)^{M-m}| / C(M,n).
Silla de f(z) = (1-z)^m (1+z)^{M-m} z^{-n}:   -m/(1-z) + (M-m)/(1+z) - n/z = 0.
Cota: |[z^n] ...| <= |f(z*)| * (factor de silla). Se usa la forma cruda
      cota(M,n,m) = |(1-z*)^m (1+z*)^{M-m} z*^{-n}|  y se compara con el exacto.
Con m = n = M/2 la silla es z* = i y la cota da sqrt(M) 2^{-M/2}, o sea TASA 1/2.

CRITERIOS PREFIJADOS
 (S-1) la cota tiene que DOMINAR al exacto en todas las celdas (si no, esta mal derivada).
 (S-2) y no ser vacua: cociente cota/exacto acotado, no creciendo exponencialmente.
 (S-3) el caso central m=n=M/2 tiene que dar tasa -> 1/2.
"""
import cmath
from math import comb, sqrt

def kraw(M, n, m):
    return sum((-1)**j * comb(m, j) * comb(M-m, n-j) for j in range(n+1))

def silla(M, n, m):
    """resuelve -m/(1-z) + (M-m)/(1+z) - n/z = 0 -> cuadratica en z"""
    # multiplicando por z(1-z)(1+z):  -m z(1+z) + (M-m) z(1-z) - n(1-z^2) = 0
    # => z^2(-m - (M-m) + n) + z(-m + (M-m)) - n = 0
    A = -m - (M-m) + n
    B = -m + (M-m)
    C = -n
    if A == 0:
        return None
    d = cmath.sqrt(B*B - 4*A*C)
    return [(-B+d)/(2*A), (-B-d)/(2*A)]

print(f"{'M':>4} {'n':>4} {'m':>4} {'|K|/C exacto':>14} {'cota silla':>13} {'domina':>7} {'coc':>8}")
ok = True; peor = 0.0
for M in (12, 16, 20, 24, 32):
    for n in (M//4, M//3, M//2):
        for m in (2, M//4, M//2):
            if not (0 < n < M and 0 < m < M): continue
            ex = abs(kraw(M, n, m))/comb(M, n)
            zs = silla(M, n, m)
            if zs is None: continue
            best = None
            for z in zs:
                if abs(z) < 1e-9: continue
                v = abs((1-z)**m * (1+z)**(M-m) * z**(-n))/comb(M, n)
                best = v if best is None else min(best, v)
            if best is None: continue
            dom = ex <= best*(1+1e-9)
            ok &= dom
            if ex > 0: peor = max(peor, best/ex)
            if m in (2, M//2) and n in (M//4, M//2):
                print(f"{M:>4} {n:>4} {m:>4} {ex:>14.6e} {best:>13.6e} "
                      f"{'si' if dom else 'NO':>7} {(best/ex if ex>0 else float('inf')):>8.1f}")
print()
print(f"(S-1) la cota domina en todas: {ok}")
print(f"(S-2) peor cociente cota/exacto: {peor:.1f}")
print()
print("(S-3) el caso central m = n = M/2:")
print(f"{'M':>5} {'|K|/C':>13} {'sqrt(M) 2^-M/2':>15} {'tasa exacta':>12} {'silla z*':>16}")
for M in (16, 32, 64, 128, 256):
    n = m = M//2
    ex = abs(kraw(M, n, m))/comb(M, n)
    pred = sqrt(M) * 2.0**(-M/2)
    zs = silla(M, n, m)
    print(f"{M:>5} {ex:>13.4e} {pred:>15.4e} {ex**(2.0/M):>12.6f} "
          f"{str(complex(round(zs[0].real,4), round(zs[0].imag,4))):>16}")
