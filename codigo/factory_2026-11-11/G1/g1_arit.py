# Frente G1. Aritmetica de REG, T2, T3 y COR de C2, rehecha por separado.
# Python puro (fractions + math). Nada importado de C2.
import math, random
from fractions import Fraction as Fr

random.seed(20261111)
out = []
def P(*a):
    print(*a, flush=True)

# ---------- (A) de (1) a (3): cota de retencion en coordenadas (rho, theta), exacta
bad = tot = bad_second = 0
for _ in range(200000):
    n = random.randint(1, 60); r = random.randint(1, 12); N = r * n
    sG = random.randint(0, n - 1)
    s = 2 * N - n + sG
    if s < 1: continue
    th = Fr(random.randint(1, 999), 1000)
    D = (th * s).__floor__()
    ub = max(2 * D + 2 * n, N + D + n, 2 * N)
    kap = Fr(sG, n)
    t2 = th + ((1 - th) + th * kap) / (2 * r)
    t3 = Fr(1, 4) + th / 2 + ((1 - th) + th * kap) / (4 * r)
    rhs = max(Fr(1, 2), t2, t3)
    tot += 1
    if Fr(ub, 4 * N) > rhs: bad += 1
    if th >= Fr(1, 2) and rhs != t2: bad_second += 1
P("(A) (1)=>(3): casos", tot, "violaciones", bad, "; theta>=1/2 y el maximo no es el 2do termino:", bad_second)

# ---------- (B) r_L y constantes de T2
bad = tot = 0; mx = 0.0
for _ in range(400000):
    lam = random.uniform(0.05, 50.0)
    L = lam * (4 + random.expovariate(0.2)) + 1e-9
    if L <= 4 * lam: continue
    r = math.ceil(L / (2 * lam)) - 1
    tot += 1
    ok = (r >= 2) and (2 * r * lam < L) and (L <= 2 * (r + 1) * lam * (1 + 1e-12))
    val = L * math.log2(1 + 1 / (2 * r)) / lam
    mx = max(mx, val)
    if not ok or val >= 1.94: bad += 1
P("(B) r_L>=2, 2 r lam < L <= 2(r+1) lam, L*log2(1+1/(2r)) < 1.94 lam: casos", tot, "violaciones", bad, "max", mx)
g = [2 * (r + 1) * math.log2(1 + 1 / (2 * r)) for r in range(2, 200001)]
P("    g(r)=2(r+1)log2(1+1/(2r)): g(2)=%.6f decreciente=%s  g(2e5)=%.6f  1/ln2=%.6f" % (
    g[0], all(g[i] > g[i + 1] for i in range(len(g) - 1)), g[-1], 1 / math.log(2)))

# ---------- (C) (5): a_r(theta) <= log2(1+1/(2r)) en theta in [1/2,1); monotonia; limite 1/(2r)
bad = tot = badmono = 0
for r in range(1, 400):
    c = math.log2(1 + 1 / (2 * r)); prev = None
    for k in range(1, 1000):
        th = 0.5 + 0.5 * k / 1000
        a = math.log(1 + (1 / th - 1) / (2 * r)) / math.log(1 / th)
        tot += 1
        if a > c + 1e-12: bad += 1
        if prev is not None and a > prev + 1e-12: badmono += 1
        prev = a
    if abs(prev - 1 / (2 * r)) > 2e-3 / r: bad += 1
P("(C) (5): casos", tot, "violaciones", bad, "no-monotonia", badmono)

