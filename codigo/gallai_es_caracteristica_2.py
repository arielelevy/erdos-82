"""¿POR QUE el caso base modular existe a q=2 y no a q>=3?  No es falta de esfuerzo: es
caracteristica 2, y dos veces.

LA REDUCCION DE GALLAI A ALGEBRA LINEAL
---------------------------------------
Gallai: V se parte en V1, V2 con G[V1] y G[V2] de grados todos PARES. Sea x el indicador de
V1, A la adyacencia y D = diag(d_v). Entonces
    v en V1  =>  (Ax)_v = 0
    v en V2  =>  (A(1-x))_v = 0  <=>  d_v + (Ax)_v = 0  <=>  (Ax)_v = d_v
o sea, en las dos ramas,   (Ax)_v + d_v x_v = d_v,   es decir

        (A + D) x  =  d        sobre F_2,   y   d = diag(A + D)  porque A_vv = 0.

⟹ Gallai <== «para toda M simetrica sobre F_2, diag(M) esta en el espacio de filas de M».

LA PRUEBA DE ESA LEMA, y los dos lugares donde muere fuera de caracteristica 2
------------------------------------------------------------------------------
Si y esta en el nucleo de M, entonces
        0 = y^T M y = sum_i M_ii y_i^2  +  2 sum_{i<j} M_ij y_i y_j
                    = sum_i M_ii y_i                              (*)
                    = <diag(M), y>
⟹ diag(M) es ortogonal a ker(M), o sea diag(M) en rowspace(M).  ∎

En (*) se usan DOS cosas, y las dos son de caracteristica 2:
   (1)  2 sum_{i<j} ... = 0        <- char 2
   (2)  y_i^2 = y_i                <- F_2 (el cuerpo primo de char 2)

Sobre Z/4 fallan las dos: 2 no es 0, y y^2 != y (por ejemplo 2^2 = 0 != 2). Y Z/4 ni siquiera
es cuerpo, asi que «ortogonal al nucleo = espacio de filas» tampoco vale.
⟹ el caso base del q=2 NO es un caso facil de una familia: es un fenomeno de char 2.

LO QUE ESTE SCRIPT VERIFICA, prefijado
  (G-1) la lema sobre F_2: diag(M) en rowspace(M) para TODA M simetrica. Exhaustivo n <= 4,
        aleatorio n = 5..40. Si falla una sola, la reduccion esta mal.
  (G-2) el contraejemplo sobre Z/4: buscar M simetrica sobre Z/4 con diag(M) FUERA del
        modulo generado por las filas. Si existe, queda probado que la lema no transfiere.
  (G-3) el control de que la reduccion es correcta: resolver (A+D)x = d sobre F_2 en grafos
        aleatorios y VERIFICAR a mano que las dos partes inducen grados pares.

USO
    python gallai_es_caracteristica_2.py
"""

import itertools

import numpy as np

RNG = np.random.default_rng(82)


def rref_f2(M):
    M = M.copy() % 2
    filas, cols = M.shape
    piv = []
    r = 0
    for c in range(cols):
        s = None
        for i in range(r, filas):
            if M[i, c]:
                s = i
                break
        if s is None:
            continue
        M[[r, s]] = M[[s, r]]
        for i in range(filas):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        piv.append(c)
        r += 1
        if r == filas:
            break
    return M[:r], piv


def en_espacio_filas_f2(M, b):
    R, piv = rref_f2(M)
    v = b.copy() % 2
    for i, c in enumerate(piv):
        if v[c]:
            v ^= R[i]
    return not v.any()


def resolver_f2(M, b):
    """resuelve M x = b sobre F_2; devuelve x o None."""
    n = M.shape[1]
    Aug = np.concatenate([M % 2, (b % 2).reshape(-1, 1)], axis=1)
    R, piv = rref_f2(Aug)
    if any(p == n for p in piv):
        return None
    x = np.zeros(n, dtype=np.int8)
    for i, c in enumerate(piv):
        x[c] = R[i, n]
    return x


