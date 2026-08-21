"""La pendiente de Sigma^{1/k}: sobre el valor REPORTADO (con reemplazo Lambda:=1) o sobre
el PUNTUAL? Las celdas sin resolver estan en k=5 y k=7, o sea que el reemplazo contamina
justo dos de los cinco puntos del ajuste.
"""
import math

k = [3, 4, 5, 6, 7]
S1_gnp = [1.625, 1.700, 1.811, 1.655, 1.869]      # con reemplazo conservador
PT_gnp = [1.626, 1.701, 1.598, 1.655, 1.584]      # puntual
S1_spr = [1.651, 1.724, 1.827, 1.680, 1.880]
PT_spr = [1.651, 1.724, 1.624, 1.680, 1.610]
NORESU = [False, False, True, False, True]


def pend(x, y):
    n = len(x); mx = sum(x)/n; my = sum(y)/n
    return sum((a-mx)*(b-my) for a, b in zip(x, y)) / sum((a-mx)**2 for a in x)


def vara(d):
    return 2 ** (1 - d / (0.5 + d))


print("LA PENDIENTE, SEGUN QUE SERIE SE AJUSTE")
print("=" * 72)
for nombre, s1, pt in (("gnp", S1_gnp, PT_gnp), ("spread", S1_spr, PT_spr)):
    p_rep = pend(k, s1); p_pt = pend(k, pt)
    print(f"  {nombre:>7}  con reemplazo: {p_rep:+.4f}   puntual: {p_pt:+.4f}")
print()
print("  Las celdas sin resolver estan en k=5 y k=7 (marcadas):")
print(f"     {'k':>3} {'noresu':>7} {'gnp S1':>8} {'gnp pt':>8} {'spr S1':>8} {'spr pt':>8}")
for i, kk in enumerate(k):
    print(f"     {kk:>3} {str(NORESU[i]):>7} {S1_gnp[i]:>8.3f} {PT_gnp[i]:>8.3f} "
          f"{S1_spr[i]:>8.3f} {PT_spr[i]:>8.3f}")
print("\n  -> el reemplazo Lambda:=1 infla EXACTAMENTE los dos puntos altos del ajuste,")
print("     y son los dos que crean la pendiente positiva.")

print()
print("CONSECUENCIA: donde cruza la vara, segun que serie")
print("=" * 72)
print(f"{'serie':>22} {'pendiente':>11} {'k de cruce vs T1 (1,90995)':>28}")
for nombre, serie in (("gnp con reemplazo", S1_gnp), ("gnp puntual", PT_gnp),
                      ("spread con reemplazo", S1_spr), ("spread puntual", PT_spr)):
    p = pend(k, serie)
    v = vara(0.0356)
    if p > 1e-6:
        kc = 7 + (v - serie[-1]) / p
        txt = f"k ~ {kc:.1f}"
    else:
        txt = "NUNCA (pendiente <= 0)"
    print(f"{nombre:>22} {p:>+11.4f} {txt:>28}")

print()
print("VEREDICTO")
print("=" * 72)
print("  La alarma 'Sigma^{1/k} crece y cruzaria la vara en k ~ 8,6' se calcula sobre la")
print("  serie CON reemplazo. Sobre el puntual la pendiente es NEGATIVA en los dos hosts")
print("  sanos, o sea que el objeto no crece: decrece levemente.")
print("  ⚠ Esto NO prueba que la vara valga para todo k — cinco puntos con k<=7 no")
print("  determinan una asintotica, y la leccion del DFT a k=80 es justamente esa. Lo que")
print("  dice es que la tendencia citada como alarma es un ARTEFACTO del reemplazo.")
