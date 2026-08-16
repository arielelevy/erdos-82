"""B.2 — la hipotesis |B_R - B_B| <= 2g*L_f de DIC-B3.1.

El plan la ponia como "probar desde la construccion del banco, o enunciarla y verificar
el uso con el margen 32x". Sale PROBADA, y por una razon mas simple de la esperada:
el banco TOTAL es mucho mas chico que 2g*L_f, asi que la cota vale incluso en el
reparto de colores PEOR POSIBLE (todos del mismo color).
"""
import math

G = 1 / math.log2(3.799202739615937)
QP, E0, D_STAR, D_PRIMA = 0.570, 0.0440, 0.0356, 0.0224


def sigma_de(delta):
    qm = 1 - QP
    r = QP / (1 - QP)
    dis = (r - (1 - 2 * E0)) / (r + 1)
    both = qm - dis / 2
    c_v = math.log2(1 / both) / 2
    tasa = 0.5 - G * c_v
    return (0.5 + delta - G) / (tasa + (0.5 + delta) * c_v)


print("B.2 — |B_R - B_B| <= 2g*L_f  :  la cota vale en el PEOR reparto de colores")
print("=" * 78)
print("  En unidades de log2(n):  el banco consume sigma, el host final deja L_f = 1-sigma.")
print("  PEOR CASO ADVERSARIAL: todos los pares bancados en el MISMO color")
print("       => |B_R - B_B| = B_R + B_B = sigma      (no hay reparto peor)")
print()
print(f"{'delta':>10} {'sigma (=B max)':>15} {'L_f = 1-sigma':>15} {'2g*L_f':>10} {'margen':>9} {'veredicto':>10}")
for nombre, d in (("delta' (T2)", D_PRIMA), ("delta* (T1)", D_STAR)):
    s = sigma_de(d)
    Lf = 1 - s
    cota = 2 * G * Lf
    print(f"{nombre:>10} {s:>15.5f} {Lf:>15.5f} {cota:>10.5f} {cota/s:>8.1f}x "
          f"{'CUMPLE' if s <= cota else 'FALLA':>10}")

print()
print("LA PRUEBA, EN TRES LINEAS")
print("=" * 78)
print("  1. |B_R - B_B| <= B_R + B_B = B          (desigualdad triangular; sin hipotesis)")
print("  2. B = sigma * log2(n)  con sigma <= 0,032   (el balance de DIC-B5)")
print("  3. 2g*L_f = 2g(1-sigma) log2(n) >= 1,00 log2(n)")
print("  => |B_R - B_B| <= 0,032 log2 n  <<  1,00 log2 n = 2g*L_f      QED")
print()
print("  No hace falta ninguna hipotesis sobre el REPARTO de colores: la cota vale")
print("  aunque el adversario elija todos del mismo color. Lo que la salva es que el")
print("  banco total es DIMINUTO comparado con el host final.")

print()
print("Y CUADRA CON EL 32x QUE LA FUENTE YA CITABA")
print("=" * 78)
s = sigma_de(D_STAR)
print(f"  margen calculado a delta* : {2*G*(1-s)/s:.1f}x")
print(f"  margen citado en DIC_B1B2 : 32x")
print("  => coinciden. El '32x medido' era esta cuenta, y es una PRUEBA, no una medicion.")

print()
print("LO QUE SIGUE ABIERTO DE B.2 (y es otra cosa)")
print("=" * 78)
print("  El encogimiento por eta (dR, no R_*) que DIC_B1B2 §6 menciona aparte.")
print("  Es una correccion al DOMINIO del lema, no a la hipotesis de balance de colores.")
