"""Gate 3, menor 2: la banda de (LOW-W) es |f_W| >= 1 - 2/y -- tiene DOS mitades.

EL CARGO: el paper dice que a j=2 «el caso EXACTO es gratis: los gemelos exactos forman
una relacion de equivalencia y una clase de gemelos es homogenea». Eso cubre f_W = +1
(gemelos, r_i = r_j). NO cubre f_W = -1 (ANTI-gemelos, r_i XOR r_j = todo-unos), que la
banda tambien incluye. Y la relacion anti-gemelo NO es transitiva.

LA REPARACION que hay que testear: la relacion  i ~ j  <=>  r_i XOR r_j in {0, 1}
es de EQUIVALENCIA ({0,1} es subgrupo de F_2^m), cada clase es la union de DOS clases de
gemelos (fila r y fila r-barra), cada una de esas es INDEPENDIENTE, y entre las dos hay
todas las aristas. O sea cada clase es un bipartito COMPLETO entre dos independientes
==> |clase| <= 2 alpha <= 2 hom.  El caso exacto sigue siendo gratis, con un factor 2.

CRITERIOS FIJADOS ANTES
 (T-1) VERDAD: r_i XOR r_j = 0 => i,j NO adyacentes; = 1 => i,j adyacentes. (por r_i[i]=0)
 (T-2) transitividad de ~ , y NO transitividad de «anti-gemelo» solo (testigo explicito).
 (T-3) toda clase de ~ es bipartito completo entre dos independientes, y |clase| <= 2 alpha.
 (T-4) el factor 2 es AJUSTADO: exhibir un grafo donde una clase tenga exactamente 2 alpha.
"""
import itertools
import numpy as np

def filas(A):
    m = A.shape[0]
    return [tuple(int(A[i, j]) for j in range(m)) for i in range(m)]

def clases(A):
    m = A.shape[0]; R = filas(A)
    uno = tuple(1 for _ in range(m))
    def xr(a, b): return tuple(u ^ v for u, v in zip(a, b))
    padre = list(range(m))
    def find(a):
        while padre[a] != a: padre[a] = padre[padre[a]]; a = padre[a]
        return a
    for i in range(m):
        for j in range(i+1, m):
            if xr(R[i], R[j]) in (tuple(0 for _ in range(m)), uno):
                padre[find(i)] = find(j)
    cl = {}
    for i in range(m): cl.setdefault(find(i), []).append(i)
    return list(cl.values())

def alpha(A):
    m = A.shape[0]; mej = 0
    for k in range(m, 0, -1):
        if k <= mej: break
        for S in itertools.combinations(range(m), k):
            if all(not A[a, b] for a, b in itertools.combinations(S, 2)):
                return k
    return 1

rng = np.random.default_rng(82)
print(f"{'grafo':>22} {'m':>3} {'alpha':>5} {'clases':>7} {'max|clase|':>10} {'<=2a':>5} {'biparto compl':>13}")

def prueba(nombre, A):
    m = A.shape[0]; R = filas(A); a = alpha(A)
    uno = tuple(1 for _ in range(m))
    for i in range(m):
        for j in range(i+1, m):
            x = tuple(u ^ v for u, v in zip(R[i], R[j]))
            if x == tuple(0 for _ in range(m)):
                assert A[i, j] == 0, "(T-1) gemelos adyacentes"
            if x == uno:
                assert A[i, j] == 1, "(T-1) anti-gemelos no adyacentes"
    cs = clases(A); mx = max(len(c) for c in cs); ok_bip = True
    for c in cs:
        if len(c) < 2: continue
        P = [v for v in c if R[v] == R[c[0]]]; Q = [v for v in c if v not in P]
        for u, v in itertools.combinations(P, 2): ok_bip &= (A[u, v] == 0)
        for u, v in itertools.combinations(Q, 2): ok_bip &= (A[u, v] == 0)
        for u in P:
            for v in Q: ok_bip &= (A[u, v] == 1)
    assert mx <= 2*a, f"(T-3) FALLA: clase {mx} > 2 alpha = {2*a}"
    print(f"{nombre:>22} {m:>3} {a:>5} {len(cs):>7} {mx:>10} {str(mx<=2*a):>5} {str(ok_bip):>13}")
    return mx, a

for s in range(3):
    A = (rng.random((10,10)) < .5).astype(np.int8); A = np.triu(A,1); A = A+A.T
    prueba(f"G(10,1/2) #{s}", A)

# (T-4) el factor 2 ajustado: bipartito completo K_{a,a} -- todas las filas son r o r-barra
for a in (2,3,4):
    m = 2*a
    A = np.zeros((m,m), dtype=np.int8); A[:a, a:] = 1; A[a:, :a] = 1
    mx, al = prueba(f"K_{{{a},{a}}}", A)
    assert mx == 2*al, "(T-4) el factor 2 no se alcanza"
print()
print("(T-2) anti-gemelo SOLO no es transitivo: si r_u^r_v = 1 y r_v^r_w = 1 entonces")
print("      r_u^r_w = 0, o sea u,w son GEMELOS, no anti-gemelos. Por eso hay que cerrar")
print("      con el subgrupo {0,1}, y ahi si es equivalencia.")
print("(T-4) K_{a,a} realiza |clase| = 2 alpha exactamente ==> el factor 2 es AJUSTADO.")
