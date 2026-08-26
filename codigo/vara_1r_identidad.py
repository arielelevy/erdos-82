"""Identidad por HOST: los pasos 1-4 de la cadena de la vara son algebra POR GRAFO,
asi que valen para cada core F de un host fijo. Enunciado (w PAR, J' = J0):

    sg_F := (-1)^{Sum_{i in J0} deg_F(i)}  =  (-1)^{wq} * (-1)^{|J0 cap S(F)|} * (-1)^{sa+sb}

con S(F) = {u in F : deg_F(u)+a_u+b_u = q+1} el alto-set del core (q el de su rebanada),
sa = |J0 cap N(a)|, sb = |J0 cap N(b)| -- CONSTANTES dado (J0,a,b).

Derivacion (identica al paso 4 del ensemble, vara_factorizacion):
    Sum_{i in J0} D_i = Sum_{i in J0} deg_F(i) + sa + sb ,   D_i = q + 1[i in S]
    => Sum deg = wq + |J0 cap S| - sa - sb .

CRITERIO (I-1): coincidencia EXACTA (tolerancia 0) sobre TODOS los cores compatibles de
20 hosts G(20,1/2), k = 6, w = 2, 6 J0 por host. Una falla y la identidad es falsa.
CONSECUENCIA SI PASA: por rebanada (q, pa fija), el signo del core es
CONSTANTE * (-1)^{|J0 cap S(F)|} => (1r) es equidistribucion de la PARIDAD DEL ALTO-SET
en J0 sobre los cores del host -- las mismas coordenadas que el ensemble (pasos 3-8).
"""

import itertools
import random


def main():
    k, w, m = 6, 2, 20
    fallas = 0
    total = 0
    for hseed in range(20):
        rng = random.Random(1000 + hseed)
        adj = [0] * m
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < 0.5:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
        pop = int.bit_count
        for _ in range(6):
            a, b = rng.sample(range(m), 2)
            resto = [v for v in range(m) if v not in (a, b)]
            J0 = rng.sample(resto, w)
            libres = [v for v in resto if v not in J0]
            J0mask = sum(1 << v for v in J0)
            sa = sum((adj[a] >> i) & 1 for i in J0)
            sb = sum((adj[b] >> i) & 1 for i in J0)
            for combo in itertools.combinations(libres, k - w):
                Fmask = J0mask
                for v in combo:
                    Fmask |= 1 << v
                alpha = pop(adj[a] & Fmask)
                beta = pop(adj[b] & Fmask)
                delta = alpha - beta
                if abs(delta) > 1:
                    continue
                Fv = J0 + list(combo)
                degs = {u: pop(adj[u] & Fmask) for u in Fv}
                cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
                for pa, pb in cand:
                    q = alpha + pa
                    ts = {}
                    ok = True
                    for u in Fv:
                        ti = q + 1 - (degs[u] + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1))
                        if ti not in (0, 1):
                            ok = False
                            break
                        ts[u] = ti
                    if not ok or sum(ts.values()) + pa + pb != q + 1:
                        continue
                    total += 1
                    sg = (-1) ** (sum(degs[i] for i in J0) & 1)
                    S_alto = sum(1 for u in Fv if ts[u] == 0)  # t=0 <=> D_u = q+1
                    j0_en_S = sum(1 for i in J0 if ts[i] == 0)
                    pred = (-1) ** ((w * q + j0_en_S - sa - sb) & 1)
                    if sg != pred:
                        fallas += 1
    print(f"(I-1) cores verificados: {total}   fallas: {fallas}"
          + ("  -> IDENTIDAD FALSA" if fallas else
             "   ==> sg_F = cte(rebanada) * (-1)^{|J0 cap S(F)|}  EXACTO"))


if __name__ == "__main__":
    main()
