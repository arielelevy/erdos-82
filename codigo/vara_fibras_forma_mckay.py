"""Test de FORMA de la reduccion McKay (Thm 7) del lema de fibras.

Prediccion: en la clase ventana (exacto_w2), P(G[S0]=H | compat) = lambda^{e(H)} *
(1-lambda)^{C(t,2)-e(H)} * e^{o(1)} con lambda = densidad de la clase => sobre las 2^{C(t,2)}
fibras H de un mismo S0,

    log2 P(H|compat) ~ a + e(H) * log2(lambda/(1-lambda))     (LINEAL en e(H))

CRITERIOS, FIJADOS ANTES DE CORRER (k = 7, t = 3, exhaustivo, anclas sorteadas):
 (F-1) regresion de log2(P(H|compat)) sobre e(H): R^2 >= 0.9 en celdas con las 8 fibras
       no vacias (a k=7 hay ruido de tamano finito: se reporta).
 (F-2) la pendiente medida vs la predicha log2(lambda_hat/(1-lambda_hat)), con
       lambda_hat = (media de deg en compat)/(k-1): coincidencia reportada (a k=7 se
       espera acuerdo direccional, no fino).
"""

import math
import random

random.seed(82)


def compat_q(k, deg, am, bm):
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
    k = 7
    t = 3
    pares = [(i, j) for i in range(k) for j in range(i + 1, k)]
    npar = len(pares)
    S0_pares = [idx for idx, (i, j) in enumerate(pares) if i < t and j < t]
    nH = 1 << len(S0_pares)
    celdas = 0
    for intento in range(30):
        am = random.getrandbits(k)
        bm = random.getrandbits(k)
        por_H = [0] * nH
        cnt_H = [0] * nH
        deg_sum = 0
        tot = 0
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
            if compat_q(k, deg, am, bm):
                por_H[h] += 1
                tot += 1
                deg_sum += sum(deg)
        if tot < 200 or any(por_H[h] == 0 for h in range(nH)):
            continue
        celdas += 1
        lam_hat = (deg_sum / (tot * k)) / (k - 1)
        pend_pred = math.log2(lam_hat / (1 - lam_hat))
        xs = [bin(h).count("1") for h in range(nH)]
        ys = [math.log2(por_H[h] / cnt_H[h]) for h in range(nH)]
        n = nH
        mx = sum(xs) / n
        my = sum(ys) / n
        sxx = sum((x - mx) ** 2 for x in xs)
        sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        pend = sxy / sxx
        syy = sum((y - my) ** 2 for y in ys)
        r2 = (sxy * sxy) / (sxx * syy) if syy > 0 else 1.0
        print(f"celda {celdas}: compat={tot}  lambda_hat={lam_hat:.3f}  "
              f"pendiente medida={pend:+.3f}  predicha={pend_pred:+.3f}  R2={r2:.3f}")
        if celdas >= 8:
            break


if __name__ == "__main__":
    main()
