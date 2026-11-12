# E2_certifica.py — certificado INDEPENDIENTE (no usa el DP ni E2_lib.jl).
# Lee un cotree en notación U(...)/J(...)/1 (también Kc, Ic como abreviatura de J/U de c hojas),
# construye la adyacencia, verifica que no hay P4 inducido, calcula s y h = h_{⌊s/2⌋} por fuerza
# bruta sobre los 2^n subconjuntos, y lo compara con ⌈3n/5⌉.
import sys, itertools, math
import numpy as np

def parse(s):
    pos = 0
    def node():
        nonlocal pos
        c = s[pos]
        if c == '1':
            pos += 1; return ('L',)
        if c in 'KI' and s[pos+1].isdigit():
            j = pos + 1
            while j < len(s) and s[j].isdigit(): j += 1
            k = int(s[pos+1:j]); pos = j
            return ('J' if c == 'K' else 'U', [('L',)] * k) if k > 1 else ('L',)
        assert c in 'UJ' and s[pos+1] == '('
        pos += 2; ch = [node()]
        while s[pos] == ',':
            pos += 1; ch.append(node())
        assert s[pos] == ')'; pos += 1
        return (c, ch)
    t = node(); assert pos == len(s); return t

def build(t):
    if t[0] == 'L': return [[0]]
    mats = [build(c) for c in t[1]]
    n = sum(len(m) for m in mats)
    A = [[1 if t[0] == 'J' else 0] * n for _ in range(n)]
    off = 0
    for m in mats:
        k = len(m)
        for i in range(k):
            for j in range(k):
                A[off+i][off+j] = m[i][j]
        off += k
    return A

def has_p4(A):
    n = len(A)
    for q in itertools.combinations(range(n), 4):
        for p in itertools.permutations(q):
            if p[0] < p[3] and A[p[0]][p[1]] and A[p[1]][p[2]] and A[p[2]][p[3]] and not A[p[0]][p[2]] and not A[p[0]][p[3]] and not A[p[1]][p[3]]:
                return True
    return False

def hD_all(A):
    n = len(A)
    A = np.array(A, dtype=np.int8)
    N = 1 << n
    idx = np.arange(N, dtype=np.int64)
    bits = ((idx[:, None] >> np.arange(n)) & 1).astype(np.int8)       # N x n
    size = bits.sum(1)
    deg = bits.astype(np.int16) @ A.astype(np.int16)                    # grados hacia S
    big = 10**4
    dmax = np.where(bits == 1, deg, -big).max(1)
    dmin = np.where(bits == 1, deg, big).min(1)
    spr = dmax - dmin; spr[0] = 0
    h = np.zeros(n, dtype=int)
    for D in range(n):
        h[D] = size[spr <= D].max()
    return h

if __name__ == "__main__":
    for line in sys.argv[1:]:
        t = parse(line); A = build(t); n = len(A)
        degs = [sum(r) for r in A]; s = max(degs) - min(degs)
        p4 = has_p4(A)
        h = hD_all(A)
        hh = h[s // 2]
        need = math.ceil(3 * n / 5)
        print(f"{line}\n  n={n} grados={sorted(degs)} s={s} D={s//2} P4_inducido={p4} h={hh} techo(3n/5)={need} h/n={hh/n:.4f}  {'VIOLA E3f' if (s >= 2 and hh < need) else 'no viola'}")
        print("  h_D (D=0..s):", list(h[:s+1]), " pisos E3d:", [n * (D + 1) // (s + 1) for D in range(s + 1)])
