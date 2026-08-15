# DIC-B5: la normalizacion por escala es GRATIS (no hace falta AKS por escala).
# 2026-08-15. Documento: DIC_B1B2_2026-08-15.md §2quater.
#
# LA DICOTOMIA DE VENTANA (barata, por escala, umbral eps = 1/log^2 M):
#  (a) si >= eps*M vertices tienen deg/M fuera de [q-, q+]: sea B esos vertices (en el
#      lado que sea, por pigeonhole la mitad comparte direccion). El candidato (B, V)
#      tiene densidad >= q+ y producto |B||V| >= eps*M^2 = M^{2-o(1)} => C = o(1) =>
#      Lema 11:  hom >= K(q+)*(2-C)/2*log2 M = K(q+)*log2 M.
#      CIERRA si K(q+) > 1/2 + delta.
#  (b) si no: borrar los < eps*M fuera de ventana. Costo log2(1/(1-eps)) por escala.
#
# CRITERIOS PREFIJADOS:
#  DB1: K(q+) > 1/2 + delta* = 0.5356 para el q+ elegido  (la rama (a) gana sola).
#  DB2: costo total de borrado sum_i log2(1/(1-eps_i)) = o(1) sobre las Theta(log m)
#       escalas de bancado, para m realistas (m = 2^20 .. 2^60): exigimos <= 0.01 bits.
#  DB3: el balance completo: hom >= piso*log2 m con piso > 0.5193 (bate GNNW), sumando
#       bancado (DIC-B4) + borrado + terminal (DIC-B3.1), con el peor caso de escalas.
import math

G = 1 / math.log2(3.799202739615937)
KP = [(0.50, 0.5048), (0.55, 0.5279), (0.567, 0.5357), (0.588, 0.5453), (0.60, 0.5509),
      (0.625, 0.5624), (0.65, 0.5739), (0.70, 0.5971), (0.80, 0.6447), (0.90, 0.6951)]
def K(p):
    for (a, ka), (b, kb) in zip(KP, KP[1:]):
        if a <= p <= b: return ka + (kb - ka) * (p - a) / (b - a)
    return KP[0][1] if p < 0.5 else KP[-1][1]

print("== DB1: la rama (a) de la dicotomia de ventana gana sola ==")
for qp in [0.56, 0.58, 0.60, 0.62]:
    print(f"  q+={qp}: K(q+)={K(qp):.4f}  vs 1/2+delta*=0.5356  "
          f"{'CIERRA' if K(qp) > 0.5356 else 'NO'}   (vs vara GNNW 0.5193: "
          f"{'ok' if K(qp) > 0.5193 else 'no'})")

print("\n== DB2: costo total de borrado sobre las escalas de bancado ==")
print("  (cada escala de bancado: |W| >= (q- - 2e0)M => log2 M baja 1.32; eps = 1/log2^2 M)")
for L0 in [20, 30, 40, 60]:                       # log2 m inicial
    sigma = 0.0317                                 # fraccion bancada (crossover)
    nesc = int(sigma * L0 / 2) + 1                 # escalas (2 vertices por escala)
    L, total = L0, 0.0
    for _ in range(nesc):
        eps = 1.0 / max(L, 2) ** 2
        total += math.log2(1 / (1 - eps))
        L -= 1.32
    print(f"  log2 m={L0}: escalas={nesc:3d}  costo borrado={total:.5f} bits  "
          f"{'OK' if total <= 0.01 else 'FALLA'}")

print("\n== DB3: el balance completo (piso incondicional) ==")
qm, e0, delta = 0.40, 0.045, 0.0356
costo_par = math.log2(1 / (qm - 2 * e0))           # bits por PAR bancado (DIC-B4)
costo_v = costo_par / 2
tasa = 0.5 - G * costo_v
sig = (0.5 + delta - G) / (tasa + (0.5 + delta) * costo_v)
dprime = G + tasa * sig - 0.5
print(f"  both-side >= {qm - 2*e0:.3f}M  => costo {costo_par:.3f} bits/par "
      f"({costo_v:.3f}/vertice), tasa {tasa:+.4f}")
print(f"  sigma* = {sig:.5f}   delta' = {dprime:.5f}   piso = {0.5+dprime:.4f}")
print(f"  vs GNNW 0.5193: {'BATE' if 0.5+dprime > 0.5193 else 'no bate'}"
      f"   (margen {(0.5+dprime-0.5193)*100:.2f}% de log2 m)")
print(f"  DB3 {'OK' if 0.5 + dprime > 0.5193 else 'FALLA'}")
