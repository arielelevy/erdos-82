# O1: cota inferior para la constante c1(d) del Lema 2.2 de Liu–Zeng (arXiv:2609.01681).
# Trazas posibles w in T = {0,1}^d U -{0,1}^d (d = k-1). Si d+1 vectores de T tienen nucleo 1-dim,
# el multiconjunto Z = primitivo del nucleo (con signos absorbidos por T simetrico) es zero-sum MINIMAL,
# y quitando una copia de w0 el host tiene z = -w0 (||z||_inf<=1=b) y la unica subcoleccion con suma z
# es todo Z\{w0}: tamaño |Z|-1. Buscamos max |Z| = sum |coef primitivos| por busqueda aleatoria.
import sys, random
from fractions import Fraction
from math import gcd
from functools import reduce

def kernel_1dim(cols, d):
    # cols: d+1 vectores en Z^d; devuelve vector entero primitivo del nucleo si dim=1, si no None
    m = [[Fraction(cols[j][i]) for j in range(d+1)] for i in range(d)]
    piv = []; r = 0
    for c in range(d+1):
        p = next((i for i in range(r, d) if m[i][c] != 0), None)
        if p is None: continue
        m[r], m[p] = m[p], m[r]
        inv = 1 / m[r][c]
        m[r] = [x*inv for x in m[r]]
        for i in range(d):
            if i != r and m[i][c] != 0:
                f = m[i][c]; m[i] = [a - f*b for a, b in zip(m[i], m[r])]
        piv.append(c); r += 1
    if r != d: return None
    free = [c for c in range(d+1) if c not in piv][0]
    x = [Fraction(0)]*(d+1); x[free] = Fraction(1)
    for i, c in enumerate(piv): x[c] = -m[i][free]
    den = reduce(lambda a, b: a*b // gcd(a, b), [q.denominator for q in x])
    xi = [int(q*den) for q in x]
    g = reduce(gcd, [abs(v) for v in xi])
    return [v//g for v in xi]

def check_minimal(cols, coef):
    # verificacion directa (d chico): ninguna sub-multiset propia no vacia suma 0
    from itertools import product
    d = len(cols[0]); mult = [abs(c) for c in coef]
    vecs = [[s*x for x in v] for v, s in zip(cols, [1 if c > 0 else -1 for c in coef])]
    for ms in product(*[range(m+1) for m in mult]):
        if 0 < sum(ms) < sum(mult):
            if all(sum(ms[j]*vecs[j][i] for j in range(len(vecs))) == 0 for i in range(d)):
                return False
    return True

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
T = lambda d: [tuple(s*b for b in bits) for s in (1, -1) for bits in __import__('itertools').product((0, 1), repeat=d) if any(bits)]
for d in range(2, 9):
    pool = T(d); best = (0, None)
    for _ in range(20000 if d <= 6 else 6000):
        cols = random.sample(pool, d+1)
        k = kernel_1dim(cols, d)
        if k is None or any(v == 0 for v in k): continue
        s = sum(abs(v) for v in k)
        if s > best[0]: best = (s, (cols, k))
    ok = check_minimal(*best[1]) if best[0] <= 40 else "no-verif (grande)"
    print(f"d={d} k={d+1}  max |Z| hallado = {best[0]}  coef={best[1][1]}  minimal_verificado={ok}", flush=True)
