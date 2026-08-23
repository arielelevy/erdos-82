"""PASO 8, criterio CORREGIDO. No hace falta que p evite TODAS las esquinas: basta que la
evite en la clase j* que carga el mayor m_j, porque las otras aportan factores <= 1.
Y como sum_j m_j = w, se tiene m_{j*} >= w/3, luego M_{j*} >= w/3: es una clase GRANDE.

Se mide P(n_{j*} in {0, M_{j*}}) bajo la hipergeometrica multivariada, y su tasa.
⚠ factor de entropia SOLO (falta el peso N(n)). Se declara.
"""
from math import comb
def P_esq_clase(k, Ms, s, j):
    """P(n_j = 0 o n_j = M_j) bajo Pi C(M_i,n_i)/C(k,s): hipergeometrica marginal."""
    Mj = Ms[j]; resto = k - Mj
    p0 = comb(resto, s)/comb(k, s) if s <= resto else 0.0
    pM = comb(resto, s-Mj)/comb(k, s) if 0 <= s-Mj <= resto else 0.0
    return p0 + pM
print("clase j* = la de mayor M_j (la que puede cargar el peso del caracter)")
print(f"{'k':>5} {'clases':>18} {'s':>4} {'w':>4} {'M_j*':>5} {'P(esq en j*)':>13} "
      f"{'tasa':>10} {'vs 0,941':>9}")
casos = []
for k in (12,24,48,96,192,384):
    casos.append((k, [k//3, k//3, k-2*(k//3)]))
    casos.append((k, [2, (k-2)//2, k-2-(k-2)//2]))
    casos.append((k, [1, 1, k-2]))
for k, M in casos:
    s = k//2; w = k//2
    j = max(range(3), key=lambda i: M[i])
    P = P_esq_clase(k, M, s, j)
    t = P**(1.0/(k-w)) if P > 0 else 0.0
    print(f"{k:>5} {str(M):>18} {s:>4} {w:>4} {M[j]:>5} {P:>13.4e} {t:>10.6f} "
          f"{'CUMPLE' if t <= 0.94143 else '!! EXCEDE':>9}")
print()
print("⚠ y el caso VERDADERAMENTE adverso: que la clase grande sea casi TODO k")
print("   (ahi n_j* ~ s y la esquina n_j* = M_j* se vuelve probable)")
for k in (48, 96, 192):
    for M0 in (k-4, k-8):
        M = [M0, (k-M0)//2, k-M0-(k-M0)//2]
        s = k//2; w = k//2
        j = 0
        P = P_esq_clase(k, M, s, j)
        t = P**(1.0/(k-w)) if P > 0 else 0.0
        print(f"{k:>5} {str(M):>18} {s:>4} {w:>4} {M[j]:>5} {P:>13.4e} {t:>10.6f} "
              f"{'CUMPLE' if t <= 0.94143 else '!! EXCEDE':>9}")
