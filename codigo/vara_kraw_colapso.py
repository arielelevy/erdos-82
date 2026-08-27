"""Lema del COLAPSO (candidato): la suma FIRMADA de los tres Krawtchouks es el
Krawtchouk global, independiente de la particion en clases.

    Sum_{n0+n1+n2=s} prod_j K_{n_j}^{(M_j)}(m_j)  =  K_s^{(k)}(w) ,
    k = Sum M_j,  w = Sum m_j.

Prueba (2 lineas): Sum_n K_n^{(M)}(m) z^n = (1-z)^m (1+z)^{M-m}; el producto sobre las
tres clases da (1-z)^w (1+z)^{k-w}, cuyo coeficiente de z^s es K_s^{(k)}(w). QED.

CONSECUENCIA. Bajo N = 1, p(n) = prod C(M_j,n_j)/C(k,s) y kappa(n) = prod K/C:
    E_p[kappa | clases] = K_s^{(k)}(w) / C(k,s)     PARA TODA PARTICION (M_j, m_j).
=> la media condicional FIRMADA al ancla no depende del ancla, y su tasa es la del
Krawtchouk central -> 1/2. La advertencia de S9 de vara_krawtchouk (tasa condicional
0,604 -> 0,654 CRECIENTE a k = 4,5,6) era el precio del |.| ADENTRO (cota L1 de |kappa|),
no del objeto firmado.

CRITERIOS, FIJADOS ANTES
 (C-1) identidad en ENTEROS, exhaustiva: k in {6, 9, 12}, TODAS las composiciones
       (M0,M1,M2) de k, TODOS los m_j <= M_j con Sum m = w para w in {2, k/2 (redondeado)},
       TODOS los s in {0..k}. Una discrepancia y el lema es falso.
 (C-2) consecuencia numerica: E_p1[kappa] reconstruido por clases == K_s(w)/C(k,s)
       (se sigue de C-1; se chequea aparte por redundancia en flotante).
"""

from math import comb
from itertools import product


def kraw(M, n, m):
    return sum((-1) ** j * comb(m, j) * comb(M - m, n - j) for j in range(n + 1))


def main():
    fallas = 0
    casos = 0
    for k in (6, 9, 12):
        ws = sorted({2, k // 2})
        for M0 in range(k + 1):
            for M1 in range(k - M0 + 1):
                M2 = k - M0 - M1
                for w in ws:
                    for m0 in range(min(w, M0) + 1):
                        for m1 in range(min(w - m0, M1) + 1):
                            m2 = w - m0 - m1
                            if m2 < 0 or m2 > M2:
                                continue
                            for s in range(k + 1):
                                lhs = 0
                                for n0 in range(min(s, M0) + 1):
                                    for n1 in range(min(s - n0, M1) + 1):
                                        n2 = s - n0 - n1
                                        if n2 < 0 or n2 > M2:
                                            continue
                                        lhs += (kraw(M0, n0, m0) * kraw(M1, n1, m1)
                                                * kraw(M2, n2, m2))
                                rhs = kraw(k, s, w)
                                casos += 1
                                if lhs != rhs:
                                    fallas += 1
                                    if fallas <= 5:
                                        print(f"!! FALLA k={k} M=({M0},{M1},{M2}) "
                                              f"m=({m0},{m1},{m2}) s={s}: {lhs} != {rhs}")
    print(f"(C-1) casos: {casos}   fallas: {fallas}"
          + ("  -> LEMA FALSO" if fallas else
             "   ==> COLAPSO EXACTO: la suma firmada ES K_s^{(k)}(w), para toda particion"))
    # (C-2) redundante, en flotante, un par de casos
    for (M, m, s) in (((4, 6, 6), (1, 2, 1), 8), ((5, 5, 6), (2, 2, 2), 8)):
        k, w = sum(M), sum(m)
        num = 0.0
        for n0 in range(min(s, M[0]) + 1):
            for n1 in range(min(s - n0, M[1]) + 1):
                n2 = s - n0 - n1
                if n2 < 0 or n2 > M[2]:
                    continue
                num += (kraw(M[0], n0, m[0]) * kraw(M[1], n1, m[1]) * kraw(M[2], n2, m[2]))
        lhs = num / comb(k, s)
        rhs = kraw(k, s, w) / comb(k, s)
        print(f"(C-2) M={M} m={m} s={s}: E_p1[kappa]={lhs:.12f}  K_s(w)/C={rhs:.12f}  "
              f"{'OK' if abs(lhs-rhs) < 1e-12 else '!! DISCREPA'}")


if __name__ == "__main__":
    main()
