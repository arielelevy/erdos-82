"""La vara NO es un numero fijo: depende de delta.  Sigma^{1/k} <= 2^{1-delta/c}, c = 1/2+delta.
Invertida (estado §0..(d)):  c = (1/2) / log2(Sigma^{1/k}),  delta = c - 1/2.

El repo cita "vara 1,94739" y "margen 2,8 %". Pero 1,94739 es la vara de delta = 0,0202,
que esta por DEBAJO de delta' = 0,0224 (T2) y muy por debajo de delta* = 0,0356 (T1).
"""
import math

def vara(delta):
    c = 0.5 + delta
    return 2 ** (1 - delta / c)

def delta_soportado(sigma):
    c = 0.5 / math.log2(sigma)
    return c - 0.5

S2_PEOR = 1.895      # peor cota superior certificada (spread k=7)
S1_PEOR = 1.880
PT_PEOR = 1.724      # peor puntual (spread k=4) — el que ataria si resuelven las celdas

print("1. LA VARA DEPENDE DE delta")
print("=" * 68)
print(f"{'delta':>10} {'quien lo pide':>22} {'vara = 2^(1-d/c)':>18}")
for d, quien in ((0.0202, "la vara citada 1,947"), (0.0224, "T2 (delta')"),
                 (0.0356, "T1 (delta*)")):
    print(f"{d:>10.4f} {quien:>22} {vara(d):>18.5f}")
print("\n  -> el 1,94739 que el repo cita es la vara de delta = 0,0202, que NO alcanza")
print("     para ninguno de los dos teoremas. Las varas correctas son mas exigentes.")

print()
print("2. EL MARGEN REAL, CONTRA LA VARA QUE CADA TEOREMA NECESITA")
print("=" * 68)
print(f"{'medido':>28} {'vs vara de T2':>16} {'vs vara de T1':>16}")
for nombre, s in (("S2 certificado (1,895)", S2_PEOR), ("S1 (1,880)", S1_PEOR),
                  ("puntual peor (1,724)", PT_PEOR)):
    m2 = (vara(0.0224) / s - 1) * 100
    m1 = (vara(0.0356) / s - 1) * 100
    print(f"{nombre:>28} {m2:>15.2f}% {m1:>15.2f}%")
print(f"\n  (lo que el repo cita hoy: 2,8 %, que es contra la vara de delta = 0,0202)")

print()
print("3. LA MISMA COSA EN UNIDADES DE delta — que es lo que el teorema pide")
print("=" * 68)
print(f"{'medido':>28} {'delta que soporta':>19} {'vs delta* = 0,0356':>20}")
for nombre, s in (("S2 certificado (1,895)", S2_PEOR), ("S1 (1,880)", S1_PEOR),
                  ("puntual peor (1,724)", PT_PEOR)):
    d = delta_soportado(s)
    print(f"{nombre:>28} {d:>19.4f} {d/0.0356:>19.2f}x")
print("\n  Sigma entra por un LOGARITMO, asi que un margen chico en Sigma es")
print("  un margen grande en delta. Las dos lecturas son el mismo hecho.")

print()
print("4. VEREDICTO")
print("=" * 68)
for nombre, d_obj in (("T2 (delta' = 0,0224)", 0.0224), ("T1 (delta* = 0,0356)", 0.0356)):
    v = vara(d_obj)
    ok = S2_PEOR <= v
    print(f"  {nombre:>22}: vara {v:.5f}, medido {S2_PEOR} -> "
          f"{'PASA' if ok else 'NO PASA'}  margen {(v/S2_PEOR-1)*100:.2f}% en Sigma, "
          f"{delta_soportado(S2_PEOR)/d_obj:.2f}x en delta")
