# Frente GA (ola 5): cuentas aritmeticas (segundos). Sin datos del autor salvo la tabla publicada.
# (1) pendientes log-log de las medianas de G §2.1 (recalculadas desde los valores por instancia);
# (2) primer momento en G(m,1/2): E#{k-subconjuntos regulares} con la asintotica de McKay-Wormald
#     P(G(k,1/2) d-regular) ~ sqrt(2) e^{1/4} (C(k-1,d)/2^{k-1})^k, sumada sobre d; cruce a k = m/2
#     y el k maximo con E >= 1, contra la cuenta «m > 32c» de G §3;
# (3) cruce de P9: (1/8) ln(m/2) > ln 2.
import math, statistics as st

tabla = {
    'ds1': {16: [9, 9, 13, 10], 24: [12, 13, 14, 14], 32: [16, 14, 16, 16], 40: [18, 18, 18, 18]},
    'rm1': {16: [9, 10, 9, 10], 24: [13, 13, 13, 14], 32: [16, 16, 16, 17], 40: [18, 17, 18, 18]},
    'ds2': {16: [9, 8, 9, 9], 24: [12, 12, 13, 12], 32: [15, 15, 17, 16], 40: [17, 18, 20, 18]},
    'gnp': {16: [6, 8, 8, 8], 24: [12, 11, 12, 11], 32: [14, 14, 14, 13], 40: [16, 16, 17, 16]},
}

def pendiente(xs, ys):
    lx = [math.log(x) for x in xs]; ly = [math.log(y) for y in ys]
    mx = st.mean(lx); my = st.mean(ly)
    return sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)

def reporte(t, rotulo):
    print(rotulo)
    for fam, d in t.items():
        ms = sorted(d); med = [st.median(d[m]) for m in ms]
        todos_x = [m for m in ms for _ in d[m]]; todos_y = [v for m in ms for v in d[m]]
        print('  %s medianas %s  F/m %s  pendiente(medianas) %.3f  pendiente(todas) %.3f' % (
            fam, med, [round(v / m, 3) for v, m in zip(med, ms)], pendiente(ms, med), pendiente(todos_x, todos_y)))

reporte(tabla, '(1) tabla del autor (G §2.1)')

def lP_reg(k):
    # log P(G(k,1/2) regular), McKay-Wormald, suma sobre d
    tot = 0.0
    for d in range(0, k):
        if (k * d) % 2:
            continue
        lp = 0.5 * math.log(2) + 0.25 + k * (math.lgamma(k) - math.lgamma(d + 1) - math.lgamma(k - d) - (k - 1) * math.log(2))
        tot += math.exp(lp)
    return math.log(tot)

def lC(m, k):
    return math.lgamma(m + 1) - math.lgamma(k + 1) - math.lgamma(m - k + 1)

print('(2) primer momento en G(m,1/2) (McKay-Wormald, heuristica: asintotica usada a k chico)')
for m in [16, 20, 24, 28, 32, 40, 48, 64]:
    e_mitad = (lC(m, m // 2) + lP_reg(m // 2)) / math.log(10)
    kmax = max(k for k in range(2, m + 1) if lC(m, k) + lP_reg(k) >= 0)
    print('  m=%d  log10 E#reg(k=m/2) = %.2f   k_max(E>=1) = %d  (k_max/m = %.2f)' % (m, e_mitad, kmax, kmax / m))
# constante c efectiva de (c/k)^{k/2} a k = 20
for k in [10, 20, 40]:
    c = k * math.exp(2 * lP_reg(k) / k)
    print('  c efectiva en P(reg) = (c/k)^{k/2} a k=%d: %.3f' % (k, c))

print('(3) P9: cruce (1/8) ln(m/2) = ln 2  ->  m = %.1f' % (2 * math.exp(8 * math.log(2))))