# ---------- (D) REG: eleccion de parametros y simulacion pesimista de la cadena
# Peor caso admitido por P+: orden baja a ceil(rho m), spread a floor(max(1, theta s)).
bad = tot = 0; worst = 0.0
for _ in range(20000):
    lam = random.uniform(0.2, 5)
    C = lam * (1 + random.uniform(0.01, 2)); L1 = lam * (1 + random.uniform(0.01, 5))
    th = random.uniform(0.02, 0.97); rho = th + (1 - th) * random.uniform(0.02, 0.98)
    K = lam + (min(C, L1) - lam) * random.uniform(0.05, 0.95)
    lo = max(K / C, K / L1); x = lo + (1 - lo) * random.uniform(0.05, 0.95)
    tau = (1 - x) / math.log(1 / rho)
    e = random.uniform(6, 300)                 # n_j = exp(e) (se trabaja en logaritmos)
    lnn = e
    t = math.floor(tau * lnn)
    lnm = lnn; lns = lnn                       # spr(G) <= n
    steps = 0; stopped = False
    for i in range(t):
        if lns <= 0: stopped = True; break    # spr <= 1
        # en clase: F <= K ln n <= L1 ln m ?
        if K * lnn > L1 * lnm * (1 + 1e-12): bad += 1
        lnm += math.log(rho); lns = max(0.0, lns + math.log(th)); steps += 1
    tot += 1
    if lnm < x * lnn - 1e-9: bad += 1                                  # |G'| >= n^x
    if K * lnn > C * lnm * (1 + 1e-12): bad += 1                        # F(G') <= C ln n'
    # spr/n' <= max(1/n', (theta/rho)^t)
    ratio = lns - lnm
    bound = max(-lnm, steps * math.log(th / rho)) if not stopped else -lnm
    if ratio > bound + 1e-9: bad += 1
    worst = max(worst, ratio / lnm)            # exponente c efectivo (negativo = decae)
P("(D) REG: casos", tot, "violaciones", bad, "; peor exponente de spr/n' respecto de n':", worst)

# ---------- (E) T3: cadena literal, peor caso entero; |H_i| >= rho n^a ; umbral en n
bad = tot = 0
for _ in range(20000):
    th = random.uniform(0.02, 0.499); rho = th + (1 - th) * random.uniform(0.02, 0.98)
    a = 1 - math.log(1 / rho) / math.log(1 / th)
    n = random.randint(10, 10 ** 9)
    m = n; s = n - 1; k = 0
    while s > 1:
        m = math.ceil(rho * m); s = math.floor(th * s); k += 1
        tot += 1
        if m < rho * n ** a * (1 - 1e-12): bad += 1
    if k > math.ceil(math.log(n) / math.log(1 / th)): bad += 1
P("(E) T3 cadena: hosts", tot, "violaciones de |H_i| >= rho n^a o del numero de pasos:", bad)
# umbral: para K < L a, las tres desigualdades usadas valen para n grande
bad = tot = 0
for _ in range(20000):
    th = random.uniform(0.02, 0.499); rho = th + (1 - th) * random.uniform(0.02, 0.98)
    a = 1 - math.log(1 / rho) / math.log(1 / th)
    L = random.uniform(0.5, 50); K = L * a * random.uniform(0.3, 0.99)
    lnn = 1.0
    for _i in range(400):
        lnM = math.log(rho) + a * lnn          # M = rho n^a (minimo)
        ok = (lnM > 0 and K * lnn + 1 < L * lnM and
              2 * math.log(rho) + a * lnn > math.log(K * lnn + 1) and
              math.log(rho) + lnM > math.log(K * lnn + 1))
        if ok: break
        lnn *= 1.2
    tot += 1
    if not ok: bad += 1
    else:
        # una vez que vale, sigue valiendo (monotonia en n): chequeo en 5 puntos mas
        for f in (2, 5, 20, 100, 1000):
            l2 = lnn * f; lnM = math.log(rho) + a * l2
            if not (K * l2 + 1 < L * lnM and math.log(rho) + lnM > math.log(K * l2 + 1)): bad += 1
P("(E') T3 umbral finito para K < L a: casos", tot, "sin umbral o no monotono:", bad)

# ---------- (F) COR: sup L a_L <= 4 lam bajo las tres cotas
bad = tot = 0
for _ in range(200000):
    lam = random.uniform(0.05, 20); L = lam * random.uniform(0.01, 60)
    th = random.uniform(0.01, 0.99)
    tot += 1
    if L <= 4 * lam:
        cap = L                                 # a < 1
    elif th >= 0.5:
        r = math.ceil(L / (2 * lam)) - 1
        amax = math.log(1 + (1 / th - 1) / (2 * r)) / math.log(1 / th)
        cap = L * amax
    else:
        cap = lam
    if cap > 4 * lam * (1 + 1e-12): bad += 1
P("(F) COR: L a_L <= 4 lam en los tres regimenes: casos", tot, "violaciones", bad)
