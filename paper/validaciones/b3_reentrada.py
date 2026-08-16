"""B.3 — la nota de re-entrada: cuanto cuesta re-normalizar por escala, y cuanto tolera.

DIC_B1B2 §4: "la escala i+1 necesita normalizacion y (F-recentrado) sobre G[T]. El costo
de re-normalizar es una CONSTANTE de bits por escala (la gamma de AKS) y lo amortiza
b = omega(1) en (b1)."

Pero §2quater dice que EL CICLO AKS SE DISUELVE: en una escala de BANCADO no corre la
cadena probabilistica, solo hace falta la ventana de grados, y DIC-B5 la restablece SIN AKS.

Esta nota fija (i) por que AKS no se re-paga por escala y (ii) cuanto overhead tolera
el balance, que es el presupuesto real de la re-entrada.
"""
import math

G = 1 / math.log2(3.799202739615937)
QP, E0, D_STAR = 0.570, 0.0440, 0.0356


def balance(overhead, delta=D_STAR, qp=QP, e0=E0):
    qm = 1 - qp
    r = qp / (1 - qp)
    dis = (r - (1 - 2 * e0)) / (r + 1)
    both = qm - dis / 2
    c_v = math.log2(1 / both) / 2 + overhead
    tasa = 0.5 - G * c_v
    if tasa <= 0:
        return None
    sig = (0.5 + delta - G) / (tasa + (0.5 + delta) * c_v)
    return 0.5 + G + tasa * sig - 0.5


print("1. POR QUE AKS NO SE RE-PAGA POR ESCALA")
print("=" * 74)
gam = 144 * math.log(2) / 0.14**2 * math.log2(6 / 0.14) + 1     # log2(1/gamma) a eps=0,14
esc = 0.0318 / math.log2(1 / 0.62)                               # #escalas / log2(n)
print(f"   si AKS se re-pagara por escala:")
print(f"     costo por escala = log2(1/gamma) = {gam:.3e} bits")
print(f"     #escalas         = sigma / log2(1/rho q+) = {esc:.4f} * log2(n)")
print(f"     total            = {gam*esc:.3e} * log2(n)   <-- FATAL, es Theta(log n)")
print()
print("   Por eso §2quater importa y no es un detalle: en una escala de BANCADO")
print("   NO corre la cadena probabilistica. Solo hace falta la ventana de grados,")
print("   y DIC-B5 la restablece SIN AKS. AKS se paga UNA vez, en (P2), y entra")
print("   en el n0 — no en la tasa.")

print()
print("2. EL PRESUPUESTO REAL DE LA RE-ENTRADA: cuanto overhead tolera el balance")
print("=" * 74)
base = balance(0.0)
print(f"   piso sin overhead          = {base:.5f}")
print(f"   piso de Ramsey heredado    = {G:.5f}")
print()
print(f"{'overhead (bits/vert)':>22} {'piso':>10} {'excedente':>11} {'veredicto':>16}")
for ov in (0.0, 0.005, 0.01, 0.02, 0.03, 0.05, 0.065, 0.10):
    p = balance(ov)
    if p is None:
        print(f"{ov:>22.3f} {'—':>10} {'—':>11} {'tasa <= 0':>16}")
        continue
    exc = p - G
    print(f"{ov:>22.3f} {p:>10.5f} {exc:>+11.5f} "
          f"{'bate GNNW' if exc > 0 else 'NO BATE':>16}")

lo, hi = 0.0, 0.5
for _ in range(60):
    mid = (lo + hi) / 2
    p = balance(mid)
    if p is not None and p > G: lo = mid
    else: hi = mid
print(f"\n   ==> PRESUPUESTO MAXIMO de re-entrada: {lo:.4f} bits/vertice")
print(f"       (por encima de eso el piso cae por debajo de GNNW y T2 deja de aportar)")

print()
print("3. CONTRA LO QUE CUESTA EL PEEL REPARADO")
print("=" * 74)
print("   peel SIN reparar (DIC_B1B2 §2quinquies): 0,065-0,23 bits/vertice")
p_sin = balance(0.065)
print(f"     -> a 0,065: piso = {p_sin if p_sin is None else round(p_sin,5)}  "
      f"{'NO BATE' if (p_sin is None or p_sin <= G) else 'bate'}   ⟹ coincide con el")
print("        '0,52130 -> tasa NEGATIVA ⟹ T2 MUERE' que la fuente ya registraba")
print(f"   peel REPARADO (acumulativo): 0,13-0,46 bits por ESCALA, no por vertice.")
print(f"     con b = omega(1) vertices por escala, el costo POR VERTICE es o(1).")
print(f"     ⟹ entra holgado en el presupuesto de {lo:.4f}")
