"""CIERRE DEL PASO 8: los dos items, en cerrado, y verificados.

ITEM 1 -- P(J0 union de clases). J0 es union de clases  <=>  los valores de a_i+b_i en J0
y fuera de J0 son DISJUNTOS. Con a_i+b_i in {0,1,2} de probabilidades (1/4,1/2,1/4):
      P = sum_{V propio no vacio} p_V^w (1 - p_V)^{k-w}
Con w = k/2 el termino dominante es V = {1} y V = {0,2} (p = 1/2), dando 2 * 2^{-k}; los
otros cuatro dan (3/16)^{k/2} = 0,433^k, mas chico. ⟹ P ~ 2^{1-k}, tasa ~ 1/4.

ITEM 2 -- la cota. Con N = 1, p(n) = prod_j C(M_j,n_j)/C(k,s), asi que los binomiales SE
CANCELAN contra los denominadores de kappa:
      E_p[|kappa|] = (1/C(k,s)) sum_{n_0+n_1+n_2=s} prod_j |K_{n_j}^{(M_j)}(m_j)|
y como el LEMA de la integral Beta es UNIFORME EN n:
      E_p[|kappa|] <= (#terminos) * prod_j B_j / C(k,s),   B_j = (2^{M_j}/pi) B(...)
con #terminos <= (s+1)^2. ★ NO HAY PROBLEMA DE ESQUINAS: el lema no depende de n.

CRITERIOS FIJADOS ANTES
 (C8-1) la cota del item 2 debe DOMINAR el E_p[|kappa|] exacto en toda celda.
 (C8-2) su TASA debe cumplir la vara 0,94143 y decrecer.
 (C8-3) el item 1: la formula cerrada debe coincidir con un Monte Carlo de P(J0 union).
 (C8-4) ⚠ ALCANCE: usa N = 1 (justificado por 8b: <1 % a k <= 12, no probado a k grande).
"""

import argparse
from math import comb, exp, lgamma, log, pi

import numpy as np


def kraw(M, n, m):
    return sum((-1) ** j * comb(m, j) * comb(M - m, n - j) for j in range(n + 1))


def logB_lema(M, m):
    """log de la cota del lema:  (2^M/pi) * B((m+1)/2, (M-m+1)/2)."""
    return (M * log(2) - log(pi) + lgamma((m + 1) / 2) + lgamma((M - m + 1) / 2)
            - lgamma(M / 2 + 1))


def E_exacto(M, m, s):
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
    return num / comb(sum(M), s)


def cota_lema(M, m, s):
    k = sum(M)
    lg = sum(logB_lema(Mj, mj) for Mj, mj in zip(M, m))
    lg += 2 * log(s + 1) - (lgamma(k + 1) - lgamma(s + 1) - lgamma(k - s + 1))
    return exp(lg)


def P_union(k, w):
    """(item 1) formula cerrada."""
    pv = {(0,): 0.25, (1,): 0.5, (2,): 0.25, (0, 1): 0.75, (0, 2): 0.5, (1, 2): 0.75}
    return sum(p ** w * (1 - p) ** (k - w) for p in pv.values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", default="12,16,24,32,48,64")
    a = ap.parse_args()
    VARA = 0.94143
    print("(C8-1)+(C8-2) la cota del ITEM 2 contra el exacto")
    print(f"{'k':>5} {'clases':>16} {'m_j':>14} {'s':>4} {'E exacto':>12} "
          f"{'cota lema':>12} {'dom':>5} {'tasa cota':>10} {'vs 0,941':>9}")
    ok = True
    tasas = []
    for k in [int(x) for x in a.ks.split(",")]:
        M = [k // 3, k // 3, k - 2 * (k // 3)]
        w = s = k // 2
        m = [round(w * Mj / k) for Mj in M]
        m[2] += w - sum(m)
        m = [max(0, min(Mj, x)) for Mj, x in zip(M, m)]
        if sum(m) != w:
            m[2] += w - sum(m)
        ex = E_exacto(M, m, s)
        c = cota_lema(M, m, s)
        dom = ex <= c * (1 + 1e-9)
        ok &= dom
        t = c ** (1.0 / (k - w)) if c > 0 else 0.0
        tasas.append(t)
        print(f"{k:>5} {str(M):>16} {str(m):>14} {s:>4} {ex:>12.4e} {c:>12.4e} "
              f"{'si' if dom else 'NO':>5} {t:>10.4f} "
              f"{'CUMPLE' if t <= VARA else '!! EXCEDE':>9}")
    print(f"\n(C8-1) la cota domina en todas: {ok}")
    dec = all(tasas[i + 1] <= tasas[i] + 1e-9 for i in range(len(tasas) - 1))
    print(f"(C8-2) tasas: {[round(t,4) for t in tasas]}   decrece: {dec}")

    print("\n(C8-3) ITEM 1: P(J0 union de clases), formula cerrada contra Monte Carlo")
    print(f"{'k':>5} {'w':>4} {'cerrada':>12} {'2^{1-k}':>12} {'MonteCarlo':>12} "
          f"{'tasa':>8} {'vs 0,941':>9}")
    rng = np.random.default_rng(82)
    for k in (10, 12, 14, 16, 20):
        w = k // 2
        Pc = P_union(k, w)
        T = 2_000_000 if k <= 14 else 400_000
        ab = (rng.integers(0, 2, (T, k)) + rng.integers(0, 2, (T, k)))
        dentro = [set(np.unique(r[:w])) for r in ab[:min(T, 200_000)]]
        fuera = [set(np.unique(r[w:])) for r in ab[:min(T, 200_000)]]
        mc = sum(1 for d, f in zip(dentro, fuera) if not (d & f)) / len(dentro)
        t = Pc ** (1.0 / (k - w)) if Pc > 0 else 0.0
        print(f"{k:>5} {w:>4} {Pc:>12.4e} {2.0**(1-k):>12.4e} {mc:>12.4e} {t:>8.4f} "
              f"{'CUMPLE' if t <= VARA else '!! EXCEDE':>9}")
    print("\n(C8-4) ⚠ ALCANCE: usa N = 1, justificado por 8b a k <= 12.")


if __name__ == "__main__":
    main()
