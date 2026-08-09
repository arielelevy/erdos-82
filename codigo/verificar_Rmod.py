# Verificacion del Lema R1 (nota R2_Rmod): estructura lineal de las frecuencias malas.
#  (a) a -> M_a lineal, nucleo = constantes por componente (paridad si conexo)
#  (b) sesgo cubo: |E_x[(-1)^{Q_a(x)}]| <= 2^{-rank(M_a)/2}, con la formula exacta
#      |E|^2 = |E_{h in ker M}[(-1)^{Q(h)}]| * 2^{-rank}  (Weyl differencing)
#      => |E| in {0, 2^{-rank/2}}. Se valida contra fuerza bruta.
#  (c) ejemplo blow-up de estrella + aleatorio en bloques: 2^{k-1} frecuencias de rango 2
#      (las constantes por bloque), sesgo slice ~ 1/2: muchas malas, contadas por la
#      estructura de bloques (cota por el gap de casi-gemelos).
import itertools, random

def rank_f2(rows, m):
    rows = [r for r in rows if r]
    r = 0
    for bit in range(m):
        piv = None
        for i, row in enumerate(rows):
            if (row >> bit) & 1:
                piv = i; break
        if piv is None:
            continue
        p = rows.pop(piv)
        rows = [row ^ p if (row >> bit) & 1 else row for row in rows]
        r += 1
    return r

def kernel_basis(rows, m):
    # resuelve M h = 0 (M simetrica dada por filas bitmask)
    rows = list(rows); pivots = {}
    reduced = []
    for row in rows:
        cur = row
        for b, pr in pivots.items():
            if (cur >> b) & 1:
                cur ^= pr
        if cur:
            b = (cur & -cur).bit_length() - 1
            pivots[b] = cur
            reduced.append((b, cur))
    base = []
    piv_bits = set(pivots.keys())
    for free in range(m):
        if free in piv_bits:
            continue
        h = 1 << free
        for b in sorted(piv_bits, reverse=True):
            row = pivots[b]
            if bin(row & h).count('1') & 1:
                h ^= 1 << b
        base.append(h)
    return base

def M_of(adjG, a_mask, m):
    return [(adjG[u] & (a_mask if not (a_mask >> u) & 1 else ~a_mask)) & ((1 << m) - 1)
            for u in range(m)]
    # (M_a)_{uv} = A_{uv} & (a_u xor a_v): si a_u=0 quedan vecinos con a_v=1 y viceversa

def eB_par(B, h, m):
    s = 0
    for u in range(m):
        if (h >> u) & 1:
            s += bin(B[u] & h).count('1')
    return (s // 2) & 1

def cube_bias_bruteforce(B, m):
    tot = 0
    for x in range(1 << m):
        tot += -1 if eB_par(B, x, m) else 1
    return tot / (1 << m)

def cube_bias_kernel(B, m):
    r = rank_f2(list(B), m)
    kb = kernel_basis(B, m)
    tot = 0
    for bits in range(1 << len(kb)):
        h = 0
        for i, k in enumerate(kb):
            if (bits >> i) & 1:
                h ^= k
        tot += -1 if eB_par(B, h, m) else 1
    Ek = tot / (1 << len(kb))
    return r, Ek     # |E|^2 = |Ek| * 2^{-r} (Ek in {0, +-1} si Q lineal en el radical)

if __name__ == '__main__':
    rng = random.Random(82)
    m = 10
    adjG = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < 0.5:
            adjG[u] |= 1 << v; adjG[v] |= 1 << u

    print("== (b) cubo: formula kernel vs fuerza bruta, y |E| <= 2^{-r/2} ==")
    peor = 0.0; viol = 0
    for _ in range(30):
        a = rng.randrange(1, (1 << m) - 1)
        B = M_of(adjG, a, m)
        bf = cube_bias_bruteforce(B, m)
        r, Ek = cube_bias_kernel(B, m)
        pred2 = abs(Ek) * 2 ** (-r)          # |E|^2 predicho
        err = abs(bf * bf - pred2)
        peor = max(peor, err)
        if abs(bf) > 2 ** (-r / 2) + 1e-12:
            viol += 1
    print(f"  30 frecuencias: err max |E|^2 vs formula = {peor:.2e}; violaciones de 2^(-r/2): {viol}")

    print("\n== (a) nucleo = {0, 1} para host conexo ==")
    nucleo = [a for a in range(1 << m) if all(x == 0 for x in M_of(adjG, a, m))]
    print(f"  |nucleo| = {len(nucleo)}  (esperado 2: 0 y todo-unos)  {sorted(nucleo) == [0, (1 << m) - 1]}")

    print("\n== (c) blow-up de estrella (k=4 bloques de 5, m=20) + aleatorio en bloques ==")
    m2 = 20; k = 4; bs = 5
    adj2 = [0] * m2
    for u in range(bs):                       # V0 x resto: completo
        for v in range(bs, m2):
            adj2[u] |= 1 << v; adj2[v] |= 1 << u
    for b in range(k):                        # aleatorio dentro de cada bloque
        blk = range(b * bs, (b + 1) * bs)
        for u, v in itertools.combinations(blk, 2):
            if rng.random() < 0.5:
                adj2[u] |= 1 << v; adj2[v] |= 1 << u
    print("  frecuencias constantes por bloque (alpha_0 = 0, T subconjunto de hojas):")
    for T in range(1, 8):
        a = 0
        for i in range(3):
            if (T >> i) & 1:
                a |= ((1 << bs) - 1) << ((i + 1) * bs)
        r = rank_f2(M_of(adj2, a, m2), m2)
        # sesgo slice MC
        tot = 0; tr = 60000; y = 6
        for _ in range(tr):
            S = rng.sample(range(m2), y)
            mask = 0; e = 0
            for v in S:
                e += bin(M_of(adj2, a, m2)[v] & mask).count('1') if False else 0
            # e_B(S) con B = M_of: recomputar bien
        # (sesgo por MC con B fijo)
        B = M_of(adj2, a, m2)
        tot = 0
        for _ in range(tr):
            S = rng.sample(range(m2), y)
            h = 0
            for v in S:
                h |= 1 << v
            tot += -1 if eB_par(B, h, m2) else 1
        print(f"    T={T:03b}: rank(M_a) = {r}   sesgo_slice(y=6) = {tot/tr:+.3f}")
    print("  control: 5 frecuencias aleatorias (no constantes por bloque):")
    for _ in range(5):
        a = rng.randrange(1, (1 << m2) - 1)
        r = rank_f2(M_of(adj2, a, m2), m2)
        print(f"    a aleatoria: rank(M_a) = {r}")
