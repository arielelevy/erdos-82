# G2_gen.py -- frente G2, blanco 2(c): generador PROPIO de cografos conexos con grado maximo acotado.
# No usa nada de E2.  Metodo distinto del autor (el autor complementa uniones de conexos y filtra despues;
# aca se genera directamente por cotree canonico con PODA por grado):
#   conexo de orden n >= 2  =  join de >= 2 "co-partes" (K1 o disconexo); un vertice de una co-parte P de
#   orden k tiene grado deg_P(v) + (n - k), asi que Delta <= Dm  <=>  Delta(P) <= Dm - (n - k) para toda P.
#   disconexo de orden n    =  multiconjunto de >= 2 conexos, cada uno con Delta <= Dm.
# Cada grafo se interna por clave canonica (tipo, tupla ordenada de ids de hijos): cotree canonico unico.
#
# uso: python G2_gen.py Dm salida.txt [ncheck]
#   escribe todos los conexos de orden 2..2*Dm con Delta <= Dm:  "n mindeg maxdeg m0,m1,...(hex) | cotree"
# Controles (se imprimen):
#   (1) sin poda, #cografos de orden n = A000084(n) para n <= ncheck;
#   (2) la lista podada conn(n, Dm) coincide como conjunto con {G en conn(n, sin poda) : Delta(G) <= Dm}, n <= ncheck.
import sys

sys.setrecursionlimit(10000)
A000084 = [None, 1, 2, 4, 10, 24, 66, 180, 522, 1532, 4624, 14136, 43930, 137908, 437502, 1399068, 4507352]

GN = [1]
GMX = [0]
GMN = [0]
GK = ["L"]
GCH = [()]
INTERN = {("L", ()): 0}


def mk(kind, ch):
    key = (kind, ch)
    g = INTERN.get(key)
    if g is not None:
        return g
    n = sum(GN[c] for c in ch)
    if kind == "U":
        mx = max(GMX[c] for c in ch)
        mn = min(GMN[c] for c in ch)
    else:
        mx = max(GMX[c] + n - GN[c] for c in ch)
        mn = min(GMN[c] + n - GN[c] for c in ch)
    g = len(GN)
    GN.append(n)
    GMX.append(mx)
    GMN.append(mn)
    GK.append(kind)
    GCH.append(ch)
    INTERN[key] = g
    return g


def multiconjuntos(n, lista_de):
    """todos los multiconjuntos de >= 2 piezas con ordenes que suman n; lista_de(k) = piezas de orden k."""
    out = []
    cur = []

    def rec(rem, maxsz, maxidx):
        if rem == 0:
            if len(cur) >= 2:
                out.append(tuple(sorted(cur)))
            return
        for sz in range(min(rem, maxsz), 0, -1):
            Ls = lista_de(sz)
            top = min(maxidx + 1, len(Ls)) if sz == maxsz else len(Ls)
            for i in range(top):
                cur.append(Ls[i])
                rec(rem - sz, sz, i)
                cur.pop()

    rec(n, n - 1, 10 ** 18)
    return out


MEMO_C = {}
MEMO_D = {}


def conn(n, Dm):
    if Dm < 0:
        return []
    Dm = min(Dm, n - 1)
    key = (n, Dm)
    r = MEMO_C.get(key)
    if r is not None:
        return r
    if n == 1:
        r = [0]
    else:
        if Dm < 1:
            r = []
        else:
            def cop(k):
                d2 = Dm - (n - k)
                if d2 < 0:
                    return []
                return [0] if k == 1 else disc(k, d2)
            r = [mk("J", ch) for ch in multiconjuntos(n, cop)]
    MEMO_C[key] = r
    return r


def disc(n, Dm):
    if Dm < 0:
        return []
    Dm = min(Dm, n - 2)   # un disconexo de orden n tiene Delta <= n-2
    key = (n, Dm)
    r = MEMO_D.get(key)
    if r is not None:
        return r
    r = [mk("U", ch) for ch in multiconjuntos(n, lambda k: conn(k, Dm))]
    MEMO_D[key] = r
    return r


def adyacencia(g):
    """lista de mascaras de adyacencia (vertices 0..n-1)."""
    if GK[g] == "L":
        return [0]
    out = []
    off = 0
    blocks = []
    for c in GCH[g]:
        a = adyacencia(c)
        blocks.append((off, len(a)))
        out.extend(m << off for m in a)
        off += len(a)
    if GK[g] == "J":
        full = (1 << off) - 1
        for (o, k) in blocks:
            blk = ((1 << k) - 1) << o
            for v in range(o, o + k):
                out[v] |= full & ~blk
    return out


def cotree(g):
    if GK[g] == "L":
        return "1"
    return GK[g] + "(" + ",".join(cotree(c) for c in GCH[g]) + ")"


if __name__ == "__main__":
    Dm = int(sys.argv[1])
    salida = sys.argv[2]
    ncheck = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    # control (1)
    for n in range(1, ncheck + 1):
        c = len(conn(n, n))
        d = len(disc(n, n)) if n >= 2 else 0
        ok = (c + d == A000084[n]) and (n == 1 or c == d)
        print(f"control1 n={n} conexos={c} disconexos={d} total={c+d} A000084={A000084[n]} ok={ok}", flush=True)
        assert ok
    # control (2)
    for n in range(2, ncheck + 1):
        A = set(conn(n, Dm))
        B = set(g for g in conn(n, n) if GMX[g] <= Dm)
        print(f"control2 n={n} podado={len(A)} filtrado={len(B)} iguales={A == B}", flush=True)
        assert A == B
    tot = 0
    with open(salida, "w") as f:
        f.write("1 0 0 0 | 1\n")   # K1 (solo entra en los pares con delta = 0)
        for n in range(2, 2 * Dm + 1):
            L = conn(n, Dm)
            for g in L:
                assert GN[g] == n and GMX[g] <= Dm and GMN[g] >= 1
                adj = adyacencia(g)
                # chequeo literal de grados contra la adyacencia
                degs = [m.bit_count() for m in adj]
                assert max(degs) == GMX[g] and min(degs) == GMN[g]
                f.write(f"{n} {GMN[g]} {GMX[g]} " + ",".join(format(m, "x") for m in adj) + " | " + cotree(g) + "\n")
            tot += len(L)
            print(f"orden {n}: {len(L)} conexos con Delta <= {Dm} (acumulado {tot})", flush=True)
    print(f"FIN total={tot}", flush=True)
