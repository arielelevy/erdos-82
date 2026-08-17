"""El lema de patron prescrito para k-SWAPS: sumas de columna, spread, y el p_k de C4.

EL ALGEBRA. Con V subset S, W afuera, |V|=|W|=k, T = (S\\V) union W, y
d'_u = |N(u) cap (S\\V)| el grado inducido de u en S\\V:

    T es r-regular  <=>  |N(u) cap W| = r - d'_u =: t_u   para todo u en S\\V   [COLUMNAS]
                    y    |N(w) cap (S\\V)| + |N(w) cap W| = r  para todo w en W [LADO W]

    FACTIBILIDAD: existe r con t_u en {0..k} para todo u  <=>  max d' - min d' <= k
                  o sea SPREAD(S\\V) <= k.

⟹ el conteo del ultimo paso se parte en dos factores:
    #(V,W)  =  P(factible) * C(m-y,k) * prod_u [ C(k,t_u)/2^k ] * (lado W)

★ Y LA CORRECCION QUE ESTO TRAE. El p_k = C(2k,k)/4^k de C4 es la version t-PROMEDIADA de
la condicion de columnas: sum_t (C(k,t)/2^k)^2 = C(2k,k)/4^k (Vandermonde). O sea que
m^k p_k^y cuenta los swaps que PRESERVAN grados exactamente — el caso r = deg_S(u), que es
partir de un conjunto YA REGULAR. El ultimo paso del switching parte de phi > 0, y paga
ademas la FACTIBILIDAD, que es una condicion de SPREAD y que m^k p_k^y no contiene.
Eso engancha con lo que el repo ya tenia escrito por otro lado ("muchos conjuntos con
spread <= c sqrt(y log y) sale de concentracion sola"): la factibilidad ES esa condicion.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (K-1) IDENTIDAD, tolerancia 0: sum_t C(k,t)^2 / 4^k == C(2k,k)/4^k para k=1..12, y la
       tabla c_k = k/log2(1/p_k) tiene que reproducir la del repo (c=2,5 -> k~5-6;
       c=3 -> k=7; c=4 -> k=11) y el asintotico c_k = 2k/log2(pi k) a < 5 %.
 (K-2) CARACTERIZACION, tolerancia 0: el conteo por columnas+spread tiene que dar
       EXACTAMENTE el mismo numero que la enumeracion bruta de (V,W) con test de
       regularidad, sobre 200 S al azar en (16,6,k) y (20,7,k), k=1,2. Una sola
       discrepancia y no se lee nada mas.
 (K-3) EL COSTO DE LA FACTIBILIDAD: medir P(spread(S) <= s) y el exponente por vertice
       log(1/P)/y. Criterio: si ese exponente crece como log(y) (no como log(m)), el
       costo es exp(-Theta(y log log m)) contra un presupuesto exp(Theta(y log m)) y la
       ruta se paga con margen log m / log log m. Si creciera como log(m), NO se paga.
 (K-4) EL CONTEO CONDICIONAL: dada (S,V,r) factible, #W medido contra
       C(m-y,k) * prod_u C(k,t_u)/2^k. Criterio: la razon debe ser PLANA en m a (y,k)
       fijos (el lado W no depende de m) y decaer solo como poly(y) (el lado W aporta
       ~y^{-k/2}). Si decae exponencialmente en y, el modelo esta mal.
 (K-5) CONTROL DE REGRESION: a k=1 el avg_a sobre S uniforme tiene que reproducir lo ya
       medido (m=24,y=8 -> 0,0238; m=32,y=8 -> 0,0289; m=24,y=6 -> 0,620).
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import random
import sys
import time
from itertools import combinations


def gnp(m, rng):
    a = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                a[i] |= 1 << j
                a[j] |= 1 << i
    return a


# ---------------------------------------------------------------- (K-1)
def k1():
    print("(K-1) identidad de Vandermonde y la tabla c_k")
    mal = 0
    fil = []
    for k in range(1, 13):
        izq = sum(math.comb(k, t) ** 2 for t in range(k + 1))
        der = math.comb(2 * k, k)
        if izq != der:
            mal += 1
        pk = der / 4.0 ** k
        ck = k / math.log2(1 / pk)
        cas = 2 * k / math.log2(math.pi * k)
        fil.append((k, pk, ck, cas))
    print(f"      sum_t C(k,t)^2 == C(2k,k) para k=1..12: "
          f"{'OK (0 discrepancias)' if mal == 0 else f'{mal} FALLAS'}")
    print(f"      {'k':>3} {'p_k':>9} {'c_k':>7} {'2k/log2(pi k)':>14} {'error':>7}")
    for k, pk, ck, cas in fil:
        print(f"      {k:>3} {pk:>9.5f} {ck:>7.4f} {cas:>14.4f} "
              f"{abs(cas/ck-1)*100:>6.2f}%")
    for c in (2.5, 3.0, 4.0):
        kk = min((k for k, pk, ck, cas in fil if ck >= c), default=None)
        print(f"      c = {c}: primer k con c_k >= c  ->  k = {kk}")
    return mal


# ------------------------------------------------- conteo por columnas
def cuenta_columnas(A, m, S, V, y, k):
    """#W (por el algebra) tales que (S\\V) union W es regular. Devuelve (total, lista de
    (r, t_u dict, nW)) para las (V,r) factibles."""
    resto = [u for u in S if u not in V]
    maskR = 0
    for u in resto:
        maskR |= 1 << u
    dp = {u: (A[u] & maskR).bit_count() for u in resto}
    lo, hi = min(dp.values()), max(dp.values())
    if hi - lo > k:                                 # SPREAD > k  =>  infactible
        return 0, []
    fuera = [w for w in range(m) if not ((sum(1 << x for x in S) >> w) & 1)]
    tot = 0
    det = []
    for r in range(hi, lo + k + 1):
        if (y * r) % 2:                             # handshake
            continue
        t = {u: r - dp[u] for u in resto}
        nW = 0
        for W in combinations(fuera, k):
            mW = 0
            for w in W:
                mW |= 1 << w
            if any((A[u] & mW).bit_count() != t[u] for u in resto):
                continue
            if any((A[w] & maskR).bit_count() + (A[w] & mW).bit_count() != r for w in W):
                continue
            nW += 1
        tot += nW
        det.append((r, t, nW))
    return tot, det


def cuenta_bruta(A, m, S, V, y):
    resto = tuple(u for u in S if u not in V)
    maskS = sum(1 << x for x in S)
    fuera = [w for w in range(m) if not ((maskS >> w) & 1)]
    tot = 0
    for W in combinations(fuera, len(S) - len(resto)):
        T = resto + W
        mk = 0
        for u in T:
            mk |= 1 << u
        ds = [(A[u] & mk).bit_count() for u in T]
        if min(ds) == max(ds):
            tot += 1
    return tot


def k2(rng):
    print("\n(K-2) caracterizacion columnas+spread vs enumeracion bruta, tolerancia 0")
    ok = True
    for (m, y) in ((16, 6), (20, 7)):
        A = gnp(m, random.Random(82))
        for k in (1, 2):
            mal = 0
            for _ in range(200):
                S = tuple(sorted(rng.sample(range(m), y)))
                for V in combinations(S, k):
                    c1 = cuenta_columnas(A, m, S, V, y, k)[0]
                    c2 = cuenta_bruta(A, m, S, V, y)
                    if c1 != c2:
                        mal += 1
                    break                       # un V por S alcanza y es 200 x 2 x 2
            print(f"      m={m} y={y} k={k}: discrepancias = {mal}  "
                  f"{'OK' if mal == 0 else 'CARACTERIZACION MAL'}")
            ok = ok and mal == 0
    return ok


# ---------------------------------------------------------------- (K-3)
def k3(rng):
    print("\n(K-3) el costo de la factibilidad: P(spread(S) <= s) y su exponente por vertice")
    print(f"      {'m':>5} {'y':>3} {'s':>3} {'P':>10} {'log(1/P)/y':>11} "
          f"{'0,5*ln(y)':>10} {'ln(m/y)':>8}")
    res = []
    for m in (64, 256, 1024):
        A = gnp(m, random.Random(82))
        for y in (8, 12, 16):
            n = 200000
            cnt = {1: 0, 2: 0, 3: 0, 4: 0}
            for _ in range(n):
                S = rng.sample(range(m), y)
                mk = 0
                for u in S:
                    mk |= 1 << u
                ds = [(A[u] & mk).bit_count() for u in S]
                sp = max(ds) - min(ds)
                for s in cnt:
                    if sp <= s:
                        cnt[s] += 1
            for s in (2, 4):
                P = cnt[s] / n
                ex = math.log(1 / P) / y if P > 0 else float('inf')
                print(f"      {m:>5} {y:>3} {s:>3} {P:>10.3e} {ex:>11.4f} "
                      f"{0.5*math.log(y):>10.4f} {math.log(m/y):>8.4f}")
                res.append(dict(m=m, y=y, s=s, P=P, exp_por_y=ex))
    return res


# ---------------------------------------------------------------- (K-4)/(K-5)
def k45(rng):
    print("\n(K-4) conteo condicional: #W medido vs C(m-y,k)*prod C(k,t_u)/2^k")
    print(f"      {'m':>4} {'y':>3} {'k':>2} {'#factibles':>11} {'meas':>9} "
          f"{'pred':>11} {'razon':>9}")
    res = []
    for k in (1, 2):
        for (m, y) in ((20, 6), (24, 6), (32, 6), (20, 8), (24, 8), (32, 8),
                       (24, 10), (32, 10)):
            A = gnp(m, random.Random(82))
            nfac = 0
            sm = 0
            sp = 0.0
            n = 4000 if y <= 8 else 12000
            for _ in range(n):
                S = tuple(sorted(rng.sample(range(m), y)))
                for V in combinations(S, k):
                    tot, det = cuenta_columnas(A, m, S, V, y, k)
                    for (r, t, nW) in det:
                        nfac += 1
                        sm += nW
                        pr = math.comb(m - y, k)
                        for u in t:
                            pr *= math.comb(k, t[u]) / 2.0 ** k if 0 <= t[u] <= k else 0.0
                        sp += pr
                    break
            rz = sm / sp if sp else float('nan')
            print(f"      {m:>4} {y:>3} {k:>2} {nfac:>11} {sm:>9} {sp:>11.4g} "
                  f"{rz:>9.4f}  {'' if nfac >= 30 else '<< SIN PODER'}")
            res.append(dict(m=m, y=y, k=k, nfac=nfac, meas=sm, pred=sp, razon=rz))
    print("\n(K-5) control de regresion: avg_a sobre S uniforme a k=1")
    for (m, y, esperado) in ((24, 6, 0.620), (24, 8, 0.0238), (32, 8, 0.0289)):
        A = gnp(m, random.Random(82))
        n = 20000
        s = 0
        for _ in range(n):
            S = tuple(sorted(rng.sample(range(m), y)))
            for V in combinations(S, 1):
                s += cuenta_columnas(A, m, S, V, y, 1)[0]
        print(f"      m={m} y={y}: avg_a = {s/n:.5g}   esperado ~ {esperado}")
    return res


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "kswap_patron.json"
    rng = random.Random(11)
    t0 = time.time()
    mal = k1()
    ok = k2(rng)
    if mal or not ok:
        print("\n(K-1)/(K-2) fallaron: NO se leen (K-3)/(K-4).")
        sys.exit(1)
    r3 = k3(rng)
    r4 = k45(rng)
    with open(salida, "w") as f:
        json.dump(dict(k3=r3, k4=r4), f, indent=1)
    print(f"\nlisto en {time.time()-t0:.0f}s -> {salida}")


if __name__ == "__main__":
    main()
