"""Colapso MULTICLASE: la identidad de vara_kraw_colapso vale para CUALQUIER numero de
clases (la prueba por generatriz es agnostica al numero):

    Sum_{c1+...+cJ = s} prod_j K_{c_j}^{(M_j)}(m_j)  =  K_s^{(k)}(w),   k = Sum M, w = Sum m.

Es el ingrediente de (3a) del termino (3): con 16 clases de PERFIL, la parte simetrica
T_null colapsa igual que la de 3 clases.

CRITERIO (MC-1): identidad en ENTEROS sobre particiones aleatorias en J = 4, 6, 8 clases,
k = 10..16, todos los s. Una falla y es falso.
"""

import random
from math import comb
from itertools import product

random.seed(82)


def kraw(M, n, m):
    return sum((-1) ** j * comb(m, j) * comb(M - m, n - j) for j in range(n + 1))


def suma_multiclase(Ms, ms, s):
    J = len(Ms)
    tot = 0

    def rec(j, resto, acc):
        nonlocal tot
        if j == J - 1:
            if 0 <= resto <= Ms[j]:
                tot += acc * kraw(Ms[j], resto, ms[j])
            return
        for c in range(min(resto, Ms[j]) + 1):
            rec(j + 1, resto - c, acc * kraw(Ms[j], c, ms[j]))

    rec(0, s, 1)
    return tot


def main():
    fallas = casos = 0
    for J in (4, 6, 8):
        for _ in range(6):
            k = random.randint(10, 16)
            # particion aleatoria de k en J partes >= 1
            cortes = sorted(random.sample(range(1, k), J - 1))
            Ms = [b - a for a, b in zip([0] + cortes, cortes + [k])]
            ms = [random.randint(0, M) for M in Ms]
            w = sum(ms)
            for s in range(k + 1):
                lhs = suma_multiclase(Ms, ms, s)
                rhs = kraw(k, s, w)
                casos += 1
                if lhs != rhs:
                    fallas += 1
                    if fallas <= 3:
                        print(f"!! FALLA J={J} Ms={Ms} ms={ms} s={s}: {lhs} != {rhs}")
    print(f"(MC-1) casos: {casos}   fallas: {fallas}"
          + ("  -> FALSO" if fallas else "   ==> el colapso vale para J clases, J arbitrario"))


if __name__ == "__main__":
    main()
