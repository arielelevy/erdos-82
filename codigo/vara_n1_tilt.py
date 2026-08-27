"""(n1): la suma FIRMADA con N real = colapso + tilt producto + error sobre envolvente L1.

LA ESTRUCTURA (vara_1r_tipico S6 (n1)).
 - Colapso (PROBADO): con N = 1, E_p[kappa|ancla] = K_s^{(k)}(w)/C(k,s).
 - S12 de vara_krawtchouk: sobre la rebanada, Sum(d_i-dbar)^2 = const + 2 Sum_{i in S} c_i,
   LINEAL en n => el tilt de McKay-Wormald es PRODUCTO por clases: N^(n) ~ A prod w_j^{n_j}
   con w_j = 1+O(1/k).
 - El error aditivo e_n = N/N^ - 1 monta sobre la envolvente L1 E[|kappa|] (tasa 0,557->1/2,
   S39), NO sobre 1: la obstruccion de S13 no aplica aca.

DESCOMPOSICION QUE SE TESTEA:
   |Sum_n N PK|  <=  |Sum_n N^ PK|  +  max|e| * Sum_n N^ P|K|
   (PK = prod K_{n_j}(m_j), P|K| = prod |K|; N^ = ajuste log-lineal de N en n)

CRITERIOS, FIJADOS ANTES DE CORRER
 (T-1) EL OBJETO: tasa_N = |E_pN[kappa]|^{1/(k-w)} <= 0,94143 en TODAS las configuraciones
       probadas (k = 8, 10, 12; clases proporcionales y adversas; q central). Se reporta
       ademas ratio_N / ratio_{N=1} (el costo real del tilt, esperado e^{O(1)}).
 (T-2) EL AJUSTE: max|e_n| del ajuste log-lineal (minimos cuadrados en n con Sum n = s).
       Se reporta; el argumento solo necesita que el termino max|e|*L1 quede bajo la vara.
 (T-3) LA COTA ENSAMBLADA domina al exacto: |Sum N PK| <= |tilteado| + max|e|*L1-tilteada,
       en todas las configs, y su tasa <= 0,94143.
 (V)   VERDAD: N_grados es el DP ya validado (P8-1 de vara_paso8b, 7477 seq, 0 fallas).
"""

import itertools
import math
from math import comb

from vara_paso8b import N_grados, kraw


def configs(k):
    """(M, m, q): proporcional + dos adversas, q central."""
    w = k // 2
    t = k // 3
    Ms = [
        [t, t, k - 2 * t],                    # proporcional
        [2, (k - 2) // 2, k - 2 - (k - 2) // 2],  # una clase minuscula
    ]
    out = []
    for M in Ms:
        m = []
        resto = w
        for j, Mj in enumerate(M):
            mj = min(Mj, max(0, round(w * Mj / k)))
            mj = min(mj, resto)
            m.append(mj)
            resto -= mj
        m[-1] += resto
        if m[-1] > M[-1]:
            sobra = m[-1] - M[-1]
            m[-1] = M[-1]
            m[0] += sobra
        q = k // 2 + 1
        out.append((M, m, q))
    return out


def enum_n(M, s):
    for n0 in range(min(s, M[0]) + 1):
        for n1 in range(min(s - n0, M[1]) + 1):
            n2 = s - n0 - n1
            if 0 <= n2 <= M[2]:
                yield (n0, n1, n2)


def d_de_n(M, n, q):
    """secuencia de grados: clase j tiene base c_j = q - j (j = #{a+b}); n_j suben +1."""
    d = []
    for j, (Mj, nj) in enumerate(zip(M, n)):
        base = q - j
        d += [base + 1] * nj + [base] * (Mj - nj)
    return d


def main():
    VARA = 0.94143
    print("(n1): suma firmada con N real vs colapso (N=1), tilt y cota ensamblada\n")
    print(f"{'k':>4} {'M':>14} {'m':>11} {'s':>3} {'ratio_N':>12} {'tasa_N':>8} "
          f"{'ratio_1':>12} {'N/1':>6} {'max|e|':>8} {'ens/exacto':>10} {'tasa_ens':>9}")
    todos_ok = True
    for k in (8, 10, 12):
        w = s = k // 2
        for (M, m, q) in configs(k):
            ns = list(enum_n(M, s))
            Nv, PK, PC, PabsK = {}, {}, {}, {}
            for n in ns:
                d = d_de_n(M, n, q)
                Nv[n] = N_grados(d)
                pk = pabs = pc = 1
                for Mj, nj, mj in zip(M, n, m):
                    kv = kraw(Mj, nj, mj)
                    pk *= kv
                    pabs *= abs(kv)
                    pc *= comb(Mj, nj)
                PK[n], PabsK[n], PC[n] = pk, pabs, pc
            vivos = [n for n in ns if Nv[n] > 0]
            if not vivos:
                continue
            num = sum(Nv[n] * PK[n] for n in vivos)
            den = sum(Nv[n] * PC[n] for n in vivos)
            ratio_N = abs(num) / den
            ratio_1 = abs(kraw(k, s, w)) / comb(k, s)
            # ajuste log-lineal: log N = a + b1*n1 + b2*n2  (n0 = s - n1 - n2)
            import numpy as np
            X = np.array([[1.0, n[1], n[2]] for n in vivos])
            y = np.array([math.log(Nv[n]) for n in vivos])
            coef, *_ = np.linalg.lstsq(X, y, rcond=None)
            Nhat = {n: math.exp(coef[0] + coef[1] * n[1] + coef[2] * n[2]) for n in vivos}
            emax = max(abs(Nv[n] / Nhat[n] - 1) for n in vivos)
            # cota ensamblada
            tilt_sig = abs(sum(Nhat[n] * PK[n] for n in vivos))
            tilt_L1 = sum(Nhat[n] * PabsK[n] for n in vivos)
            cota = (tilt_sig + emax * tilt_L1) / ((1 - emax) * den / (1 + emax)) \
                if emax < 1 else float("inf")
            # el denominador exacto ya es den; la cota honesta:
            cota = (tilt_sig + emax * tilt_L1) / den * (1 + emax)
            tasa_N = ratio_N ** (1 / (k - w)) if ratio_N > 0 else 0.0
            tasa_e = cota ** (1 / (k - w)) if cota > 0 else 0.0
            ok = tasa_N <= VARA and cota >= ratio_N - 1e-12 and tasa_e <= VARA
            todos_ok &= ok
            print(f"{k:>4} {str(M):>14} {str(m):>11} {s:>3} {ratio_N:>12.3e} "
                  f"{tasa_N:>8.4f} {ratio_1:>12.3e} "
                  f"{(ratio_N/ratio_1 if ratio_1>0 else float('nan')):>6.2f} {emax:>8.3f} "
                  f"{(cota/ratio_N if ratio_N>0 else float('inf')):>10.2f} {tasa_e:>9.4f}"
                  + ("" if ok else "   !! FALLA"), flush=True)
    print(f"\n(T-1/T-3) todo bajo la vara y la cota domina: {todos_ok}")
    print("(T-2) max|e| reportado por fila; el argumento solo pide max|e|*L1 bajo la vara.")


if __name__ == "__main__":
    main()
