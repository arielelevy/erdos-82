"""El enunciado MINIMO que prueba la vara.

Sum_w C(k,w) sqrt(Lam_w) <= VARA^k.  Con Lam_w <= 1 (probado) se puede dejar LIBRE una
franja de w y pedir cancelacion solo en el resto. Que franja se puede regalar, y cuanta
cancelacion hace falta en el resto?
"""
import math
from math import comb, log2

VARA_T1 = 2 ** (1 - 0.0356 / 0.5356)      # 1,90995
VARA_T2 = 2 ** (1 - 0.0224 / 0.5224)      # 1,94143


def eps_max(k, libre_lo, libre_hi, vara):
    """libre_lo/hi: fracciones de k donde se deja Lam_w = 1 (sin probar nada).
    Devuelve el mayor eps tal que sqrt(Lam_w) <= eps^{k-w} en el resto cierra."""
    w_lo = int(libre_lo * k); w_hi = int(libre_hi * k)
    libre = sum(comb(k, w) for w in range(k + 1) if w <= w_lo or w >= w_hi)
    if libre > vara ** k:
        return None                       # la franja libre sola ya se pasa
    lo, hi = 0.0, 1.0
    for _ in range(80):
        e = (lo + hi) / 2
        S = libre + sum(comb(k, w) * min(1.0, e ** (k - w))
                        for w in range(k + 1) if w_lo < w < w_hi)
        if S <= vara ** k: lo = e
        else: hi = e
    return lo


print("CUANTA FRANJA SE PUEDE REGALAR, Y CUANTA CANCELACION HACE FALTA EN EL RESTO")
print(f"(T1: vara {VARA_T1:.5f})")
print()
print(f"{'w libres':>26} {'k=20':>9} {'k=50':>9} {'k=100':>9} {'k=200':>9}")
casos = [
    ("nada libre", 0.0, 1.01),
    ("w <= 0,1k", 0.1, 1.01),
    ("w >= 0,9k", 0.0, 0.90),
    ("w<=0,1k y w>=0,9k", 0.1, 0.90),
    ("w<=0,2k y w>=0,8k", 0.2, 0.80),
    ("w<=0,3k y w>=0,7k", 0.3, 0.70),
]
for nombre, a, b in casos:
    fila = []
    for k in (20, 50, 100, 200):
        e = eps_max(k, a, b, VARA_T1)
        fila.append("IMPOSIBLE" if e is None else f"{e:.4f}")
    print(f"{nombre:>26} " + " ".join(f"{x:>9}" for x in fila))

print()
print("LECTURA")
print("=" * 74)
print("  'nada libre' da eps = VARA-1 = 0,90995 exacto y constante en k, porque")
print("  sum_w C(k,w) eps^{k-w} = (1+eps)^k identicamente.")
print()
print("  Regalar los w ALTOS es CARO: ahi Lam_w -> 1 de verdad (medido 0,67 y 1,00 en")
print("  w = k-1, k) y ademas C(k,w) todavia pesa. Regalar los w BAJOS es BARATO.")
print()
print("  ⚠ Y lo que esto dice del enunciado a probar: NO hace falta una cota uniforme en w.")
print("  Basta cancelacion en la franja media, que es exactamente donde el perfil medido")
print("  YA la tiene (Lam_w ~ 0 en w medios) y exactamente donde el estimador NO resuelve.")

print()
print("EL ENUNCIADO MINIMO, ESCRITO")
print("=" * 74)
k = 100
for nombre, a, b in casos[:4]:
    e = eps_max(k, a, b, VARA_T1)
    if e is None:
        print(f"  {nombre:>22}: IMPOSIBLE — la franja libre sola supera la vara")
    else:
        print(f"  {nombre:>22}: basta  rho_eff(w) <= {e:.4f}  en la franja controlada")
