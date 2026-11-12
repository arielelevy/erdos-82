# G2_lema2.py -- frente G2, blanco 2(b): control literal del Lema 2 y de T1(i) de E2.
# Arma uniones disjuntas al azar de cografos conexos con grados en [delta, delta+s] (adyacencias de G2_gen.py),
# calcula h_D(H) por fuerza bruta sobre TODOS los subconjuntos del grafo entero (sin separar componentes) y lo
# compara con  max_a sum_i g_{C_i}(a)  armado con las filas por componente (G2_filas.jl).
# Ademas: con el par REAL (delta(H), s(H)) y D = floor(s(H)/2), chequea h(H) >= t(par real)*|H| con los t
# de la tabla recomputada (RESUMEN de g2run.log).
# uso: python G2_lema2.py grafos.txt dirfilas g2run.log nmax ntests
import sys, random
from fractions import Fraction as Fr
import numpy as np

grafos = {}
for l in open(sys.argv[1]):
    a, b = l.rstrip("\n").split(" | ")
    f = a.split()
    grafos[b] = (int(f[0]), int(f[1]), int(f[2]), [int(x, 16) for x in f[3].split(",")])
tabla = {}
for l in open(sys.argv[3]):
    if l.startswith("RESUMEN"):
        f = l.split()
        tabla[(int(f[1]), int(f[2]))] = Fr(f[5])
nmax = int(sys.argv[4])
ntests = int(sys.argv[5])


def filas(delta, s):
    D = s // 2
    lo = min(delta - D, 0)
    out = {}
    for l in open(f"{sys.argv[2]}/f9_{delta}_{s}.txt"):
        a, b = l.rstrip("\n").split(" | ")
        f = [int(x) for x in a.split()]
        out[b] = (f[0], f[1 - lo:])   # g(0..delta+s)
    return out


def hD_bruta(adj, D):
    n = len(adj)
    S = np.arange(1, 1 << n, dtype=np.int64)
    mn = np.full(S.shape, 99, dtype=np.int64)
    mx = np.full(S.shape, -1, dtype=np.int64)
    pc = lambda x: np.array([bin(int(v)).count("1") for v in x]) if False else None
    def popcount(x):
        c = np.zeros(x.shape, dtype=np.int64)
        y = x.copy()
        while y.any():
            c += y & 1
            y >>= 1
        return c
    for v in range(n):
        inS = (S >> v) & 1 == 1
        dv = popcount(S & adj[v])
        mn = np.where(inS, np.minimum(mn, dv), mn)
        mx = np.where(inS, np.maximum(mx, dv), mx)
    k = popcount(S)
    ok = (mx - mn) <= D
    return int(k[ok].max())


random.seed(20261111)
tot = bad2 = badT = 0
for it in range(ntests):
    delta, s = random.choice([(1, 3), (1, 3), (0, 3), (1, 2), (2, 2), (0, 4), (1, 4), (1, 5), (2, 3), (1, 7)])
    F = filas(delta, s)
    keys = [k for k in F if F[k][0] <= nmax]
    comp = []
    n = 0
    while True:
        c = random.choice(keys)
        if n + F[c][0] > nmax:
            break
        comp.append(c)
        n += F[c][0]
    if len(comp) < 1:
        continue
    adj = []
    off = 0
    degs = []
    for c in comp:
        (k, mnd, mxd, a) = grafos[c]
        adj.extend(m << off for m in a)
        off += k
    degs = [bin(m).count("1") for m in adj]
    dre, sre = min(degs), max(degs) - min(degs)
    # (1) Lema 2 con el D del par nominal
    D = s // 2
    h = hD_bruta(adj, D)
    lem = max(sum(F[c][1][a] for c in comp) for a in range(delta + s + 1))
    tot += 1
    if h != lem:
        bad2 += 1
        print("FALLA Lema 2:", delta, s, comp, h, lem)
    # (2) T1(i) con el par real
    if sre >= 2 and (dre, sre) in tabla:
        hr = hD_bruta(adj, sre // 2)
        if Fr(hr, n) < tabla[(dre, sre)]:
            badT += 1
            print("FALLA T1(i):", dre, sre, comp, hr, n, tabla[(dre, sre)])
    if (it + 1) % 10 == 0:
        print(f"  {it+1} pruebas, fallas Lema2={bad2} fallas T1(i)={badT}", flush=True)
print(f"FIN pruebas={tot} fallas_Lema2={bad2} fallas_T1i={badT}")
