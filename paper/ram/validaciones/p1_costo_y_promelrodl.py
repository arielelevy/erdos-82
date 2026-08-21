import math

print("=" * 78)
print("(P1) — el costo real de AKS Thm 1.2, que PIDE densidad >= p")
print("=" * 78)
print("gamma(eps,p) = 0,5 * (eps/6)^{144 ln(1/p) / eps^2}")
print()
print(f"{'eps':>6} {'p':>6} {'exponente':>12} {'log2(1/gamma)':>15}   n0 >= 2^(...)")
for eps in [0.20, 0.14, 0.10]:
    for p in [0.5]:
        expo = 144 * math.log(1/p) / eps**2
        log2_inv_gamma = expo * math.log2(6/eps) + 1
        print(f"{eps:>6.2f} {p:>6.2f} {expo:>12.1f} {log2_inv_gamma:>15.3e}")
print()
print("comparacion con el otro generador del n0 que §2 ya declara:")
print(f"   layer-cake         log2 n0 ~ 2,5e4 .. 3,1e6")
print(f"   (P1) a eps = 0,14  log2 n0 ~ {144*math.log(2)/0.14**2*math.log2(6/0.14)+1:.2e}   <- MISMO ORDEN")
print("   => (P1) es un SEGUNDO generador del umbral y hoy no figura en el enunciado.")

print()
print("=" * 78)
print("PROMEL-RODL — se resuelve SIN la constante de la literatura")
print("=" * 78)
print("""
Teorema (Promel-Rodl 1999):  hom(G) <= c1 log n  =>  G es c2(c1) log n - UNIVERSAL,
es decir contiene TODO grafo de ese orden como inducido.

El argumento que cierra la comparacion, y no necesita saber cuanto vale c2:

  (1) "universal en N = c2 log n vertices" incluye al GRAFO COMPLETO K_N,
      porque K_N es uno de los grafos de orden N.
  (2) => G contiene K_N inducido  =>  omega(G) >= N  =>  hom(G) >= c2 log n.
  (3) pero la hipotesis de la rama dice  hom(G) <= c1 log n.
  (4) => c2 log n <= c1 log n  =>  c2 <= c1.     [para todo c1, sin excepcion]

CONSECUENCIA. La ruta entrega  F(G) >= c2 log n <= c1 log n = el umbral que DEFINE
la rama. Nunca puede certificar mas que su propio umbral de activacion.
""")
g, Delta = 0.5192925756, 0.0031
c1 = g + Delta
print(f"En nuestra aplicacion la rama C-Ramsey se entra cuando hom < (g+Delta) log2 n,")
print(f"o sea c1 = g + Delta = {c1:.7f}.  Por (4), c2 <= {c1:.7f}.")
print(f"Para MEJORAR nuestra cota haria falta c2(c1) >= c1 con c1 = g + Delta': o sea la")
print(f"IGUALDAD c2 = c1, que por (2) exige que G sea universal exactamente al tamano de su")
print(f"propio numero de homogeneidad. Promel-Rodl da c2 MUY por debajo de c1.")
print()
print("=> la comparacion queda CERRADA por arriba y no depende de la constante:")
print("   la ruta no puede exceder g + Delta, que es exactamente lo que ya tenemos.")
