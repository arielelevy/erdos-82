# Test prefijado de (R-modulacion): la identidad exacta mod-2
#   2^y P(deg_S = eps mod 2) = sum_{c subset S} (-1)^{c.eps} (-1)^{Q_c(S)}
# predice que una frecuencia mala coherente (c = S inter a) mueve los conteos
# ADITIVAMENTE en +2*sigma (aparece dos veces: c y S\c).
#
# Host contraejemplo (bloque A0 x Y completo, aleatorio dentro de clases):
#   sigma = E[(-1)^{e_B(S)}] ~ +0.5,  xi = E[(-1)^{|S inter a|+e_B(S)}] ~ +0.5
# CRITERIO (fijado ANTES de correr):
#   dif_par  = (2^y N_par/C)_contra - (2^y N_par/C)_control  en [0.6, 1.4]  (pred +2*sigma ~ +1)
#   dif_impar = idem impar                                    en [0.6, 1.4]  (pred +2*xi   ~ +1)
# Control: mismas clases y aleatorio interno, bloque cruzante aleatorio p=1/2 (sin malas).
import itertools, random, math

def hosts(m, seed):
    rng = random.Random(seed)
    contra = [0] * m
    A0 = list(range(m // 2)); A1 = list(range(m // 2, m)); Y = A1[:m // 4]
    for u in A0:
        for v in Y:
            contra[u] |= 1 << v; contra[v] |= 1 << u
    dentro = [0] * m
    for clase in (A0, A1):
        for u, v in itertools.combinations(clase, 2):
            if rng.random() < 0.5:
                dentro[u] |= 1 << v; dentro[v] |= 1 << u
    control = [0] * m
    for u in A0:
        for v in A1:
            if rng.random() < 0.5:
                control[u] |= 1 << v; control[v] |= 1 << u
    ce = [contra[i] | dentro[i] for i in range(m)]
    co = [control[i] | dentro[i] for i in range(m)]
    return ce, co, (1 << m) - (1 << (m // 2))   # a_mask = A1

def censo(adj, m, y, a_mask, B):
    n_par = n_impar = 0
    sesgo = sesgo_shift = 0
    C = 0
    for S in itertools.combinations(range(m), y):
        mask = 0
        for v in S:
            mask |= 1 << v
        degs = [bin(adj[v] & mask).count('1') for v in S]
        pares = sum(1 for d in degs if d % 2 == 0)
        if pares == y:
            n_par += 1
        elif pares == 0:
            n_impar += 1
        eB = 0
        for v in S:
            if (a_mask >> v) & 1:
                eB += bin(B[v] & mask & ~a_mask).count('1')
        sg = -1 if eB & 1 else 1
        sesgo += sg
        ka = bin(mask & a_mask).count('1')
        sesgo_shift += sg * (-1 if ka & 1 else 1)
        C += 1
    return n_par, n_impar, sesgo / C, sesgo_shift / C, C

if __name__ == '__main__':
    m, y = 24, 8
    ce, co, a_mask = hosts(m, 82)
    Bce = [ce[v] & (~a_mask if (a_mask >> v) & 1 else a_mask) for v in range(m)]
    Bco = [co[v] & (~a_mask if (a_mask >> v) & 1 else a_mask) for v in range(m)]
    res = {}
    for nombre, adj, B in (("contraejemplo", ce, Bce), ("control", co, Bco)):
        n_par, n_impar, sg, sgs, C = censo(adj, m, y, a_mask, B)
        f = (1 << y) / C
        res[nombre] = (n_par * f, n_impar * f, sg, sgs)
        print(f"{nombre:14s}: 2^y*P(par)={n_par*f:.3f}  2^y*P(impar)={n_impar*f:.3f}  "
              f"sigma={sg:+.3f}  xi={sgs:+.3f}   (N_par={n_par}, N_impar={n_impar})")
    dpar = res["contraejemplo"][0] - res["control"][0]
    dimp = res["contraejemplo"][1] - res["control"][1]
    sg, sgs = res["contraejemplo"][2], res["contraejemplo"][3]
    print(f"\ndif_par   = {dpar:+.3f}   pred +2*sigma = {2*sg:+.3f}   criterio [0.6, 1.4]: "
          f"{'CUMPLE' if 0.6 <= dpar <= 1.4 else 'FALLA'}")
    print(f"dif_impar = {dimp:+.3f}   pred +2*xi    = {2*sgs:+.3f}   criterio [0.6, 1.4]: "
          f"{'CUMPLE' if 0.6 <= dimp <= 1.4 else 'FALLA'}")
