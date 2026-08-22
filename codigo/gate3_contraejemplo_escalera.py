"""Verificacion del contraejemplo del gate 3 a «C = 2 es el palomar trivial».

EL CARGO
--------
El §9 item 6 del paper afirma que la hipotesis de cociente M_{2q} >= M_q/C falla para
C < 2 y que «C = 2 es exactamente el palomar trivial». El referee dice DOS cosas:

 (a) NO EXISTE tal palomar. Si U tiene todos los grados de G[U] congruentes mod q, quedarse
     con la clase de residuo mod 2q mas popular pasa a U' ⊊ U, y los grados inducidos en
     G[U'] NO son los de G[U]: se les restan las aristas hacia U \ U'.
     ⚠ Es EXACTAMENTE la leccion que yo mismo escribi esta manana en
       escaleras_alternativas: «el palomar sobre clases falla SIEMPRE porque la propiedad
       que define la clase cambia al restringirse a ella». Y despues la use igual.

 (b) Y C = 2 es FALSO, con testigo de 12 vertices: M_2 = 12 (todos los grados impares) y
     M_4 = 4, o sea cociente 3 > 2.

VERIFICACION: exhaustiva sobre los 2^12 - 1 subconjuntos. Sin heuristicas.
"""

import itertools

ADJ = {
    0: [2, 7, 11], 1: [2, 5, 9], 2: [0, 1, 3, 4, 5, 6, 7, 9, 10], 3: [2, 6, 11],
    4: [2, 7, 8, 9, 10], 5: [1, 2, 6, 7, 9, 10, 11], 6: [2, 3, 5, 9, 11],
    7: [0, 2, 4, 5, 8, 9, 11], 8: [4, 7, 10], 9: [1, 2, 4, 5, 6, 7, 11],
    10: [2, 4, 5, 8, 11], 11: [0, 3, 5, 6, 7, 9, 10],
}
n = 12
A = [[0] * n for _ in range(n)]
for u, vs in ADJ.items():
    for v in vs:
        A[u][v] = A[v][u] = 1

# (0) el grafo es simetrico y sin lazos
for u in range(n):
    assert A[u][u] == 0
    for v in range(n):
        assert A[u][v] == A[v][u], "adyacencia NO simetrica"
gr = [sum(A[u]) for u in range(n)]
print("grados:", gr)
print("todos impares:", all(g % 2 for g in gr))

def M_q(q):
    """mayor |U| con todos los grados de G[U] congruentes mod q. EXHAUSTIVO."""
    mejor, testigo = 0, None
    for mask in range(1, 1 << n):
        U = [i for i in range(n) if mask >> i & 1]
        if len(U) <= mejor:
            continue
        ds = {sum(A[u][v] for v in U if v != u) % q for u in U}
        if len(ds) == 1:
            mejor, testigo = len(U), U
    return mejor, testigo

print()
print(f"{'q':>4} {'M_q':>5}  testigo")
res = {}
for q in (2, 4, 8, 16):
    m, t = M_q(q)
    res[q] = m
    print(f"{q:>4} {m:>5}  {t}")

print()
print(f"M_2 / M_4 = {res[2]}/{res[4]} = {res[2]/res[4]:.2f}")
if res[2] / res[4] > 2:
    print("  ==> EL CARGO ES CIERTO: el cociente supera 2, asi que la hipotesis uniforme")
    print("      falla ya para C < 3, POR TESTIGO FINITO -- sin invocar f = O(sqrt n).")
    print("      Y «C = 2 es el palomar» es falso.")
else:
    print("  ==> el cargo NO se sostiene con este testigo.")

print()
print("Y el segundo cargo, sobre mi «segunda derivacion independiente»:")
print("  yo escribi: en K_n una clase de tamano t pide t = 1 mod q, luego n = c mod q,")
print("              luego c(q) >= q.")
print("  ⚠ NO se sigue: si n = 1 mod q, entonces c = 1 funciona (K_n entero es una clase).")
for q in (4, 5, 7):
    for nn in (q + 1, 2 * q + 1):
        print(f"     q={q}, n={nn}: n mod q = {nn % q}  =>  c = {nn % q or q} basta"
              f"{'   <- c = 1, muy por debajo de q' if nn % q == 1 else ''}")
print("  ⟹ hace falta q | n para concluir c(q) >= q. Y aun asi acota el METODO DE")
print("    PARTICIONES, no el cociente M_q/M_{2q}: llamarla «segunda derivacion")
print("    independiente del mismo umbral» es una conflacion.")
