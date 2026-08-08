# Verificacion numerica del Lema W1 (caso w=1 en el slice, nota R2_w1_slice_2026-08-08.md):
#   X ~ Hyp(M, D, Y), beta = |1 - 2D/M|, Y <= M/8:
#   |E[(-1)^X]|  <=  e*sqrt(Y) * exp(Y^2/(M-Y)) * max(beta, sqrt(2Y/M))^Y
# El valor exacto se computa con enteros (sin cancelacion):
#   E[(-1)^X] = sum_j (-1)^j C(D,j) C(M-D, Y-j) / C(M,Y)   (Krawtchouk normalizado)
# Reporta violaciones y el ratio de ajuste |E| / beta^Y (cuan ceñida es la cota).
import math
from fractions import Fraction

def phi_exact(M, D, Y):
    num = sum((-1)**j * math.comb(D, j) * math.comb(M - D, Y - j)
              for j in range(max(0, Y - (M - D)), min(D, Y) + 1))
    return Fraction(num, math.comb(M, Y))

def bound(M, D, Y):
    beta = abs(1 - 2 * D / M)
    base = max(beta, math.sqrt(2 * Y / M))
    return math.e * math.sqrt(Y) * math.exp(Y * Y / (M - Y)) * base ** Y

if __name__ == '__main__':
    viol = 0; ntest = 0
    worst_ratio = 0.0; worst = None   # max |E|/cota (debe ser <= 1)
    tight = []                        # (|E|/beta^Y) en regimen A, para ver el ajuste
    for M in (48, 100, 200, 400, 1000):
        for delta_pct in range(5, 51, 5):
            D = round(M * delta_pct / 100)
            for Y in range(3, 17):
                if Y > M // 8:
                    continue
                ntest += 1
                phi = abs(float(phi_exact(M, D, Y)))
                b = bound(M, D, Y)
                r = phi / b if b > 0 else float('inf')
                if r > worst_ratio:
                    worst_ratio = r; worst = (M, D, Y, phi, b)
                if phi > b + 1e-15:
                    viol += 1
                beta = abs(1 - 2 * D / M)
                if beta ** 2 >= 2 * Y / M and beta > 0:
                    tight.append(phi / beta ** Y)
    print(f"tests={ntest}  violaciones={viol}")
    M, D, Y, phi, b = worst
    print(f"peor cociente |E|/cota = {worst_ratio:.4f}  en (M={M}, D={D}, Y={Y}): |E|={phi:.3e}, cota={b:.3e}")
    print(f"ajuste en regimen A: |E|/beta^Y  min={min(tight):.3f}  max={max(tight):.3f}  (n={len(tight)})")
