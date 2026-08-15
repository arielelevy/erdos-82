# Cuenta prolija del crossover banco-vs-F (DIC-B3) + Lema DIC-B3.1. 2026-08-15.
# Documento: DIC_B1B2_2026-08-15.md.
# Control prefijado (del gate ramaD_gate_2026-08-15.md §1, verificado a mano):
#   (delta=0.0356, t=0.10) => sigma* = 0.0317, delta' = 0.0210
#   (delta=0.0202, t=0.10) => sigma* = 0.0018, delta' = 0.0194
# Modelo (unidades: sigma = vertices bancados por log2(m)):
#   costo(t)  = 1 - log2(1+t)          bits de log-tamano por vertice bancado
#   rama nunca-buena:  g*(1 - costo*sigma) + sigma/2       (split adversarial de colores)
#   rama buena:        (1/2+delta)*(1 - costo*sigma)       (el banco no cuenta: color adverso)
#   valor = min-max => igualar las dos ramas en sigma*.
import math

G = 1 / math.log2(3.799202739615937)  # piso GNNW 0.5192925755...

def crossover(delta, t):
    costo = 1 - math.log2(1 + t)
    tasa = 0.5 - G * costo            # ganancia marginal por vertice bancado
    # g + tasa*sigma = (1/2+delta)*(1-costo*sigma)
    sigma = (0.5 + delta - G) / (tasa + (0.5 + delta) * costo)
    dprime = G + tasa * sigma - 0.5
    return sigma, dprime, costo, tasa

print(f"piso GNNW g = {G:.7f}")
print("== CONTROLES PREFIJADOS (gate) ==")
for delta, t in [(0.0356, 0.10), (0.0202, 0.10)]:
    s, d, c, r = crossover(delta, t)
    print(f" delta={delta}  t={t}:  costo={c:.5f}  tasa={r:.5f}  sigma*={s:.5f}  delta'={d:.5f}")

print("== CURVA delta'(delta*, t*) — el adversario elige el t* MINIMO de la banda bancable ==")
for t in [0.08, 0.10, 0.12, 0.15, 0.20, 0.22, 0.24]:
    s, d, c, r = crossover(0.0356, t)
    print(f" t*={t:.2f}:  costo={c:.5f}  tasa={r:.5f}  sigma*={s:.5f}  delta'={d:.5f}")

print("== monotonia en t (el peor caso es t = t*, borde inferior) ==")
ds = [crossover(0.0356, t)[1] for t in [0.08 + 0.01 * i for i in range(60)] if 0.08 + 0.01 * 60]
print(" delta' creciente en t:", all(b >= a for a, b in zip(ds, ds[1:])))

print("== sensibilidad al split de colores (1/2 adversarial vs monocromatizado 1) ==")
def crossover_split(delta, t, split):
    costo = 1 - math.log2(1 + t)
    tasa = split - G * costo
    sigma = (0.5 + delta - G) / (tasa + (0.5 + delta) * costo)
    return G + tasa * sigma - 0.5
for split in [0.5, 0.75, 1.0]:
    print(f" split={split}:  delta'={crossover_split(0.0356, 0.10, split):.5f}")

print("== DIC-B3.1: composicion off-diagonal banco+terminal ==")
# Banco (B_R, B_B) c-completo al host final H_f (log2 m_f = Lf). Para todo (k,l) con
# k*log2(1/x) + l*log2(1/y) <= Lf (region R diagonal x=y, log2(1/x) = 1/(2g)):
# H_f tiene K_k rojo (hom >= B_R + k) o K_l azul (hom >= B_B + l).
# Igualando B_R + k = B_B + l y saturando el presupuesto: valor = (B_R+B_B)/2 + g*Lf.
def compos(BR, BB, Lf):
    best = 0.0
    n = 4000
    for i in range(n + 1):
        k = (i / n) * (2 * G * Lf)          # k in [0, 2g*Lf]
        l = (Lf - k / (2 * G)) * (2 * G)    # sat. presupuesto
        if l < 0: continue
        best = max(best, min(BR + k, BB + l))
    return best
for BR, BB, Lf in [(10, 0, 100), (5, 5, 100), (0, 10, 100), (8, 2, 100), (0, 0, 100)]:
    v = compos(BR, BB, Lf)
    pred = (BR + BB) / 2 + G * Lf
    print(f" B=({BR},{BB}) Lf={Lf}:  valor={v:.4f}  pred B/2+g*Lf={pred:.4f}  dif={abs(v-pred):.2e}")
