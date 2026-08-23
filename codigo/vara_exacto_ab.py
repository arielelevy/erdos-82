"""E_{a,b}[ E_p[|kappa|] ] EXACTO, sin muestreo, y a k grande.

LA OBSERVACION QUE LO HACE POSIBLE. De (a,b) solo importan (m_j) y (r_j = M_j - m_j), y
como a_i + b_i vale 0/1/2 con probabilidades (1/4, 1/2, 1/4) independientes por vertice:
    (m_0,m_1,m_2) ~ Multinomial(w;   1/4,1/2,1/4)
    (r_0,r_1,r_2) ~ Multinomial(k-w; 1/4,1/2,1/4)     e INDEPENDIENTES de las m
⟹ el promedio sobre (a,b) es una suma sobre C(w+2,2) x C(k-w+2,2) terminos: a k = 40 son
~20 mil, instantaneo. NO hace falta Monte Carlo ni enumerar 4^k.

Esto reemplaza a vara_promedio_ab.py (muestreo) por el valor EXACTO, y de paso hace el
CHEQUEO FINITO de k <= 10 que el paso 8 dejaba pendiente: al ser exacto y cubrir TODAS las
configuraciones con su peso, no queda nada que chequear aparte.

CRITERIOS FIJADOS ANTES
 (X-1) VERDAD: a k <= 12 el resultado debe coincidir con el promedio por muestreo de
       vara_promedio_ab dentro del error de Monte Carlo.
 (X-2) EL DISCRIMINANTE: la tasa  E_{a,b}[E_p|kappa|]^{1/(k-w)}  contra la vara 0,94143,
       en TODO k. Debe cumplir y decrecer.
 (X-3) se reporta ademas la masa de las configuraciones MALAS (J0 union de clases) y su
       aporte, para ver si domina o no.
 (X-4) ⚠ ALCANCE: usa N = 1 (8b: medido <1 % a k <= 12, NO probado). Se declara.
"""

import argparse
from math import comb, lgamma, exp, log


def kraw(M, n, m):
    return sum((-1) ** j * comb(m, j) * comb(M - m, n - j) for j in range(n + 1))


def E_kappa(M, m, s):
    """(1/C(k,s)) sum_n prod_j |K_{n_j}^{(M_j)}(m_j)|  -- ver §36: los binomiales cancelan."""
    k = sum(M)
    num = 0.0
    for n0 in range(min(s, M[0]) + 1):
        for n1 in range(min(s - n0, M[1]) + 1):
            n2 = s - n0 - n1
            if n2 < 0 or n2 > M[2]:
                continue
            P = 1.0
            for Mj, nj, mj in zip(M, [n0, n1, n2], m):
                P *= abs(kraw(Mj, nj, mj))
            num += P
    return num / comb(k, s)


def log_multinom(n, cs, ps):
    lg = lgamma(n + 1)
    for c, p in zip(cs, ps):
        lg += c * log(p) - lgamma(c + 1)
    return lg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", default="8,10,12,14,16,20,24")
    a = ap.parse_args()
    VARA = 0.94143
    P3 = (0.25, 0.5, 0.25)
    print("E_{a,b}[E_p[|kappa|]] EXACTO (sin muestreo), con N = 1")
    print(f"vara de T2 = {VARA}\n")
    print(f"{'k':>5} {'w=s':>5} {'#config':>9} {'E exacto':>14} {'tasa':>8} "
          f"{'masa mala':>11} {'aporte malo':>12} {'vs 0,941':>9}")
    tas = []
    for k in [int(x) for x in a.ks.split(",")]:
        w = s = k // 2
        tot = 0.0
        mala = 0.0
        aporte = 0.0
        nconf = 0
        for m0 in range(w + 1):
            for m1 in range(w - m0 + 1):
                m2 = w - m0 - m1
                lm = log_multinom(w, (m0, m1, m2), P3)
                for r0 in range(k - w + 1):
                    for r1 in range(k - w - r0 + 1):
                        r2 = k - w - r0 - r1
                        lr = log_multinom(k - w, (r0, r1, r2), P3)
                        peso = exp(lm + lr)
                        if peso < 1e-18:
                            continue
                        M = [m0 + r0, m1 + r1, m2 + r2]
                        if sum(M) != k:
                            continue
                        m = [m0, m1, m2]
                        E = E_kappa(M, m, s)
                        tot += peso * E
                        nconf += 1
                        # configuracion MALA: J0 es union de clases
                        if all(mj == 0 or mj == Mj for mj, Mj in zip(m, M)):
                            mala += peso
                            aporte += peso * E
        t = tot ** (1.0 / (k - w)) if tot > 0 else 0.0
        tas.append(t)
        print(f"{k:>5} {w:>5} {nconf:>9} {tot:>14.6e} {t:>8.4f} {mala:>11.3e} "
              f"{aporte:>12.3e} {'CUMPLE' if t <= VARA else '!! EXCEDE':>9}", flush=True)
    print(f"\n(X-2) tasas: {[round(t,4) for t in tas]}")
    print(f"      cumple en todos: {all(t <= VARA for t in tas)}")
    print(f"      decrece: {all(tas[i+1] <= tas[i] + 1e-9 for i in range(len(tas)-1))}")
    print("\n(X-4) ⚠ ALCANCE: N = 1, justificado por 8b a k <= 12, no probado a k grande.")


if __name__ == "__main__":
    main()
