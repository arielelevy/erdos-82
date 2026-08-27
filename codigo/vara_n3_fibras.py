"""(n3) Lema de FIBRAS (candidato): pinnear las aristas internas de t vertices cuesta
a lo sumo k^{O(t^2)} en la probabilidad de compatibilidad.

    P(compat | G[S0] = H)  <=  k^{O(t^2)} * P(compat)      para todo H sobre S0, |S0| = t.

Es el unico insumo tecnico de la decorrelacion de pares del puente tipico
(vara_teorema_ensemble S4): con el, P_t <= k^{O(t^2)} P^2 para t chico, y la cota cruda
P_t <= P cubre t grande; los dos regimenes se solapan a k = Theta(log m).

TEST (exhaustivo, ensemble de exacto_w2): k = 6, 7; (a,b) sorteados (5 pares); t = 2, 3;
todas las asignaciones H de las C(t,2) aristas internas de S0 = primeros t vertices.
    ratio(H) = P(compat | G[S0]=H) / P(compat)
CRITERIOS, FIJADOS ANTES
 (F3-1) max_H ratio(H) FINITO y moderado (reportado); si alguna fibra tiene compat > 0
        con ratio que crece fuerte de k=6 a k=7 (factor > k), el lema esta en duda.
 (F3-2) se reporta tambien min_H ratio(H) sobre fibras no vacias (la dispersion total).
"""

import itertools
import random

random.seed(82)


def compat(k, deg, am, bm):
    alpha = bin(am).count("1")
    beta = bin(bm).count("1")
    for pa in (0, 1):
        pb = alpha - beta + pa
        if pb not in (0, 1):
            continue
        q = alpha + pa
        s = 0
        ok = True
        for i in range(k):
            ti = q + 1 - (deg[i] + ((am >> i) & 1) + ((bm >> i) & 1))
            if ti != 0 and ti != 1:
                ok = False
                break
            s += ti
        if ok and s + pa + pb == q + 1:
            return True
    return False


def main():
    for k in (6, 7):
        pares = [(i, j) for i in range(k) for j in range(i + 1, k)]
        npar = len(pares)
        print(f"\nk = {k}:")
        for t in (2, 3):
            S0_pares = [idx for idx, (i, j) in enumerate(pares) if i < t and j < t]
            nH = 1 << len(S0_pares)
            filas = []
            for _ in range(5):
                am = random.getrandbits(k)
                bm = random.getrandbits(k)
                tot_compat = 0
                por_H = [0] * nH
                cnt_H = [0] * nH
                for E in range(1 << npar):
                    deg = [0] * k
                    for idx, (i, j) in enumerate(pares):
                        if (E >> idx) & 1:
                            deg[i] += 1
                            deg[j] += 1
                    h = 0
                    for pos, idx in enumerate(S0_pares):
                        if (E >> idx) & 1:
                            h |= 1 << pos
                    cnt_H[h] += 1
                    if compat(k, deg, am, bm):
                        tot_compat += 1
                        por_H[h] += 1
                if tot_compat == 0:
                    continue
                P = tot_compat / (1 << npar)
                ratios = []
                for h in range(nH):
                    if cnt_H[h] == 0:
                        continue
                    Ph = por_H[h] / cnt_H[h]
                    ratios.append(Ph / P)
                filas.append((max(ratios), min(r for r in ratios)))
            if filas:
                mx = max(f[0] for f in filas)
                mn = min(f[1] for f in filas)
                print(f"  t={t}: max_H ratio = {mx:.3f}   min_H ratio = {mn:.3f}   "
                      f"({len(filas)} sorteos de (a,b) con compat > 0)")


if __name__ == "__main__":
    main()
