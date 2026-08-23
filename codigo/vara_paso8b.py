"""PASO 8b: el peso N(n), ¿empuja a las esquinas?  Medicion DIRECTA de E_p[|kappa|].

⚠ POR QUE ESTE TEST. Mi argumento a favor era "las esquinas son secuencias desbalanceadas y
tienen menos grafos, asi que N las suprime". ES FALSO EN GENERAL: las tres clases tienen
bases de grado DISTINTAS (q, q-1, q-2), asi que N prefiere poner S en la clase de grado
BAJO -- o sea empuja HACIA una esquina, no en contra.

EL ARREGLO ESTRUCTURAL. |kappa(n)| = prod_j |kappa_j|, asi que una esquina en UNA clase no
hace |kappa| = 1: solo anula el aporte de esa clase. Para |kappa| = 1 harian falta las TRES
a la vez. Entonces lo que hay que medir es E_p[|kappa|] con el N verdadero.

CRITERIOS FIJADOS ANTES
 (P8-1) VERDAD: el contador N(d) se valida contra enumeracion exhaustiva a k <= 6, sobre
        TODAS las secuencias alcanzables. Una sola discrepancia aborta.
        ⚠ Una version previa (recursion memoizando grados ORDENADOS) fallo esto con 69
          discrepancias: mezclaba etiquetados. Por eso el criterio existe.
 (P8-2) EL DISCRIMINANTE: la tasa  E_p[|kappa|]^{1/(k-w)}  contra la vara 0,94143.
 (P8-3) CONTROL: contra la version con N == 1 (entropia sola), para aislar el aporte de N.
 (P8-4) ALCANCE: k <= 10. Se declara.
"""

import argparse
import itertools
from math import comb


def N_grados(d):
    """#grafos ETIQUETADOS con secuencia de grados d, por DP EXACTO sobre aristas.
    Recorre las C(k,2) aristas en orden fijo llevando el vector de demanda restante.
    No ordena nada, asi que no mezcla etiquetados."""
    k = len(d)
    if sum(d) % 2 or any(x < 0 or x > k - 1 for x in d):
        return 0
    pares = list(itertools.combinations(range(k), 2))
    quedan = [[0] * k for _ in range(len(pares) + 1)]
    for t in range(len(pares) - 1, -1, -1):
        a, b = pares[t]
        for v in range(k):
            quedan[t][v] = quedan[t + 1][v] + (1 if v in (a, b) else 0)
    estados = {tuple(d): 1}
    for t, (a, b) in enumerate(pares):
        nue = {}
        for st, cnt in estados.items():
            for usar in (0, 1):
                if usar and (st[a] == 0 or st[b] == 0):
                    continue
                ns = list(st)
                if usar:
                    ns[a] -= 1
                    ns[b] -= 1
                if any(ns[v] > quedan[t + 1][v] for v in range(k)):
                    continue
                key = tuple(ns)
                nue[key] = nue.get(key, 0) + cnt
        estados = nue
        if not estados:
            return 0
    return estados.get(tuple([0] * k), 0)


def kraw(M, n, m):
    return sum((-1) ** j * comb(m, j) * comb(M - m, n - j) for j in range(n + 1))


def validar():
    print("(P8-1) VERDAD: el DP contra enumeracion exhaustiva, k <= 6")
    malo = probadas = 0
    for k in (5, 6):
        pares = list(itertools.combinations(range(k), 2))
        bruto = {}
        for E in range(1 << len(pares)):
            deg = [0] * k
            for b, (i, j) in enumerate(pares):
                if E >> b & 1:
                    deg[i] += 1
                    deg[j] += 1
            t = tuple(deg)
            bruto[t] = bruto.get(t, 0) + 1
        for d, esperado in bruto.items():
            got = N_grados(list(d))
            probadas += 1
            if got != esperado:
                malo += 1
                if malo <= 3:
                    print(f"   FALLA k={k} d={d}: DP={got} bruto={esperado}")
    print(f"   secuencias probadas: {probadas}   discrepancias: {malo}"
          + ("  -> ABORTO" if malo else "  OK"))
    return malo == 0


def medir(k, usarN):
    M = [k // 3, k // 3, k - 2 * (k // 3)]
    q = k // 2 + 1
    c = []
    for j, Mj in enumerate(M):
        c += [q - j] * Mj
    if min(c) < 0:
        return None
    w = s = k // 2
    m = [sum(1 for i in range(w) if c[i] == q - j) for j in range(3)]
    num = den = 0.0
    for n0 in range(min(s, M[0]) + 1):
        for n1 in range(min(s - n0, M[1]) + 1):
            n2 = s - n0 - n1
            if n2 < 0 or n2 > M[2]:
                continue
            nn = [n0, n1, n2]
            d = []
            for j, Mj in enumerate(M):
                base = c[sum(M[:j])]
                d += [base + 1] * nn[j] + [base] * (Mj - nn[j])
            N = N_grados(d) if usarN else 1
            if N == 0:
                continue
            P = Q = 1.0
            for Mj, nj, mj in zip(M, nn, m):
                P *= abs(kraw(Mj, nj, mj))
                Q *= comb(Mj, nj)
            num += N * P
            den += N * Q
    if den == 0:
        return None
    E = num / den
    return M, m, s, w, E, (E ** (1.0 / (k - w)) if E > 0 else 0.0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", default="6,7,8,9,10")
    a = ap.parse_args()
    if not validar():
        return
    print("\n(P8-2)+(P8-3) E_p[|kappa|] con N VERDADERO contra la entropia sola")
    print(f"{'k':>3} {'clases':>12} {'m_j':>10} {'s':>3} {'w':>3} "
          f"{'E_p|k| (N real)':>16} {'tasa':>8} {'(N=1)':>12} {'tasa':>8} {'vs 0,941':>9}")
    for k in [int(x) for x in a.ks.split(",")]:
        r1 = medir(k, True)
        r0 = medir(k, False)
        if r1 is None or r0 is None:
            continue
        M, m, s, w, E1, t1 = r1
        _, _, _, _, E0, t0 = r0
        print(f"{k:>3} {str(M):>12} {str(m):>10} {s:>3} {w:>3} {E1:>16.6e} {t1:>8.4f} "
              f"{E0:>12.6e} {t0:>8.4f} "
              f"{'CUMPLE' if t1 <= 0.94143 else '!! EXCEDE':>9}")
    print(f"\n(P8-4) ALCANCE: k <= {a.ks.split(',')[-1]}. Se declara.")


if __name__ == "__main__":
    main()
