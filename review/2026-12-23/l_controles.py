"""Controles de L: constantes de ScaleCB.choose, far_constants y la cadena de extracción.

Aritmética elemental con las fórmulas leídas en el Lean. No prueba ningún teorema: comprueba que las
fórmulas transcriptas cumplen las desigualdades que el Lean pide y muestra la altura de la torre.
"""
from math import ceil, exp, log, log2

LN2 = log(2)
fallas = 0


def chequear(nombre, ok):
    global fallas
    fallas += not ok
    print(("OK    " if ok else "FALLA ") + nombre)


# 1. choose_sparse (Part009:1140), con las definiciones de d y alfa del Lean.
def alfa(A, delta):
    return delta / (20000 * (4000 * A / delta))


ok = all(2 * A * exp(-4000 * A / dl) + 10 * alfa(A, dl) * (4000 * A / dl) <= dl / 1000 * (1 + 1e-12)
         for A in (1, 4, 40) for dl in (1e-1, 1e-3, 1e-6))
chequear("choose_sparse: 2A e^-d + 10 alfa d <= delta/1000", ok)

# 2. choose_width: T = 2 delta/alfa = 1,6e8 A/delta (exacto).
ok = all(abs(2 * dl / alfa(A, dl) / (1.6e8 * A / dl) - 1) < 1e-12
         for A in (1, 4, 40) for dl in (1e-1, 1e-3, 1e-6))
chequear("choose_width: T = 1,6e8 A/delta", ok)


# 3. far_constants (Part012:912), con sigma/M = rho.
def far(M, xi, eta):
    a = xi / 16
    d = 1024 * M / eta
    b = a * eta / (1024 * M * d)
    s = min(xi / 8, M / 2, a * eta / (2048 * M), xi * b / (48 * M))
    return a, b, d, s


ok = True
for M in (3, 30):
    for xi in (.1, 1e-3):
        for eta in (.1, 1e-3):
            a, b, d, s = far(M, xi, eta)
            ok &= 2048 * M * s <= a * eta * (1 + 1e-9) and 48 * M * s <= xi * b * (1 + 1e-9)
            ok &= 256 * M * (2 * a * exp(-d) + 2 * b * d) <= a * eta * (1 + 1e-9)
chequear("far_constants: las tres desigualdades", ok)

# 4. El umbral de tilt_window en L iterado: log L >= (6A/eta)^(1/56), con 1/eta = 800A(e^T+g)/delta, o sea log(1/eta) >= T.
#    log log L >= T/56. Se imprime sólo log log L, que es lo único representable.
print("\ndelta     T             cota inferior de log log L (A=4)")
for dl in (1e-1, 1e-2, 1e-3):
    T = 1.6e8 * 4 / dl
    print(f"{dl:<9} {T:<13.3g} {T / 56:.3g}")

# 5. Cadena de extracción: 1/xi = 128 * 4^j, j = ceil(100 C_G log 8 / l), l = min(1, (a/4)/(d log 2)).
#    Se sigue log2(1/xi). Constantes de juguete (C_G = 1/100, K = 1) para poder ver más de un nivel;
#    con las reales (C_G = 512) el primer nivel ya no entra en un float.
def paso(a, K, CG):
    """a = alfa del bloque; devuelve log2(1/xi)."""
    d = K * (1 + log(1 / a))
    l = min(1, (a / 4) / (d * LN2))
    return 7 + 2 * ceil(100 * CG * log(8) / l)


print("\nextraccion, constantes de juguete: log2(1/xi) por nivel")
a = 1 / 2
b1 = paso(a, 1, 1 / 100)
a2 = 2.0 ** (-(b1 + 3))  # siguiente alfa/2 = xi/8
b2 = paso(a2, 1, 1 / 100)
print(f"nivel 1: {b1}\nnivel 2: {b2:.4g}\nnivel 3: >= 2^{b2:.4g}")
chequear("cada nivel agrega una exponencial: log2(b2) >= b1", log2(b2) >= b1)
sigma = 1 / 100
real = paso(sigma / 2048, 1, 512)
print(f"nivel 1 con C_G = 512, K = 1, sigma = 1/100: log2(1/xi) = {real:.4g}")

print("\nfallas:", fallas)
raise SystemExit(fallas > 0)
