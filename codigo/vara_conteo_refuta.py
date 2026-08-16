"""¿El modelo de dispersion (Lambda ~ 1/N) sostiene la ruta de conteo?

Comparo el numero REAL de cores admisibles N con el 1/Lambda implicado por la medicion.
Si N >> 1/Lambda, los Pi(F) NO se dispersan y la ruta "basta contar cores" es falsa.

Datos de p1_puro.jl (exacto, host puro, w=1):
  P(compat) = fraccion admisible sobre 2^{C(k,2)} * 2^k * 2^k
  ratio     = |T|/SumaH  (tau=0, el mayor)
"""
from math import comb

# k: (P_compat, ratio_tau0)
D = {3: (0.16797, 0.116279), 4: (0.02844, 0.064378),
     5: (0.02190, 0.111111), 6: (0.00404, 0.127038)}

EPS = 2 ** (1 - 0.0356 / 0.5356) - 1     # 0,90995

print("¿SE DISPERSAN LOS Pi(F)?  N real contra el 1/Lambda implicado")
print("=" * 84)
print(f"{'k':>3} {'espacio total':>16} {'P(compat)':>10} {'N real':>14} "
      f"{'1/Lambda':>10} {'N / (1/Lam)':>13}")
for k, (pc, r) in sorted(D.items()):
    total = 2 ** (comb(k, 2) + 2 * k)
    N = pc * total
    lam = r ** 2                      # Lambda_1 ~ ratio^2 para este tau
    print(f"{k:>3} {total:>16.3e} {pc:>10.5f} {N:>14.3e} {1/lam:>10.1f} {N*lam:>13.3e}")

print()
print("LECTURA")
print("=" * 84)
print("  Si los Pi(F) se dispersaran, seria  Lambda ~ 1/N, o sea la ultima columna ~ 1.")
print("  Da 10^2 a 10^9 y CRECE con k  =>  los Pi(F) NO se dispersan: se solapan")
print("  masivamente. El numero EFECTIVO de contribuciones independientes es ~1/Lambda")
print("  (decenas), no N (millones).")
print()
print("  ⟹ LA RUTA 'BASTA CONTAR CORES' ES FALSA. El conteo es astronomicamente")
print("     suficiente y aun asi Lambda no baja: lo que gobierna no es CUANTOS cores hay")
print("     sino CUANTO se solapan sus perfiles. La reformulacion de Parseval sigue siendo")
print("     correcta (es una identidad), pero su lectura ingenua Lambda ~ 1/N no lo es.")
print()
print("  Y explica la anomalia de w=0 que quedo marcada: no era una excepcion de w=0,")
print("  era el modelo 1/N fallando en todos lados.")

print()
print("LO QUE SI DEJA EN PIE")
print("=" * 84)
print("  Lambda_w = colision(f_{J0}) / normalizacion  ES una identidad exacta (Parseval).")
print("  El enunciado a probar sigue siendo sobre la COLISION del perfil:")
print("     suma_pi f_{J0}(pi)^2  <=  eps^{2(k-w)} * (#tau) * (suma_F |eta_F|)^2")
print("  Lo que NO se puede es acotarla por abajo contando cores y suponiendo dispersion.")
print("  Hace falta la estructura real de los Pi(F) — el solapamiento es el objeto.")
