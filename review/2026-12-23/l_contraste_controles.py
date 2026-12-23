"""Control de L_contraste.md: tamano del primer exponente j1 con las formulas del port (commit dd81e2d79).

No prueba nada: evalua las elecciones minimas de cada lema y mide las pendientes de j1 en log C.
Usa decimal para llegar a C = e^(10^7); con doble precision log C <= 70 y los terminos menores tapan el 6.
Biblioteca estandar, segundos.
"""
from decimal import Decimal as D, getcontext

getcontext().prec = 40
getcontext().Emax = 10**17
getcontext().Emin = -(10**17)
LOG2 = D(2).ln()


def uno_menos_exp(x):
    """1 - e^(-x), sin cancelacion para x chico."""
    return x - x * x / 2 if x < D("1e-15") else 1 - (-x).exp()


def menos_log1m(x):
    """-log(1 - x), sin cancelacion para x chico."""
    return x + x * x / 2 if x < D("1e-15") else -(1 - x).ln()


def log_minimo(f):
    """Menor x = log d con f(x) >= 0, con f creciente al final."""
    lo = hi = D(2)
    while f(hi) < 0:
        lo, hi = hi, hi * hi
    for _ in range(110):
        mid = (lo * hi).sqrt()
        lo, hi = (lo, mid) if f(mid) >= 0 else (mid, hi)
    return hi


def cadena(lc):
    lc = D(lc)
    C = lc.exp()
    # Part001:1216 weights; Part001:1288 scales
    a = -uno_menos_exp(1 / (128 * C)).ln()
    K = max(D(1), 128 * a * C)
    sigma = 1 / (8 * K)
    rho = uno_menos_exp(sigma / (64 * (C + 2))) / 4
    # Part001:1379 usa 2C; Part014:1143 pasa sigma/4 y A = 4(2C+1)
    s, A, b = sigma / 4, 4 * (2 * C + 1), rho / 10

    def radio(x):  # Part033:435 y 441, con d = e^x
        return 2 * ((A + 4) * (x + LOG2) + 11) + 8

    # Part034:697 ScaleOK (Part035:1753)
    x1 = log_minimo(lambda x: min(x / 2 + (b / 100).ln(), x + (b * b / 10000).ln()) - radio(x).ln())
    Q = 2 * radio(x1) + 1
    # Part034:100 eventual_fixed_test con el primo mas grande, q ~ Q (Part035:1733)
    M = 100 * (64 * Q**3 + 1)
    alfa = menos_log1m(1 / (100 * M)) / LOG2
    xD = max(log_minimo(lambda x: alfa / 2 * x - (1280 * M * ((A + 4) * (x + LOG2) + 12)).ln()),
             2 / alfa * (1 / s).ln())
    # Part033:551 packet_rank_bound con m = 2 (Part035:1846)
    M2 = D(100 * (64 * 8 + 1))
    alfa2 = menos_log1m(1 / (100 * M2)) / LOG2
    P = 10 * M2 / LOG2
    Kr = P * ((A + 4) * (xD + LOG2) + 12) + 3 + P * (A + 4) * 2 / alfa2
    # Part014:1862 get_blocks con alpha = sigma/2048
    a0 = sigma / 2048
    dd = Kr * (1 + (1 / a0).ln())
    # Part015:1498 choose_piece_cap y Part015:1713 extraction_of_ggmt
    j1 = 51200 * D(8).ln() * max(D(1), 4 * dd * LOG2 / a0)
    return Q, xD, Kr, j1


casos = [("Q", 0, 1, 1), ("log D", 1, 3, 4), ("K", 2, 4, 4), ("j1", 3, 5, 6)]
puntos = [10**2, 10**3, 10**4, 10**5, 10**6, 10**7]
filas = [cadena(p) for p in puntos]
print("log C   " + "  ".join(f"{n}/(C^{p} log^{q} C)" for n, _, p, q in casos))
for x, f in zip(puntos, filas):
    print(f"{x:8d}  " + "  ".join(f"{(f[i].ln() - p * D(x) - q * D(x).ln()).exp():.6e}" for _, i, p, q in casos))

fallas = 0
print("pendiente del logaritmo entre los dos ultimos puntos (esperada):")
for n, i, p, q in casos:
    u, v = [filas[k][i].ln() - p * D(puntos[k]) for k in (-2, -1)]
    pend = (v - u) / (D(puntos[-1]).ln() - D(puntos[-2]).ln())
    ok = abs(pend - q) < D("0.01")
    fallas += not ok
    print(f"  {n}: {pend:.5f} ({q}) {'ok' if ok else 'FALLA'}")
print("fallas:", fallas)
raise SystemExit(1 if fallas else 0)
