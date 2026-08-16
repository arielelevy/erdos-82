"""Que w sostienen la vara: Sigma = sum_w C(k,w) sqrt(Lambda_w) contra 1,947^k.

Objetivo: convertir "probar la vara" en un enunciado LOCALIZADO — sobre que w hay que
probar algo, y que cota exactamente.
"""
import math
from math import comb, log2

# perfil medido, gnp k=7 (mediana por celda; w = 0..7)
LAM7 = [0.26, 0.01, 0.00, 0.00, 0.02, 0.21, 0.67, 1.0]
NORESU7 = [False, True, True, True, True, False, False, False]   # w1,w2,w3,w4 con noresu
K = 7

print("1. DE DONDE SALE Sigma: aporte por w  (gnp, k=7, perfil medido)")
print("=" * 74)
print(f"{'w':>3} {'C(k,w)':>8} {'Lam_w':>7} {'sqrt':>7} {'aporte':>9} {'% de Sigma':>11} {'noresu':>7}")
ap = [comb(K, w) * math.sqrt(LAM7[w]) for w in range(K + 1)]
S = sum(ap)
for w in range(K + 1):
    print(f"{w:>3} {comb(K,w):>8} {LAM7[w]:>7.2f} {math.sqrt(LAM7[w]):>7.3f} "
          f"{ap[w]:>9.2f} {ap[w]/S*100:>10.1f}% {str(NORESU7[w]):>7}")
print(f"\n  Sigma = {S:.2f}   Sigma^(1/k) = {S**(1/K):.4f}   (trivial 2^k = {2**K})")

print()
print("2. QUE PASA SI LAS CELDAS SIN RESOLVER SE REEMPLAZAN POR 1 (lo que hace el codigo)")
print("=" * 74)
ap_r = [comb(K, w) * (1.0 if NORESU7[w] else math.sqrt(LAM7[w])) for w in range(K + 1)]
Sr = sum(ap_r)
print(f"  Sigma con reemplazo = {Sr:.2f}   Sigma^(1/k) = {Sr**(1/K):.4f}")
print(f"  el reemplazo agrega {Sr-S:.1f} sobre {S:.1f}  ->  x{Sr/S:.2f} en Sigma, "
      f"+{(Sr**(1/K))/(S**(1/K))-1:.1%} en Sigma^(1/k)")
print(f"  y los w sin resolver son w = {[w for w in range(K+1) if NORESU7[w]]},")
print(f"  que en el perfil REAL aportan solo {sum(ap[w] for w in range(K+1) if NORESU7[w])/S*100:.1f}% de Sigma")
print("  -> las celdas que NO se resuelven son las de Lambda ~ 0, o sea las que MAS")
print("     cancelan. El estimador no las ve JUSTAMENTE porque la cancelacion es fuerte,")
print("     y el codigo les asigna 1 = no-cancelacion. Se pierde lo mejor que hay.")

print()
print("3. QUE HABRIA QUE PROBAR, Y DONDE — el enunciado localizado")
print("=" * 74)
print("  Requisito: Sigma <= VARA^k. Con Lambda_w <= 1 (probado) los w altos ya se pagan")
print("  solos porque C(k,w) es chico. El peso esta en los w MEDIOS.")
print()
for k in (7, 20, 50, 100):
    VARA = 2 ** (1 - 0.0356 / 0.5356)          # la de T1
    # si todos los w altos (w >= k/2) se acotan por 1 y los medios por eps^(k-w):
    # busco el eps mas grande que todavia cierra
    lo, hi = 0.0, 1.0
    for _ in range(60):
        eps = (lo + hi) / 2
        S = sum(comb(k, w) * min(1.0, eps ** (k - w)) for w in range(k + 1))
        if S <= VARA ** k: lo = eps
        else: hi = eps
    print(f"  k={k:>4}: basta probar  sqrt(Lambda_w) <= eps^(k-w)  con  eps <= {lo:.4f}"
          f"   (o sea rho_eff <= {lo:.4f})")
print()
print("  ⚠ Y el limite k -> infinito de esa cota es lo que hay que mirar:")
ks = [7, 20, 50, 100, 200, 400]
prev = None
for k in ks:
    VARA = 2 ** (1 - 0.0356 / 0.5356)
    lo, hi = 0.0, 1.0
    for _ in range(60):
        eps = (lo + hi) / 2
        S = sum(comb(k, w) * min(1.0, eps ** (k - w)) for w in range(k + 1))
        if S <= VARA ** k: lo = eps
        else: hi = eps
    d = "" if prev is None else f"  (delta {lo-prev:+.5f})"
    print(f"     k={k:>4}  eps_max = {lo:.5f}{d}")
    prev = lo
