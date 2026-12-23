"""Controles de N (solapamiento lineal). Biblioteca estandar. No prueban ordenes ni asintotica.

1. La eleccion de A y c de la seccion 3 acota la suma del segundo momento, con constantes de prueba.
2. Cociente exacto P(A_S y A_S')/(P(A_S)P(A_S')) en el caso homogeneo p = 1/2, y = 4, 5, 6.
"""
from collections import Counter
from itertools import combinations
from math import e, exp, log, pi

fallas = 0


def chequear(nombre, ok):
    global fallas
    fallas += not ok
    print(("OK    " if ok else "FALLA ") + nombre)


# 1. Suma de h(k) rho(k) con las cotas del informe, en logaritmos.
def suma(y, c0, C0, K0, C1, g):
    C2 = log(C1) + .5 * log(1 / c0) + .5 * log(2 * pi) + .1
    c2 = min(c0 * g / (8 * e) * exp(-(C2 + 1) / c0), g / 8)       # c^2
    mu = 8 * c2 * y ** .5 / g
    A = exp(2 + C0 * c0)
    cota = 1 + K0 * exp(C0 * A * A * mu * mu / y) + K0 + 1        # la K' del informe
    tot, grande = 1., -1e300
    for k in range(2, y + 1):
        lh = min(0., k * (1 + log(mu) - log(k)))
        if k <= c0 * y:
            tot += K0 * exp(min(700, lh + C0 * k * k / y))
        else:
            lr = log(y) + (y - k) * (log(C1) - .5 * log(k)) + .5 * (y - 1) * log(2 * pi * y)
            grande = max(grande, (lh + lr) / y)
    return tot, cota, grande


for y in (400, 4000, 40000):
    for c0, C0, K0, C1, g in ((1 / 32, 5, 10, 3, .5), (1 / 100, 20, 100, 5, .1), (.1, 1, 3, 2, 1)):
        t, cota, gr = suma(y, c0, C0, K0, C1, g)
        chequear(f"y={y} c0={c0:.3g}: chico {t:.3g} <= {cota:.3g}; grande: log/y = {gr:.3f} <= -1", t <= cota and gr <= -1)


# 2. Cociente exacto, p = 1/2: E_H[(P(A|H)/P(A))^2], con H el grafo en las primeras k vertices.
def cociente(y, k):
    ar = [(u, v) for v in range(y) for u in range(v)]             # las internas de [k] van primero
    d = k * (k - 1) // 2
    n = len(ar)
    masc = [sum(1 << i for i, a in enumerate(ar) if u in a) for u in range(y)]
    por_h, tot = Counter(), 0
    for G in range(1 << n):
        g0 = (G & masc[0]).bit_count()
        if all((G & m).bit_count() == g0 for m in masc[1:]):
            por_h[G & ((1 << d) - 1)] += 1
            tot += 1
    return sum(v * v for v in por_h.values()) * 2 ** d / tot ** 2


print("\n y  k  cociente  log(cociente)/(k^2/y)")
for y in (4, 5, 6):
    for k in range(2, y + 1):
        r = cociente(y, k)
        print(f"{y:2} {k:2}  {r:8.4f}  {log(r) * y / k ** 2:.3f}")
        if k == 2:
            chequear("k=2: cociente 1 por simetria en p=1/2", abs(r - 1) < 1e-12)

print("\nfallas:", fallas)
raise SystemExit(fallas > 0)
