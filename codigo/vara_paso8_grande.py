"""La cadena a k GRANDE: como N resulto irrelevante (<1 %), E_p[|kappa|] se calcula con
N = 1 y queda todo en binomios -> se evalua a k = 24..384 sin enumerar nada.

Y se repara el arreglo adverso de J0: en vara_paso8b tome J0 = {1..w} con las clases
ORDENADAS, lo que hace que J0 se trague clases enteras (m_j = M_j) y fuerza |kappa_j| = 1.
Aca se barren TRES asignaciones de m_j:
   PROPORCIONAL   m_j ~ w M_j / k          (lo tipico si J0 es generico)
   ADVERSA        J0 llena clases enteras   (el caso 8c, que hay que excluir)
   CONCENTRADA    todo J0 en la clase mas grande

CRITERIOS FIJADOS ANTES
 (G-1) la tasa E_p[|kappa|]^{1/(k-w)} contra la vara 0,94143, en cada asignacion.
 (G-2) el DISCRIMINANTE: en la asignacion PROPORCIONAL la tasa debe (a) cumplir la vara en
       todos los k y (b) DECRECER hacia ~1/2, que es lo que el lema de §22 predice.
       Si decrece hacia 1/2 -> la cadena da la vara asintoticamente en el caso generico.
       Si se estanca por encima -> no alcanza y se declara.
 (G-3) la asignacion ADVERSA debe dar tasa ~1 (es 8c, la condicion a excluir). Si NO la da,
       mi diagnostico de 8c esta mal.
 (G-4) ⚠ ALCANCE: esto usa N = 1. Justificado por la medicion de 8b (<1 % a k <= 12), NO
       probado para k grande. Se declara.
"""

import argparse
from math import comb


def kraw(M, n, m):
    return sum((-1) ** j * comb(m, j) * comb(M - m, n - j) for j in range(n + 1))


def E_kappa(M, m, s):
    """E[|prod_j K_{n_j}(m_j)/C(M_j,n_j)|] bajo la hipergeometrica multivariada."""
    k = sum(M)
    num = den = 0.0
    for n0 in range(min(s, M[0]) + 1):
        for n1 in range(min(s - n0, M[1]) + 1):
            n2 = s - n0 - n1
            if n2 < 0 or n2 > M[2]:
                continue
            P = Q = 1.0
            for Mj, nj, mj in zip(M, [n0, n1, n2], m):
                P *= abs(kraw(Mj, nj, mj))
                Q *= comb(Mj, nj)
            num += P
            den += Q
    return num / den if den else float("nan")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ks", default="12,24,48,96,192")
    a = ap.parse_args()
    VARA = 0.94143
    print("La cadena a k grande, con N = 1 (justificado por 8b: N cambia < 1 %)")
    print(f"vara de T2 = {VARA}\n")
    print(f"{'k':>5} {'clases':>18} {'w':>5} {'s':>5} | "
          f"{'PROPORCIONAL':>22} | {'ADVERSA (8c)':>20} | {'CONCENTRADA':>20}")
    print(f"{'':>5} {'':>18} {'':>5} {'':>5} | {'E|k|      tasa':>22} | "
          f"{'E|k|      tasa':>20} | {'E|k|      tasa':>20}")
    filas = []
    for k in [int(x) for x in a.ks.split(",")]:
        M = [k // 3, k // 3, k - 2 * (k // 3)]
        w = s = k // 2
        # PROPORCIONAL
        mp = [round(w * Mj / k) for Mj in M]
        mp[2] += w - sum(mp)
        mp = [max(0, min(Mj, x)) for Mj, x in zip(M, mp)]
        if sum(mp) != w:
            mp[2] += w - sum(mp)
        # ADVERSA: llenar clases enteras desde la primera
        ma = []
        r = w
        for Mj in M:
            t = min(Mj, r)
            ma.append(t)
            r -= t
        # CONCENTRADA: todo en la clase mas grande
        jbig = max(range(3), key=lambda i: M[i])
        mc = [0, 0, 0]
        mc[jbig] = min(M[jbig], w)
        r = w - mc[jbig]
        for i in range(3):
            if i != jbig and r > 0:
                t = min(M[i], r)
                mc[i] += t
                r -= t
        cel = []
        for mm in (mp, ma, mc):
            E = E_kappa(M, mm, s)
            t = E ** (1.0 / (k - w)) if E > 0 else 0.0
            cel.append((E, t))
        filas.append((k, M, w, s, mp, ma, mc, cel))
        print(f"{k:>5} {str(M):>18} {w:>5} {s:>5} | "
              f"{cel[0][0]:>10.3e} {cel[0][1]:>10.4f} | "
              f"{cel[1][0]:>9.3e} {cel[1][1]:>9.4f} | "
              f"{cel[2][0]:>9.3e} {cel[2][1]:>9.4f}", flush=True)

    print("\n(G-2) DISCRIMINANTE sobre la asignacion PROPORCIONAL:")
    ts = [f[7][0][1] for f in filas]
    print(f"   tasas: {[round(t,4) for t in ts]}")
    cumple = all(t <= VARA for t in ts)
    decrece = all(ts[i+1] <= ts[i] + 1e-9 for i in range(len(ts)-1))
    print(f"   cumple la vara en todos: {cumple}")
    print(f"   decrece monotonamente:   {decrece}"
          + (f"   -> tiende a ~{ts[-1]:.3f}" if decrece else ""))
    if cumple and decrece and ts[-1] < 0.7:
        print("   ⟹ la cadena DA LA VARA en el caso generico, con margen creciente.")
    elif cumple:
        print("   ⟹ cumple, pero sin decrecimiento claro: se declara y no se extrapola.")
    else:
        print("   ⟹ NO cumple: la cadena no alcanza tal cual.")

    print("\n(G-3) la asignacion ADVERSA (8c) debe dar tasa ~1:")
    ta = [f[7][1][1] for f in filas]
    print(f"   tasas: {[round(t,4) for t in ta]}")
    print(f"   {'CONFIRMA 8c' if all(t > 0.99 for t in ta) else 'no da ~1: revisar el diagnostico'}")
    print("\n(G-4) ⚠ ALCANCE: usa N = 1, justificado por la medicion de 8b a k <= 12, "
          "NO probado a k grande.")


if __name__ == "__main__":
    main()
