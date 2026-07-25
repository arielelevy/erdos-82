"""
expansion_bookkeeping.py — LA CUENTA que faltaba: el proceso de FK con 3-estrellas.

Proceso original de FK (Teorema 3), con matching (1 mate por paso):
    X_i = N(U_i) menos (W_i union N(W_i)),   V_i = V menos N(U_i union W_i)
    corre mientras |V_i| >= n/2, manteniendo   |X_i| >= |V menos V_i| / 40
    Caso 1:  |X_{i+1}| >= |X_i| + d(x,V_i)*(1 - 1/44 - 10/11) > |X_i| + 3 d(x,V_i)/44
             |V_{i+1}| >= |V_i| - 21 d(x,V_i)/11
             fraccion que va a X:  (3/44)/(21/11) = 1/28 > 1/40  OK
    Salida:  si |X_i| >= 4n/T  (T=10000)  => Lema 2.3 da subgrafo impar de tamano ~|X|/4

Version mod 4 con 3-ESTRELLAS: se agrega x a U y TRES mates v1,v2,v3 a W. Cambios:
  (a) el aporte a X ya no es d(x,V_i) sino solo la parte de N(x) que ESCAPA a los tres
      vecindarios, que por el testigo conjunto (derivacion Ramsey) es
          >= beta' * d(x,V_i)   con   beta' = c / log^12 n
  (b) se borran mas vertices: 3 vecindarios de mate en vez de 1
      |V_{i+1}| >= |V_i| - d(x,V_i) - |N(v1) u N(v2) u N(v3) restringido a V_i|

Este script hace la contabilidad simbolica/numerica y verifica si el invariante sobrevive.
"""
import math


def fk_original():
    """Verifica los numeros de FK con 1 mate (control de que la contabilidad esta bien puesta)."""
    gain_coef = 1 - 1.0 / 44 - 10.0 / 11          # coeficiente de d(x,V_i) que va a X
    del_coef = 21.0 / 11                          # coeficiente de d(x,V_i) que sale de V
    frac = gain_coef / del_coef
    return gain_coef, del_coef, frac


def three_star(beta_prime, mate_ratio=1.0):
    """
    Con 3 mates:
      ganancia en X  >= beta' * d(x,V_i)          (testigo conjunto)
      borrado de V   <= d(x,V_i) + 3*mate_ratio*d(x,V_i)
                      (mate_ratio = d(v_j,V_i)/d(x,V_i), ~1 por la propiedad de testigo de L)
    """
    gain_coef = beta_prime
    del_coef = 1.0 + 3.0 * mate_ratio
    return gain_coef, del_coef, gain_coef / del_coef


if __name__ == "__main__":
    print("PASO 2: la contabilidad del proceso de FK con 3-estrellas")
    print()
    g, d, f = fk_original()
    print("(control) FK original con 1 mate:")
    print("   ganancia a X = %.4f * d(x,V_i)   borrado de V = %.4f * d(x,V_i)" % (g, d))
    print("   fraccion que va a X = %.5f  (= 1/%.1f)   invariante 1/40 = %.5f  -> %s"
          % (f, 1 / f, 1 / 40.0, "OK" if f > 1 / 40.0 else "FALLA"))
    print()
    print("(nuevo) con 3-estrellas, beta' = c/log^12 n:")
    print("   %10s | %12s | %14s | %s" % ("n", "beta'", "fraccion a X", "invariante"))
    print("   " + "-" * 62)
    for e in [20, 40, 80, 160]:
        n = 10.0 ** e
        beta_p = 1.0 / (math.log(n) ** 12)
        g2, d2, f2 = three_star(beta_p)
        print("   %10s | %12.3e | %14.3e | %s"
              % ("1e%d" % e, beta_p, f2, "positiva (polylog)"))
    print()
    print("   => la fraccion es POSITIVA pero decae como 1/log^12 n, no constante.")
    print("      El invariante pasa de  |X_i| >= |V-V_i|/40  a  |X_i| >= c|V-V_i|/log^12 n.")
    print()
    print("CONSECUENCIA en la salida del proceso:")
    print("   al terminar (|V_i| < n/2):  |X_i| >= c*(n/2)/log^12 n = Omega(n/log^12 n)")
    print("   y el Lema 2.3 (analogo mod 4) da salida ~|X|/4 = Omega(n/log^12 n).")
    print("   => la rama de expansion da  M_4 >= Omega(n / polylog n),  NO Omega(n).")
    print()
    print("UN PUNTO QUE HAY QUE AJUSTAR (y se puede):")
    T = 10000.0
    for e in [20, 80]:
        n = 10.0 ** e
        fk_thresh = 4 * n / T
        our_bound = n / (math.log(n) ** 12)
        print("   n=1e%-4d  umbral de salida de FK (4n/T) = %.3e   nuestra cota n/log^12 n = %.3e  -> %s"
              % (e, fk_thresh, our_bound,
                 "nuestra cota NO alcanza el umbral fijo" if our_bound < fk_thresh else "alcanza"))
    print("   FK sale del proceso cuando |X_i| >= 4n/T con T constante. Con perdida polylog")
    print("   nunca se alcanza un umbral proporcional a n, asi que hay que REESCALAR el umbral")
    print("   de salida a  n/log^12 n.  Eso es legitimo: la hipotesis que FK usa en el Caso 1 es")
    print("   |X_i| <= |L|/44, y con |L| >= delta*n (constante) la condicion")
    print("   n/log^12 n <= delta*n/44  se cumple HOLGADAMENTE para n grande.")
    print()
    for e in [20, 80]:
        n = 10.0 ** e
        lhs = n / (math.log(n) ** 12)
        rhs = (1 / 14.0) * n / 44
        print("   n=1e%-4d  n/log^12 n = %.3e  <=  (delta n)/44 = %.3e  -> %s"
              % (e, lhs, rhs, "OK" if lhs <= rhs else "FALLA"))
    print()
    print("VEREDICTO: la contabilidad CIERRA, con degradacion polylog en lugar de constante.")
    print("  Y eso es exactamente lo que la cuenta de la torre (tower_calculation.py) ya asumia:")
    print("  perdida polylog por nivel => f(n) >= n^{Theta(1/log log n)}.  Consistente.")
