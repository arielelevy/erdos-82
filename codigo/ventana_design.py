# La pasada de la ventana (DIC_B1B2 §2ter): superficie de factibilidad (q-, q+, e0).
# 2026-08-15. Restricciones simultaneas:
#  (C1) L2.2-apretado: wmax(q-, q+, e0) <= 1 - OMEGA (tomamos OMEGA >= 0.05 => la serie
#       (1+wmax)^l <= 2^l * m^{-0.036c}, absorbe el m^{o(1)} del presupuesto de eps2)
#  (C2) boost rojo:  K(q+) > 1/2 + delta'   (dicotomia de ventana, version masa)
#  (C3) boost azul:  K(1-q-) > 1/2 + delta' (simetrico)
#  (C4) DIC-B4: tasa = 1/2 - g*costo > 0, costo = log2(1/(q- - 2*e0))/2 por vertice
#  (C5) delta'(delta_ancha, costo) >= 0.021 con delta_ancha CONSERVADOR (= 0.021: si la
#       cadena ancha rinde apenas el objetivo, el crossover no lo degrada)
#  (C6) rho de BK-W.1' = sqrt(q+/(1-q-)) con n_c*rho*sqrt(beta2) = o(1): rho <= 1.25 sobra
# wmax exacto (LP cerrado): max A11*r1 + A00*r0 - D  con r1=(1-q-)/q-, r0=q+/(1-q+),
#   A11+A00 = (1-2e0)m, A11 <= q+ m, A00 <= (1-q-)m, D = 2e0 m (minimo).
import math

G = 1 / math.log2(3.799202739615937)
# K(p) vigente (calco post-fix / blindaje): interpolacion lineal
KP = [(0.50, 0.5048), (0.55, 0.5279), (0.567, 0.5357), (0.588, 0.5453),
      (0.60, 0.5509), (0.625, 0.5624), (0.65, 0.5739), (0.70, 0.5971),
      (0.80, 0.6447), (0.815, 0.6520), (0.90, 0.6951)]
def K(p):
    for (a, ka), (b, kb) in zip(KP, KP[1:]):
        if a <= p <= b:
            return ka + (kb - ka) * (p - a) / (b - a)
    return KP[0][1] if p < 0.5 else KP[-1][1]

def wmax(qm, qp, e0):
    r1, r0 = (1 - qm) / qm, qp / (1 - qp)
    tot = 1 - 2 * e0
    # asignar al coeficiente mayor primero, respetando topes
    if r0 >= r1:
        A00 = min(1 - qm, tot); A11 = tot - A00
    else:
        A11 = min(qp, tot); A00 = tot - A11
    if A11 < 0 or A00 < 0: return None
    return A11 * r1 + A00 * r0 - 2 * e0

def dprime(delta, costo):
    tasa = 0.5 - G * costo
    if tasa <= 0: return None
    s = (0.5 + delta - G) / (tasa + (0.5 + delta) * costo)
    return G + tasa * s - 0.5

print(" q-     q+     e0    wmax   K(q+)  K(1-q-) costoB4  tasa   d'(0.021) OK")
best = None
for qm in [0.40, 0.42, 0.44, 0.45, 0.456, 0.46, 0.48, 0.50]:
    for qp in [0.544, 0.55, 0.56, 0.58, 0.60]:
        for e0 in [0.03, 0.044, 0.05, 0.06, 0.08, 0.10]:
            w = wmax(qm, qp, e0)
            if w is None or qm - 2 * e0 <= 0: continue
            costo = math.log2(1 / (qm - 2 * e0)) / 2
            dp = dprime(0.021, costo)
            c1 = w <= 0.95
            c23 = K(qp) > 0.521 and K(1 - qm) > 0.521
            c4 = dp is not None
            c5 = c4 and dp >= 0.0205  # d' con delta_ancha conservador ~0.021
            ok = c1 and c23 and c5
            if ok and (best is None or dp > best[-1]):
                best = (qm, qp, e0, w, dp)
            if e0 in (0.05, 0.06, 0.08) and qp in (0.55, 0.56) and qm >= 0.44:
                print(f" {qm:.3f}  {qp:.3f}  {e0:.3f}  {w:.3f}  {K(qp):.4f} {K(1-qm):.4f}"
                      f"  {costo:.3f}  {0.5-G*costo:+.3f}  "
                      f"{dp if dp else float('nan'):.4f}  {'SI' if ok else 'no'}")
print()
if best:
    qm, qp, e0, w, dp = best
    print(f"MEJOR PUNTO FACTIBLE: ventana [{qm}, {qp}], e0 = {e0}")
    print(f"  wmax = {w:.3f} (apreton sobrevive), delta'(0.021) = {dp:.4f}")
else:
    print("NO HAY PUNTO FACTIBLE en la grilla")
# control: la ventana operativa ACTUAL [0.5, 0.544] — el hallazgo sobre el enunciado
for e0 in [0.02, 0.024, 0.044, 0.05]:
    w = wmax(0.5, 0.544, e0)
    print(f"control ventana actual [0.5,0.544], e0={e0}: wmax = {w:.4f}"
          f"  ({'<1: apreton OK' if w < 1 else '>=1: apreton NO como enunciado'})")
