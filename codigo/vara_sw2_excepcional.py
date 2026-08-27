"""(SW-2): la clase excepcional del switching (vecindades casi-bipartito-completas entre
N(v1) y N(v2)) es rara dentro de la clase ventana. Test exhaustivo a k = 7.

CRITERIO (SW2-1), FIJADO ANTES: sobre todos los grafos compatibles (ensemble exacto_w2,
(a,b) sorteados), la fraccion con densidad e(N(v1),N(v2)) / (|N1||N2|) >= 0.9 debe ser
CHICA (reportada) y mucho menor que 1; la mediana de la densidad debe estar cerca de 1/2
(el valor entropico). A k = 7 no se puede pedir e^{-ck} numerico: se reporta la forma.
"""

import itertools
import random

random.seed(82)


def main():
    k = 7
    v1, v2 = 0, 1
    pares = [(i, j) for i in range(k) for j in range(i + 1, k)]
    npar = len(pares)
    idx = {p: n for n, p in enumerate(pares)}
    for intento in range(10):
        am = random.getrandbits(k)
        bm = random.getrandbits(k)
        alpha_fixed = bin(am).count("1")
        dens = []
        exc = 0
        tot = 0
        for E in range(1 << npar):
            deg = [0] * k
            adj = [0] * k
            for n, (i, j) in enumerate(pares):
                if (E >> n) & 1:
                    deg[i] += 1
                    deg[j] += 1
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
            # compat (exacto_w2)
            beta = bin(bm).count("1")
            ok_any = False
            for pa in (0, 1):
                pb = alpha_fixed - beta + pa
                if pb not in (0, 1):
                    continue
                q = alpha_fixed + pa
                s = 0
                ok = True
                for i in range(k):
                    ti = q + 1 - (deg[i] + ((am >> i) & 1) + ((bm >> i) & 1))
                    if ti not in (0, 1):
                        ok = False
                        break
                    s += ti
                if ok and s + pa + pb == q + 1:
                    ok_any = True
                    break
            if not ok_any:
                continue
            N1 = [u for u in range(k) if (adj[v1] >> u) & 1 and u != v2]
            N2 = [u for u in range(k) if (adj[v2] >> u) & 1 and u != v1]
            if not N1 or not N2:
                continue
            e12 = sum(1 for x in N1 for y in N2 if x != y and (adj[x] >> y) & 1)
            posibles = sum(1 for x in N1 for y in N2 if x != y)
            if posibles == 0:
                continue
            d = e12 / posibles
            dens.append(d)
            tot += 1
            if d >= 0.9:
                exc += 1
        if tot < 50:
            continue
        dens.sort()
        print(f"(a,b) sorteo {intento}: compatibles={tot}  mediana dens={dens[len(dens)//2]:.3f}  "
              f"frac(dens>=0.9)={exc/tot:.4f}")


if __name__ == "__main__":
    main()
