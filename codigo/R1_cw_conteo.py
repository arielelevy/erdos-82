from math import comb
# Chevalley-Warning / Alon-Friedland-Kalai: cuenta de variables contra restricciones.
# Version ARISTAS (subgrafo p-regular): variables = aristas = m*dbar/2, restricciones = m
#   condicion CW (con el truco 1 - g^(p-1)):  (p-1)*#restricciones < #variables
#   ⟹ (p-1)*m < m*dbar/2  ⟺  dbar > 2(p-1)   ← el umbral de AFK
# Version INDUCIDA (#82): variables = vertices = m, restricciones = m
#   ⟹ (p-1)*m < m  ⟺  p < 2 : IMPOSIBLE para todo primo p
print("control: umbral que la cuenta CW predice en el caso ARISTAS, contra AFK")
print(f"{'p':>3} {'CW: dbar >':>11} {'AFK publicado':>14}")
for p in (2,3,5,7,11):
    print(f"{p:>3} {2*(p-1):>11} {'2(p-1) = '+str(2*(p-1)):>14}")
print("\ncaso INDUCIDO: (p-1)*m < m  ⟺  p < 2  ⟹  ningun primo sirve")
for p in (2,3,5):
    print(f"  p={p}: hace falta {p-1}*m < m  ⟹  {(p-1)}m < m  ⟹  {'FALSO' if p-1>=1 else 'ok'}")
