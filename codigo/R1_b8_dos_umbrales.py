"""
El «<=>» de B8, degradado a «<==» con la RAZON exacta: son DOS umbrales de densidad.

CONTEXTO
--------
R1_dualidad_tensor §4 escribe   (M4-j3)  <=>  Sum_{|W|=4} f_W^3 = O(m^2 polylog)
y el gate B (hallazgo B8) lo tumbo: "el <=> es FALSO en clase, con contraejemplo medido:
(M4-j3) vale y el blanco reducido falla (los dos lados piden balance de densidad con fuerzas
DISTINTAS)". La nota puso el aviso en su encabezado y dejo el <=> escrito en el cuerpo
(lineas 64 y 135) -- el modo de falla clasico del repo.

LA RAZON, DERIVADA (y es la que le da el numero al gate)
--------------------------------------------------------
Con eps = 1-2q y mu = eps^2, de R1_matricial_cruda_2026-08-22 y de las leyes que el propio
AUDIT_b8_equivalencia.py predice:

    m^2 M4   ~=  3 + 18 eps^2 + 6 m eps^6        <- el objeto de (M4-j3)
    Sum f^3  ~=  (eps^4 / 8) m^3                 <- el blanco reducido

  (M4-j3)  o sea  m^2 M4 = O(polylog)   pide   6 m eps^6 = O(1)  <=>  eps = O(m^{-1/6})
  el blanco  Sum f^3 = O(m^2 polylog)   pide   eps^4 m   = O(1)  <=>  eps = O(m^{-1/4})

y  m^{-1/4} < m^{-1/6},  o sea el BLANCO ES MAS ESTRICTO.
==> en la ventana  eps in (m^{-1/4}, m^{-1/6})  vale (M4-j3) y FALLA el blanco.
    Ese es exactamente el contraejemplo del gate, y ahora tiene forma cerrada.
==> la implicacion que sobrevive es   blanco ==> (M4-j3),  o sea  (M4-j3) <== Sum f^3 = ...

CRITERIOS PREFIJADOS
  (B8-1) las dos leyes tienen que ajustar en el escalado en m a eps fijo:
         m^2 M4 - 3 ~ m^1   y   Sum f^3 ~ m^3.
  (B8-2) el cociente de los dos exponentes de densidad tiene que dar los umbrales 1/6 y 1/4.
  (B8-3) control: a eps = 0 las dos cantidades tienen que quedar en su piso (3 y ~0).
"""
import itertools, math
import numpy as np

def x_gnp(m, q, seed):
    rng = np.random.default_rng(seed)
    U = rng.random((m, m)); A = (U < q).astype(np.int8)
    A = np.triu(A, 1); A = A + A.T
    X = np.where(A == 1, -1.0, 1.0); np.fill_diagonal(X, 1.0)
    return X

def objetos(X, m):
    """S2, S4 por enumeracion de tripletas ORDENADAS, y D/24 = Sum_{|W|=4}(m f_W)^3."""
    T3 = np.einsum('iv,jv,kv->ijk', X, X, X, optimize=True)
    S2 = float((T3**2).sum()); S4 = float((T3**4).sum())
    D = S4 - (3*m-2)*m**4 - (6*m-8)*(S2 - m**4)
    sum_f3 = D / (24.0 * m**3)          # Lema C: D = 24 m^3 Sum_{|W|=4} f_W^3
    m2M4 = S4/m**5 - (3*m-2)*np.sum((np.sum(X,axis=1)/m*m)**4)/m**5 * 0  # no hace falta: usamos S4/m^5
    return S2, S4, D, sum_f3

print("B8: los DOS umbrales de densidad, verificados")
print("="*96)
print(f"{'m':>5} {'q':>5} {'eps':>6} {'S4/m^5':>10} {'ley 3+18e^2+6me^6':>18} {'razon':>7} "
      f"{'Sum f^3':>12} {'ley e^4 m^3/8':>14} {'razon':>7}")
print("-"*96)
filas=[]
for q in (0.5, 0.55, 0.6, 0.7):
    eps = abs(1-2*q)
    for m in (48, 64, 96):
        X = x_gnp(m, q, 82)
        S2, S4, D, sf3 = objetos(X, m)
        ley_s4 = 3 + 18*eps**2 + 6*m*eps**6
        ley_f3 = (eps**4/8)*m**3
        r1 = (S4/m**5)/ley_s4
        r2 = (sf3/ley_f3) if ley_f3 else float('nan')
        filas.append((m,q,eps,S4/m**5,sf3))
        print(f"{m:>5} {q:>5.2f} {eps:>6.2f} {S4/m**5:>10.3f} {ley_s4:>18.3f} {r1:>7.3f} "
              f"{sf3:>12.4g} {ley_f3:>14.4g} {r2:>7.3f}")

print()
print("[B8-1] escalado en m a eps fijo (razones al pasar 48->64->96):")
for q in (0.55, 0.6, 0.7):
    ss=[(m,s4,f3) for (m,qq,e,s4,f3) in filas if qq==q]
    r_s4=[(ss[i+1][1]-3)/(ss[i][1]-3) for i in range(len(ss)-1)]
    r_f3=[ss[i+1][2]/ss[i][2] for i in range(len(ss)-1)]
    mr=[ss[i+1][0]/ss[i][0] for i in range(len(ss)-1)]
    print(f"   q={q:.2f}: (S4/m^5 - 3) x{[f'{r:.2f}' for r in r_s4]}  esperado m^1 = "
          f"{[f'{x:.2f}' for x in mr]}   |   Sum f^3 x{[f'{r:.2f}' for r in r_f3]}  "
          f"esperado m^3 = {[f'{x**3:.2f}' for x in mr]}")
print()
print("[B8-2] los umbrales:  (M4-j3) pide eps = O(m^{-1/6});  el blanco pide eps = O(m^{-1/4})")
print("       m^{-1/4} < m^{-1/6}  ==>  EL BLANCO ES MAS ESTRICTO  ==>  blanco ==> (M4-j3)")
print("       y en eps in (m^{-1/4}, m^{-1/6}) vale (M4-j3) y falla el blanco:")
for m in (10**3, 10**6, 10**9):
    print(f"         m=1e{int(math.log10(m))}: ventana eps in ({m**-0.25:.4g}, {m**-(1/6):.4g})"
          f"  ancho relativo {m**(1/12):.1f}x")
print()
print("[B8-3] control a eps=0:")
for (m,q,e,s4,f3) in filas:
    if q==0.5: print(f"         m={m:>3}: S4/m^5 = {s4:.4f} (piso 3)   Sum f^3 = {f3:+.4g} (piso ~0)")
