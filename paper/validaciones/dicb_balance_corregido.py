# DB3-corregido: el balance de T2 con las TRES correcciones del gate adversarial (15/08).
# Documento: PLAN_correcciones_gate_2026-08-15.md, bloques 1.4 / 1.5 / 4.1.
#
# QUE CAMBIA respecto de dicb5_ventana.py (que quedo MAL):
#  (1) DIC-B4 con la identidad EXACTA: both = (deg_R(u) + deg_R(v) - dis)/2
#      =both >= q- - dis/2   (el doc regalaba un factor 2 escribiendo q- - 2e0)
#  (2) el desacuerdo compatible con |w~| >= 1-2e0 NO es 2e0 sino, con z NORMALIZADO,
#      dis = (r - (1-2e0))/(r+1),  r = q+/(1-q+)   (los dos 'gemelos' no son el mismo
#      objeto: Hamming vs normalizado)
#  (3) e0 = 0,0440 (no 0,0842): factor 2 resuelto contra conjunta.jl (delta <= 2*gamma_0)
#  (4) la ventana es un PARAMETRO LIBRE: barrer q+ en vez de fijar 0,60
#
# CRITERIOS PREFIJADOS:
#  DB3c-1: reproducir el piso de la ventana publicada [0,40,0,60] y confirmar que
#          T2 = 0,521 es INALCANZABLE ahi (piso < 0,521 para todo delta <= delta*).
#  DB3c-2: el optimo en q+ debe existir y dar piso 0,5193 (GNNW) con margen 0,002.
#  DB3c-3: con el peel iterado SIN reparar (0,13 bits/escala) el piso debe caer por
#          DEBAJO de 0,5193 => confirma que la reparacion de DIC-B5(b) es obligatoria.
import math

G = 1 / math.log2(3.799202739615937)      # piso GNNW 0.5192925756
DELTA_STAR = 0.0356

def balance(qp, e0, delta=DELTA_STAR, overhead=0.0, simetrica=True):
    """qp = q+ (borde superior de la ventana de bancado); ventana simetrica q- = 1-q+."""
    qm = 1 - qp if simetrica else 0.40
    r = qp / (1 - qp)
    dis = (r - (1 - 2 * e0)) / (r + 1)          # correccion (2): z normalizado
    both = qm - dis / 2                          # correccion (1): identidad exacta
    if both <= 0: return None
    costo_par = math.log2(1 / both)
    c_v = costo_par / 2 + overhead               # bits por vertice bancado (+ overhead)
    tasa = 0.5 - G * c_v
    if tasa <= 0: return dict(qp=qp, both=both, c_v=c_v, tasa=tasa, piso=None)
    sig = (0.5 + delta - G) / (tasa + (0.5 + delta) * c_v)
    dp = G + tasa * sig - 0.5
    return dict(qp=qp, r=r, dis=dis, both=both, c_v=c_v, tasa=tasa, sigma=sig,
                dprime=dp, piso=0.5 + dp)

print(f"g (GNNW) = {G:.7f}   delta* = {DELTA_STAR}\n")
print("== DB3c-1: la ventana PUBLICADA [0,40, 0,60] ==")
for e0 in [0.0440, 0.0842]:
    b = balance(0.60, e0)
    print(f"  e0={e0}: dis={b['dis']:.4f} both={b['both']:.4f} c_v={b['c_v']:.4f} "
          f"tasa={b['tasa']:+.4f} piso={b['piso']:.5f}  "
          f"{'BATE GNNW' if b['piso']>G else 'NO BATE'}  "
          f"{'y 0,521 INALCANZABLE' if b['piso']<0.521 else ''}")

"""HALLAZGO AL VERIFICAR (2026-08-15, no esta en la sintesis del gate): el piso CRECE
> monotonamente al angostar la ventana (r -> 1 => dis -> 2e0 => both maximo => bancado
> barato). O sea el optimo NO es interior: lo fija la RESTRICCION de la rama (a) de
> DIC-B5, que necesita K(q+) >= 1/2 + delta para cerrar la escala. Luego
    q+_optimo = min{ q+ : K(q+) >= 1/2 + delta }
y por eso da 0,567 (donde K = 0,5357 ~ 0,5356), no un interior."""
KP = [(0.50, 0.5048), (0.55, 0.5279), (0.567, 0.5357), (0.588, 0.5453), (0.60, 0.5509),
      (0.625, 0.5624), (0.65, 0.5739), (0.70, 0.5971)]
def K(p):
    for (a, ka), (b_, kb) in zip(KP, KP[1:]):
        if a <= p <= b_: return ka + (kb - ka) * (p - a) / (b_ - a)
    return KP[0][1] if p < 0.50 else KP[-1][1]

print("\n== DB3c-2: el optimo NO es libre — lo fija K(q+) >= 1/2+delta (rama (a)) ==")
mejor = None
for i in range(0, 41):
    qp = 0.52 + i * 0.005
    b = balance(qp, 0.0440)
    if not (b and b['piso']): continue
    factible = K(qp) >= 0.5 + DELTA_STAR
    if factible and (mejor is None or b['piso'] > mejor['piso']): mejor = b
    if abs(qp*1000 - round(qp*1000/10)*10) < 1e-6 or abs(qp-0.565)<1e-9:
        print(f"  q+={qp:.3f}: K={K(qp):.4f} {'ok ' if factible else 'NO '}"
              f"both={b['both']:.4f} c_v={b['c_v']:.4f} piso={b['piso']:.5f}")
print(f"  ---> OPTIMO FACTIBLE: q+={mejor['qp']:.3f}  both={mejor['both']:.4f}  "
      f"piso={mejor['piso']:.5f}  margen sobre GNNW = +{mejor['piso']-G:.5f}")
print(f"  DB3c-2 {'OK' if mejor['piso']-G > 0.002 else 'FALLA'}")

print("\n== DB3c-3: el peel SIN reparar (overhead por escala) mata T2 ==")
for ov in [0.0, 0.011, 0.065, 0.13, 0.23]:
    b = balance(mejor['qp'], 0.0440, overhead=ov)
    piso = b['piso'] if b['piso'] else float('nan')
    print(f"  overhead={ov:.3f} bits/vertice: piso={piso:.5f}  "
          f"{'BATE' if piso>G else 'PIERDE contra GNNW'}")
print("  (el gate midio 0,13-0,46 bits/ESCALA sin reparar, contra 0,011 enunciados)")

print("\n== Sensibilidad: cuanto delta le pide T2 a la cadena (q+ optimo) ==")
for d in [0.0193, 0.0225, 0.0273, 0.03, 0.0356]:
    b = balance(mejor['qp'], 0.0440, delta=d)
    print(f"  delta={d:.4f}: piso={b['piso']:.5f}  "
          f"{'>GNNW' if b['piso']>G else 'no bate'}")
