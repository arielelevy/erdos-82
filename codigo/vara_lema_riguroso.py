"""LEMA RIGUROSO: |K_n^{(M)}(m)| <= (2^M/pi) B((m+1)/2, (M-m+1)/2), uniforme en n.

PRUEBA (elemental, sin asintotica):
  K_n^{(M)}(m) = [z^n](1-z)^m (1+z)^{M-m}
               = (1/2pi) int_{-pi}^{pi} (1-e^{i t})^m (1+e^{i t})^{M-m} e^{-i n t} dt
  En |z| = 1:  |1 - e^{it}| = 2|sin(t/2)|,  |1 + e^{it}| = 2|cos(t/2)|.
  Desigualdad triangular:
      |K| <= (2^M / 2pi) int_{-pi}^{pi} |sin(t/2)|^m |cos(t/2)|^{M-m} dt
           = (2^M / pi)  int_{-pi/2}^{pi/2} |sin u|^m |cos u|^{M-m} du      (u = t/2)
           = (2^{M+1}/pi) int_0^{pi/2} sin^m u cos^{M-m} u du
           = (2^M / pi) B((m+1)/2, (M-m+1)/2).                              QED

COROLARIO (caso central m = M/2), por Stirling:
      B((M/2+1)/2,(M/2+1)/2)/... -> |K/C(M,M/2)| <= C sqrt(M) 2^{-M/2},  tasa 1/2.

CRITERIOS PREFIJADOS
 (R-1) la cota debe DOMINAR el |K| exacto en TODA celda. Un solo fallo la tumba.
 (R-2) y no ser vacua: cociente cota/exacto acotado.
 (R-3) el corolario: (cota/C)^{2/M} en el caso central debe tender a 1/2.
"""
from math import comb, lgamma, log, exp, pi, sqrt

def kraw(M, n, m):
    return sum((-1)**j * comb(m, j) * comb(M-m, n-j) for j in range(n+1))

def cota_log(M, m):
    """log de (2^M/pi) B((m+1)/2,(M-m+1)/2)"""
    return (M*log(2) - log(pi) + lgamma((m+1)/2) + lgamma((M-m+1)/2)
            - lgamma(M/2 + 1))

print("(R-1)+(R-2): la cota contra el exacto, sobre TODOS los n")
print(f"{'M':>4} {'m':>4} {'max_n |K|':>14} {'cota':>14} {'domina':>7} {'coc':>7}")
ok = True; peor = 0.0
for M in (8, 12, 16, 20, 24, 28, 32):
    for m in (1, 2, M//4, M//2, 3*M//4, M-1):
        if not (0 < m < M): continue
        mx = max(abs(kraw(M, n, m)) for n in range(M+1))
        c = exp(cota_log(M, m))
        dom = mx <= c*(1+1e-9); ok &= dom
        if mx > 0: peor = max(peor, c/mx)
        if m in (2, M//2, M-1) and M in (12, 24, 32):
            print(f"{M:>4} {m:>4} {mx:>14.6e} {c:>14.6e} {'si' if dom else 'NO':>7} "
                  f"{(c/mx if mx else float('inf')):>7.2f}")
print(f"\n(R-1) domina en TODAS: {ok}")
print(f"(R-2) peor cociente cota/exacto: {peor:.2f}")

print("\n(R-3) corolario, caso central m = M/2: (cota/C(M,M/2))^{2/M} -> 1/2 ?")
print(f"{'M':>6} {'cota/C':>14} {'tasa':>10} {'sqrt(M)2^-M/2':>15}")
for M in (16, 32, 64, 128, 256, 512, 1024):
    m = M//2
    lc = cota_log(M, m) - (lgamma(M+1) - 2*lgamma(M/2+1))
    print(f"{M:>6} {exp(lc):>14.4e} {exp(lc*2/M):>10.6f} {sqrt(M)*2.0**(-M/2):>15.4e}")
print("\n  ⟹ la tasa de la COTA tiende a 1/2 = 0,5, y la vara de T2 es 0,94143.")
