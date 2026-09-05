# -*- coding: utf-8 -*-
"""G8/G9 del gate: (a) x/k condicionado a CADA J0 realizable (k=8), (b) ajuste del
exceso del producto real sobre el modelo por filas."""
import sys, math, itertools
from fractions import Fraction
src = open('codigo/gate_raices.py', encoding='utf-8').read().split("if __name__")[0]
g = {}
exec(compile(src, 'gate', 'exec'), g)
Slice, canon, transiciones, es_compat, make_admisible = (
    g['Slice'], g['canon'], g['transiciones'], g['es_compat'], g['make_admisible'])


def forward(S):
    k = S.k
    P = [dict() for _ in range(k + 1)]
    P[0][canon([], S.alpha, S.beta, S, 0)] = Fraction(1)
    for l in range(k):
        for st, pr in P[l].items():
            npat = Fraction(1, 2 ** (l + 2))
            for nx, mult in transiciones(S, l, st).items():
                P[l + 1][nx] = P[l + 1].get(nx, Fraction(0)) + pr * npat * mult
    return P


def cadenaM(S, adm):
    """M_l como dict estado->float, para todos los niveles."""
    k = S.k
    M = [None] * (k + 1)
    M[k] = {}
    return M


def G8():
    print("\n===== G8: x/k del TOPE y de la cadena M, condicionado a CADA J0 (k=8) =====")
    for (k, q, pa, pb) in [(8, 3, 0, 1), (8, 3, 1, 1)]:
        S = Slice(k, q, pa, pb)
        adm = make_admisible(S)
        P = forward(S)
        if not any(es_compat(S, st) for st in P[k]):
            continue
        # M-chain (pesos) hacia atras
        W = [None] * (k + 1)
        W[k] = {st: (1.0 if es_compat(S, st) else 0.0) for st in P[k]}
        A = [None] * k
        B = [None] * k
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
        print("  --- k=%d q=%d (pa,pb)=(%d,%d)" % (k, q, pa, pb))
        for w0 in (3, 4, 5):
            peor_top = -9; peor_max = -9; n = 0; degen = 0
            for st0 in P[w0]:
                if not adm(w0, st0):
                    continue
                n += 1
                law = {st0: 1.0}
                mx = -9
                for l in range(w0, k):
                    Fa = sum(pr * A[l][st] for st, pr in law.items() if st in A[l])
                    if Fa <= 0:
                        break
                    Fc = sum(pr * math.sqrt(B[l][st]) for st, pr in law.items() if st in B[l])
                    x = (l + 2 + 2 * math.log2(Fc / Fa)) / (2 * k)
                    mx = max(mx, x)
                    if l == k - 1:
                        peor_top = max(peor_top, x)
                    nxt = {}
                    npat = 1.0 / 2 ** (l + 2)
                    for st, pr in law.items():
                        for kn, mult in transiciones(S, l, st).items():
                            nxt[kn] = nxt.get(kn, 0.0) + pr * npat * mult
                    tot = sum(nxt.values())
                    law = {s: v / tot for s, v in nxt.items() if v > 0}
                    if len(law) == 1:
                        degen += 1
                peor_max = max(peor_max, mx)
            print("     |J0|=%d : estados adm = %3d ; max_{J0} x_top/k = %.6f ; "
                  "max_{J0,l} x/k = %.6f ; (k+1)/k = %.6f ; umbral T2 = 0.957121"
                  % (w0, n, peor_top, peor_max, (k + 1) / k))


def G9():
    print("\n===== G9: exceso del producto real (J0 vacio) sobre 1.2071^l en el TOPE =====")
    xs, ys = [], []
    for k in (6, 7, 9, 10, 11):
        q = k // 2
        for (pa, pb) in [(0, 1)]:
            S = Slice(k, q, pa, pb)
            adm = make_admisible(S)
            P = forward(S)
            if not any(es_compat(S, st) for st in P[k]):
                continue
            l = k - 1
            W = {st: (1.0 if es_compat(S, st) else 0.0) for st in P[k]}
            npat = 1.0 / 2 ** (l + 2)
            Fa = Fc = 0.0
            for st in P[l]:
                s1 = s2 = 0.0
                for nx, mult in transiciones(S, l, st).items():
                    v = W.get(nx, 0.0)
                    s1 += npat * mult * v
                    s2 += npat * mult * v * v
                Fa += float(P[l][st]) * s1
                Fc += float(P[l][st]) * math.sqrt(s2)
            exc = (Fc / Fa) / 1.2071067811865475 ** l
            xs.append(k); ys.append(exc)
            print("   k=%2d  exceso = %.4f" % (k, exc))
    # ajuste log-log (poly en k) y log-lineal (exp en k)
    n = len(xs)
    lx = [math.log(v) for v in xs]; ly = [math.log(v) for v in ys]
    def fit(u, v):
        mu = sum(u)/n; mv = sum(v)/n
        b = sum((a-mu)*(c-mv) for a, c in zip(u, v))/sum((a-mu)**2 for a in u)
        a0 = mv-b*mu
        res = math.sqrt(sum((c-(a0+b*a))**2 for a, c in zip(u, v))/n)
        return b, res
    bp, rp = fit(lx, ly)
    be, re = fit([float(v) for v in xs], ly)
    print("   ajuste POLINOMICO  exceso ~ k^%.3f   rms(log) = %.4f" % (bp, rp))
    print("   ajuste EXPONENCIAL exceso ~ %.4f^k   rms(log) = %.4f" % (math.exp(be), re))
    print("   si fuera exponencial, X_sharp real = 0.771553 + %.4f" % (be/(2*math.log(2))))
    print("   criterio prefijado: el modelo por filas solo sobrevive si el exceso es k^{O(1)};")
    print("   con 5 puntos en menos de una decada los dos ajustes son indistinguibles.")


G8()
G9()
