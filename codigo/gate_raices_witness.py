# -*- coding: utf-8 -*-
"""G10: testigo GRAFICO de |J0|=4 (=k/2, franja media) en la rebanada CENTRAL (3,0,1)
que ya satura x_top/k=(k+1)/k a k=8.  Enumeracion literal de J0; el resto por el DP
de estados ya validado contra enumeracion literal en G1."""
import math, itertools
from fractions import Fraction
src = open('codigo/gate_raices.py', encoding='utf-8').read().split("if __name__")[0]
g = {}
exec(compile(src, 'gate', 'exec'), g)
Slice, canon, transiciones, es_compat, make_admisible = (
    g['Slice'], g['canon'], g['transiciones'], g['es_compat'], g['make_admisible'])

k, q, pa, pb = 8, 3, 0, 1
S = Slice(k, q, pa, pb)
adm = make_admisible(S)

# pesos M_l por nivel (forward no hace falta: condicionamos)
P = [dict() for _ in range(k + 1)]
P[0][canon([], S.alpha, S.beta, S, 0)] = Fraction(1)
for l in range(k):
    for st, pr in P[l].items():
        npat = Fraction(1, 2 ** (l + 2))
        for nx, mult in transiciones(S, l, st).items():
            P[l + 1][nx] = P[l + 1].get(nx, Fraction(0)) + pr * npat * mult
W = [None] * (k + 1)
W[k] = {st: (1.0 if es_compat(S, st) else 0.0) for st in P[k]}
A = [None] * k; B = [None] * k
for l in range(k - 1, -1, -1):
    a_, b_ = {}, {}
    npat = 1.0 / 2 ** (l + 2)
    for st in P[l]:
        s1 = s2 = 0.0
        for nx, mult in transiciones(S, l, st).items():
            v = W[l + 1].get(nx, 0.0)
            s1 += npat * mult * v
            s2 += npat * mult * v * v
        a_[st], b_[st] = s1, s2
    A[l], B[l] = a_, b_
    W[l] = a_

w0 = 4
pares = list(itertools.combinations(range(w0), 2))
mejores = []
for em in range(1 << len(pares)):
    E = [pares[i] for i in range(len(pares)) if (em >> i) & 1]
    for am in range(1 << w0):
        ab = [(am >> i) & 1 for i in range(w0)]
        for bm in range(1 << w0):
            bb = [(bm >> i) & 1 for i in range(w0)]
            defs = []
            for u in range(w0):
                deg = sum(1 for e in E if u in e)
                defs.append(q + 1 - deg - ab[u] - bb[u])
            st0 = canon(defs, S.alpha - sum(ab), S.beta - sum(bb), S, w0)
            if st0 is None or not adm(w0, st0):
                continue
            law = {st0: 1.0}
            mx = -9; xtop = -9; single = True
            for l in range(w0, k):
                Fa = sum(pr * A[l][st] for st, pr in law.items() if st in A[l])
                if Fa <= 0:
                    break
                Fc = sum(pr * math.sqrt(B[l][st]) for st, pr in law.items() if st in B[l])
                x = (l + 2 + 2 * math.log2(Fc / Fa)) / (2 * k)
                mx = max(mx, x)
                if l == k - 1:
                    xtop = x
                nxt = {}
                npat = 1.0 / 2 ** (l + 2)
                for st, pr in law.items():
                    for kn, mult in transiciones(S, l, st).items():
                        if adm(l + 1, kn):
                            nxt[kn] = nxt.get(kn, 0.0) + pr * npat * mult
                tot = sum(nxt.values())
                if tot <= 0:
                    break
                law = {s: v / tot for s, v in nxt.items()}
                if len(law) > 1:
                    single = False
            mejores.append((mx, xtop, single, E, ab, bb, defs))
mejores.sort(reverse=True, key=lambda t: t[0])
print("J0 graficos de tamano 4 (=k/2) admisibles en la rebanada CENTRAL (k,q,pa,pb)=(8,3,0,1)")
print("total examinados con estado admisible:", len(mejores))
print("max_{J0 grafico} max_l x/k = %.6f   ;  (k+1)/k = %.6f  ; umbral T2 = 0.957121"
      % (mejores[0][0], (k + 1) / k))
n_sat = sum(1 for t in mejores if t[0] > 1.1249)
print("J0 graficos que SATURAN (k+1)/k:", n_sat, "de", len(mejores))
for t in mejores[:3]:
    print("  x_max/k=%.6f x_top/k=%.6f cadena_de_un_solo_estado=%s aristas=%s a_bits=%s b_bits=%s deficits=%s"
          % (t[0], t[1], t[2], t[3], t[4], t[5], t[6]))
