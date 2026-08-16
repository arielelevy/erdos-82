"""(H2) uniforme en la escala: el paso que faltaba para quitar la hipotesis espectral.

La absorcion de F.2(2) vale en el tope de escala. Falta que valga en CADA escala que la
recursion visita. El costo por escala EMPEORA al bajar (m_i^{-kappa} crece si m_i baja),
asi que la pregunta es hasta donde baja la recursion.
"""
import math

G = 1 / math.log2(3.799202739615937)        # piso GNNW
DELTA_STAR, DELTA_PRIMA = 0.0356, 0.0224
B0 = 0.20                                    # bautizado 2026-08-16
KAPPA = B0 / 4                               # la banda: delta < kappa


def balance(qp, e0, delta=DELTA_STAR):
    """El balance de DIC-B5 (dicb_balance_corregido.py). Devuelve sigma, que es la
    fraccion de log2(n) que consume el bancado."""
    qm = 1 - qp
    r = qp / (1 - qp)
    dis = (r - (1 - 2 * e0)) / (r + 1)
    both = qm - dis / 2
    c_v = math.log2(1 / both) / 2
    tasa = 0.5 - G * c_v
    sig = (0.5 + delta - G) / (tasa + (0.5 + delta) * c_v)
    return dict(both=both, c_v=c_v, tasa=tasa, sigma=sig, dprime=G + tasa * sig - 0.5)


b = balance(0.570, 0.0440)
sigma = b["sigma"]
print("1. HASTA DONDE BAJA LA RECURSION")
print("=" * 72)
print(f"   both = {b['both']:.4f}   c_v = {b['c_v']:.4f}   tasa = {b['tasa']:.5f}")
print(f"   delta' = {b['dprime']:.5f}   (control: debe dar 0,0224)  "
      f"{'OK' if abs(b['dprime']-DELTA_PRIMA) < 5e-5 else 'MAL'}")
print(f"\n   sigma = {sigma:.5f}  <- la fraccion de log2(n) que consume el bancado")
print(f"   => la escala TERMINAL es  m_f = n^(1-sigma) = n^{1-sigma:.4f}")
print(f"      o sea que la recursion NO baja a escala chica: se queda en n^0,97.")

print()
print("2. LA COTA DE UNION SOBRE LAS ESCALAS")
print("=" * 72)
print("   por escala, la pata localizada se absorbe con prob <= ell * m_i^(-kappa)")
print("   y en toda la recursion  m_i >= m_f = n^(1-sigma), asi que")
print("       fallo_i <= ell * n^(-(1-sigma) kappa)")
print("   con ell = O(log n) y T = O(log n) escalas:")
print("       fallo_total <= O(log^2 n) * n^(-(1-sigma) kappa)  =  o(1)  para todo kappa > 0")
print()
print("   LA CONDICION SOBRE delta (el presupuesto m^-delta del arbol/R'):")
cond = (1 - sigma) * KAPPA
print(f"       delta < (1-sigma)*kappa = {1-sigma:.4f} * {KAPPA} = {cond:.5f}")
print(f"       delta* = {DELTA_STAR}   -> {'CUMPLE' if DELTA_STAR < cond else 'FALLA'}"
      f"   (margen {cond/DELTA_STAR:.2f}x)")
print(f"       delta' = {DELTA_PRIMA}  -> {'CUMPLE' if DELTA_PRIMA < cond else 'FALLA'}"
      f"   (margen {cond/DELTA_PRIMA:.2f}x)")

print()
print("3. QUE b0 HARIA FALTA, Y SI ENTRA EN LA BANDA")
print("=" * 72)
b0_min = 4 * DELTA_STAR / (1 - sigma)
print(f"   invirtiendo: b0 > 4*delta*/(1-sigma) = {b0_min:.5f}")
print(f"   banda de b0 (bautizo 16/08): (0,1424 , 0,45)")
print(f"   el nuevo minimo {b0_min:.4f} {'ENTRA' if b0_min < 0.45 else 'NO ENTRA'} en la banda"
      f"  -> la exigencia de uniformidad la mueve solo de 0,1424 a {b0_min:.4f}")
print(f"   con b0 = {B0} fijado: {'sigue sirviendo' if B0 > b0_min else 'YA NO SIRVE'}")

print()
print("4. SENSIBILIDAD: cuanto puede crecer sigma antes de romper")
print("=" * 72)
sig_max = 1 - 4 * DELTA_STAR / B0
print(f"   con b0 = {B0} y delta = delta*, la condicion aguanta hasta sigma = {sig_max:.4f}")
print(f"   sigma real = {sigma:.4f}  ->  margen {sig_max/sigma:.1f}x")
print(f"   o sea que el bancado podria consumir {sig_max*100:.0f} % de log2(n) en vez de"
      f" {sigma*100:.1f} % y la uniformidad seguiria valiendo.")
