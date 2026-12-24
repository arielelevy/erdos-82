"""Controles del gate de las ramas R y V. Biblioteca estandar, instrumento propio.
Comprueban identidades y desigualdades finitas. No prueban ordenes ni asintotica."""
import random
from cmath import exp as cexp
from itertools import product
from math import cos, exp, pi

fallas = 0


def chequear(nombre, ok):
    global fallas
    fallas += not ok
    print(("OK    " if ok else "FALLA ") + nombre)


# V1. Cruce: #{A != mayoria} <= 2 #{A != f} + #{A != g}, para TODA matriz A, fila f y columna g.
for a, b in ((2, 2), (2, 3), (3, 2), (3, 3), (2, 4), (4, 2), (3, 4)):   # el factor 2 recien hace falta en 3x4
    peor, ok = 0., True
    for bits in product((0, 1), repeat=a * b):
        A = [bits[i * b:(i + 1) * b] for i in range(a)]
        s = sum(bits)
        err = min(s, a * b - s)
        rf = [sum(A[u][v] != x for u in range(a)) for v in range(b) for x in (0, 1)]
        rg = [sum(A[u][v] != x for v in range(b)) for u in range(a) for x in (0, 1)]
        fs = [sum(rf[2 * v + f[v]] for v in range(b)) for f in product((0, 1), repeat=b)]
        gs = [sum(rg[2 * u + g[u]] for u in range(a)) for g in product((0, 1), repeat=a)]
        m = min(2 * x + y for x in fs for y in gs)                # f y g se separan
        ok &= err <= m
        if m:
            peor = max(peor, err / m)
    chequear(f"V1 {a}x{b}: exhaustivo, razon maxima {peor:.3f}", ok)

# V2. Agrupamiento completo en ampliaciones ruidosas: tamanos, radio 2R y h_W <= 4RN, con R = theta m.
rng = random.Random(82)
for q, t, ruido, b in ((12, 15, .01, 6), (20, 10, .02, 4), (8, 25, .03, 5), (15, 12, .05, 3)):
    m = q * t
    Q = [[rng.random() < .5 for _ in range(q)] for _ in range(q)]
    fila = [0] * m
    for i in range(m):
        for j in range(i):
            bit = Q[max(i % q, j % q)][min(i % q, j % q)] ^ (rng.random() < ruido)
            if bit:
                fila[i] |= 1 << j
                fila[j] |= 1 << i
    d = [[(x ^ y).bit_count() for y in fila] for x in fila]
    R = sorted(d[0])[max(b, t // 2)]
    bola = [[y for y in range(m) if d[x][y] <= R] for x in range(m)]
    Z = [x for x in range(m) if len(bola[x]) >= b]
    P = []
    for x in Z:
        if all(d[x][y] > 2 * R for y in P):
            P.append(x)
    V = {x: list(bola[x]) for x in P}
    usados = [y for x in P for y in bola[x]]
    ok = len(usados) == len(set(usados))                          # bolas disjuntas
    for z in set(Z) - set(usados):
        x = min(P, key=lambda c: d[c][z])
        ok &= d[x][z] <= 2 * R
        V[x].append(z)
    partes = []
    for x, v in V.items():
        c = len(v) // b
        partes += [(x, v[i * b:(i + 1) * b if i < c - 1 else None]) for i in range(c)]
    ok &= all(b <= len(v) < 2 * b for _, v in partes)
    N = sum(len(v) for _, v in partes)
    ok &= N >= len(Z)
    h = 0
    for i, (_, v) in enumerate(partes):
        for _, w in partes[:i]:
            s = sum(fila[u] >> y & 1 for u in v for y in w)
            h += min(s, len(v) * len(w) - s)
    chequear(f"V2 m={m} R={R} centros={len(Z)} partes={len(partes)}: h_W={h} <= 4RN={4 * R * N}", ok and h <= 4 * R * N)

# R1. 1 - cos(2 pi d/p) >= 8/p^2 para d != 0.
chequear("R1 contraccion por residuo, p <= 199",
         all(1 - cos(2 * pi * d / p) >= 8 / p ** 2 - 1e-12 for p in range(3, 200, 2) for d in range(1, p)))


# R2. Paso 1 exacto, k = 2, en ampliaciones ruidosas (con casi gemelos): malos por historia <= p^2 * (max bola).
def paley(q):
    c = {x * x % q for x in range(1, q)}
    return [[int((x - y) % q in c) for y in range(q)] for x in range(q)]


def ampliada(n, t, ruido):
    A = paley(n)
    G = [[0] * (n * t) for _ in range(n * t)]
    for i in range(n * t):
        for j in range(i):
            G[i][j] = G[j][i] = A[i % n][j % n] ^ (rng.random() < ruido)
    return G


for n, t, ruido, p, corte in ((13, 5, .02, 3, 8), (17, 6, .03, 3, 12), (13, 6, .05, 5, 13), (17, 5, .02, 5, 9)):
    A, q = ampliada(n, t, ruido), n * t
    D = 2 * corte                                                # "epsilon l": no generica si difiere en < D/2
    bola = max(sum(sum(r != s for r, s in zip(A[x], A[y])) < D for y in range(q)) for x in range(q))
    ok, total = True, 0
    for x in range(q):
        malos = set()
        for lam in range(p):
            for a in range(p):
                g = [(a - lam * r) % p for r in A[x]]
                malos |= {y for y in range(q) if y != x and sum(r != s for r, s in zip(A[y], g)) < corte}
        ok &= len(malos) <= p ** 2 * bola
        total += len(malos)
    chequear(f"R2 orden {q}, p={p}, corte={corte}: malos {total}/{q * (q - 1)}, bola {bola} < {q / 2:g}", ok and total and bola < q / 2)

# R3. Paso 2: distribucion exacta de la suma de t columnas (k = 2) contra la cota de Fourier con el epsilon real.
for q, p, S in ((61, 3, (0, 1)), (101, 3, (0, 2)), (61, 5, (0, 1)), (101, 5, (0, 7))):
    A = paley(q)
    Y = [y for y in range(q) if y not in S]
    N = len(Y)
    mu = {}
    for y in Y:
        e = (A[S[0]][y], A[S[1]][y])
        mu[e] = mu.get(e, 0) + 1 / N
    falta, contr = 1., 0.
    for l1, l2 in product(range(p), repeat=2):
        if l1 or l2:
            dist = [0.] * p
            for (u, v), w in mu.items():
                dist[(l1 * u + l2 * v) % p] += w
            falta = min(falta, 1 - max(dist))
            contr = max(contr, abs(sum(w * cexp(2j * pi * i / p) for i, w in enumerate(dist))))
    eps = 4 * falta                                               # el informe usa: falta >= eps/4
    ok = contr <= exp(-eps / p ** 2) + 1e-12
    law, t = {(0, 0): 1.}, 0
    while (p ** 2 - 1) * exp(-eps * t / p ** 2) > 1 / 3:
        nueva = {}
        for (u, v), w in law.items():
            for (e, f), z in mu.items():
                k = ((u + e) % p, (v + f) % p)
                nueva[k] = nueva.get(k, 0) + w * z
        law, t = nueva, t + 1
    menor = min(law.get(z, 0) for z in product(range(p), repeat=2))
    chequear(f"R3 Paley({q}), p={p}, t={t}: |E omega|={contr:.3f}; p^k min Pr = {menor * p * p:.4f} >= 2/3",
             ok and menor * p * p >= 2 / 3)

print("\nfallas:", fallas)
raise SystemExit(fallas > 0)
