# G2_k17.py -- frente G2, blanco 2(a): fuerza bruta propia del contraejemplo de orden 17
#   H = K_{4,4} + (I_3 v K_2) + K_{1,3}   (union disjunta)
# y de los otros dos testigos que cita E2.  Sin DP, sin cotree: lista de aristas escrita a mano,
# test de P4 inducido sobre todas las 4-uplas, y recorrido de los 2^17 subconjuntos.
from itertools import combinations, permutations
import math


def grafo(n, aristas):
    adj = [0] * n
    for (u, v) in aristas:
        assert u != v
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def tiene_p4(adj):
    n = len(adj)
    for q in combinations(range(n), 4):
        for (a, b, c, d) in permutations(q):
            if a < d:  # cada camino una vez
                if (adj[a] >> b & 1) and (adj[b] >> c & 1) and (adj[c] >> d & 1) and not (adj[a] >> c & 1) \
                        and not (adj[a] >> d & 1) and not (adj[b] >> d & 1):
                    return True
    return False


def hD(adj, D):
    n = len(adj)
    best = 0
    arg = 0
    porventana = {}
    for S in range(1, 1 << n):
        k = S.bit_count()
        mn = n
        mx = -1
        T = S
        while T:
            v = (T & -T).bit_length() - 1
            T &= T - 1
            dv = (adj[v] & S).bit_count()
            if dv < mn:
                mn = dv
            if dv > mx:
                mx = dv
        if mx - mn <= D:
            if k > best:
                best, arg = k, S
            for a in range(max(mx - D, 0), mn + 1):
                if porventana.get(a, 0) < k:
                    porventana[a] = k
    return best, arg, porventana


def k44(o):
    return [(o + i, o + 4 + j) for i in range(4) for j in range(4)]


def estrella(o, hojas):
    return [(o, o + 1 + i) for i in range(hojas)]


# testigo 1: K44 (0..7) + I3 v K2 (8,9,10 indep; 11,12 adyacentes y a todos) + K13 (13 centro; 14,15,16)
t1 = k44(0) + [(11, 12)] + [(i, j) for i in (8, 9, 10) for j in (11, 12)] + estrella(13, 3)
# testigo 2: K44 + ((P3 + K1) v K1) + K13 : P3 = 8-9-10, K1 = 11, apice 12
t2 = k44(0) + [(8, 9), (9, 10)] + [(i, 12) for i in (8, 9, 10, 11)] + estrella(13, 3)
# testigo 3: K44 + K14 (8 centro; 9..12) + (I2 v K2) (13,14 indep; 15,16 adyacentes y a ambos)
t3 = k44(0) + estrella(8, 4) + [(15, 16)] + [(i, j) for i in (13, 14) for j in (15, 16)]

for nombre, ar in (("K44 + (I3 v K2) + K13", t1), ("K44 + ((P3+K1) v K1) + K13", t2), ("K44 + K14 + (I2 v K2)", t3)):
    adj = grafo(17, ar)
    deg = [a.bit_count() for a in adj]
    s = max(deg) - min(deg)
    D = s // 2
    p4 = tiene_p4(adj)
    h, arg, pv = hD(adj, D)
    # complemento: mismo h
    full = (1 << 17) - 1
    adjc = [(~adj[v]) & full & ~(1 << v) for v in range(17)]
    hc, _, _ = hD(adjc, D)
    print(f"{nombre}: n=17 aristas={len(ar)} grados={sorted(deg)} delta={min(deg)} Delta={max(deg)} s={s} D={D} "
          f"P4_inducido={p4} h={h} (complemento: h={hc}, P4={tiene_p4(adjc)}) techo(3n/5)={math.ceil(3*17/5)} "
          f"viola_E3f={h < math.ceil(3*17/5)}")
    print(f"   maximo por ventana [a,a+D]: {sorted(pv.items())}")
    print(f"   un S optimo: {[v for v in range(17) if arg >> v & 1]}")
print("FIN")