print("¿Por que el caso base modular vive en q=2 y no en q>=3?")
print("=" * 88)

# ---------------------------------------------------------------- (G-1)
print("\n[G-1] diag(M) en rowspace(M) para toda M simetrica sobre F_2")
fallos = 0
tot = 0
for n in (2, 3, 4):
    ij = [(i, j) for i in range(n) for j in range(i, n)]
    for bits in range(1 << len(ij)):
        M = np.zeros((n, n), dtype=np.int8)
        for t, (i, j) in enumerate(ij):
            if bits >> t & 1:
                M[i, j] = M[j, i] = 1
        tot += 1
        if not en_espacio_filas_f2(M, np.diag(M).copy()):
            fallos += 1
print(f"      exhaustivo n <= 4: {tot} matrices simetricas, fallos = {fallos}")
for n in (5, 10, 20, 40):
    f = 0
    for _ in range(200):
        M = (RNG.random((n, n)) < 0.5).astype(np.int8)
        M = np.triu(M); M = M + M.T - np.diag(np.diag(M))
        if not en_espacio_filas_f2(M, np.diag(M).copy()):
            f += 1
    print(f"      aleatorio n = {n:>2}: 200 matrices, fallos = {f}")
    fallos += f
print(f"      => {'LA LEMA VALE (0 fallos en total)' if fallos == 0 else 'FALLA'}")

# ---------------------------------------------------------------- (G-2)
print("\n[G-2] ¿y sobre Z/4?  Busqueda exhaustiva de contraejemplo, n = 2")


def en_modulo_filas_z4(M, b):
    """¿b esta en el Z/4-modulo generado por las filas de M?  n=2: fuerza bruta."""
    n = M.shape[0]
    for coef in itertools.product(range(4), repeat=n):
        v = np.zeros(n, dtype=int)
        for i, c in enumerate(coef):
            v = (v + c * M[i]) % 4
        if np.array_equal(v, b % 4):
            return True
    return False


ctra = None
n = 2
for vals in itertools.product(range(4), repeat=3):     # M00, M01, M11
    M = np.array([[vals[0], vals[1]], [vals[1], vals[2]]], dtype=int)
    if not en_modulo_filas_z4(M, np.diag(M).copy()):
        ctra = M
        break
if ctra is None:
    print("      n = 2: no hay contraejemplo. (No prueba que valga: probar n mayor.)")
else:
    print(f"      ★ CONTRAEJEMPLO sobre Z/4 a n = 2:\n{ctra}")
    print(f"        diag = {np.diag(ctra)}, y NO esta en el modulo generado por las filas.")
    print("        ⟹ la lema NO transfiere a Z/4, y con ella se cae la reduccion de Gallai.")

# ---------------------------------------------------------------- (G-3)
print("\n[G-3] control: resolver (A+D)x = d y verificar Gallai A MANO")
ok = 0
for n in (8, 12, 16, 24, 32):
    for _ in range(40):
        A = (RNG.random((n, n)) < 0.5).astype(np.int8)
        A = np.triu(A, 1); A = A + A.T
        d = A.sum(axis=1) % 2
        M = (A + np.diag(A.sum(axis=1))) % 2
        x = resolver_f2(M, d)
        assert x is not None, "el sistema tendria que ser SIEMPRE resoluble"
        for parte in (x, 1 - x):
            U = [v for v in range(n) if parte[v]]
            for v in U:
                dv = sum(1 for u in U if u != v and A[v, u])
                assert dv % 2 == 0, "Gallai FALLA: grado impar en una parte"
        ok += 1
print(f"      {ok} grafos, las dos partes con grados pares en todos. OK")
print()
print("CONCLUSION: el caso base del q=2 descansa en que diag(M) esta en el espacio de filas")
print("de toda simetrica sobre F_2, y esa lema usa DOS veces la caracteristica 2 (2x = 0 y")
print("y^2 = y). No es un caso facil de una familia: es un fenomeno de char 2, y por eso el")
print("peldano q >= 3 lleva 30 anos quieto.")
