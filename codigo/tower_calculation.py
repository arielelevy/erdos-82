"""
tower_calculation.py — PASO 3: la cuenta de la torre 2-adica (la que faltaba).

Perdida por nivel 2^k -> 2^{k+1}:
  (a) seleccion de residuo: el grado ya es ≡ c mod 2^k, asi que mod 2^{k+1} hay 2 opciones
      (c o c+2^k) => factor 1/2.
  (b) escape: en host C-Ramsey, alpha(G)=O(log n) => s=O(log n) => m=R(4,s+1)=O(log^3 n),
      y #K4 >= (d/m)^4 => escape >= 4#K4/T3 >= c*d/log^12 n.
  => factor por nivel:  L = 2 * C_0 * log^12 n     (POLILOGARITMICO, no d^{o(1)} vago)

Entonces  M_q >= n / L^{log2 q},  y el cruce M_q = q da:
     log n = log q * (1 + log L / log 2)   =>   log q = log n / (1 + log2 L)
Con L = polylog(n):  log2 L = O(log log n)  =>  log q* = Theta(log n / log log n)
     => q* = n^{Theta(1/log log n)}   -- CUASI-POLINOMICO, y ω(log n).
Este script evalua la cuenta numericamente.
"""
import math

def crossover(n, exp_polylog=12, c0=1.0):
    """q* resolviendo  n / L^{log2 q} = q  con L = 2*c0*log(n)^exp_polylog."""
    L = 2 * c0 * (math.log(n) ** exp_polylog)
    # log n = log q * (1 + log L / log 2)
    denom = 1 + math.log(L) / math.log(2)
    log_q = math.log(n) / denom
    return math.exp(log_q), L

if __name__ == "__main__":
    print("Cuenta de la torre: q* vs log n  (si q*/log n -> infinito, #82 se sigue)")
    print()
    print(f"{'n':>10} | {'L=2log^12 n':>14} | {'q*':>14} | {'log n':>9} | {'q*/log n':>11} | ¿ω(log n)?")
    print("-" * 82)
    prev = None
    for e in [20, 40, 80, 160, 320, 640]:
        n = 10 ** e
        q, L = crossover(n)
        ln = math.log(n)
        ratio = q / ln
        grow = "" if prev is None else ("crece" if ratio > prev else "DECRECE")
        print(f"1e{e:<8} | {L:>14.3e} | {q:>14.4g} | {ln:>9.1f} | {ratio:>11.4g} | {grow}")
        prev = ratio
    print()
    print("Forma cerrada:  log q* = log n / (1 + log2 L) = Theta(log n / log log n)")
    print("  => q* = n^{Theta(1/log log n)}")
    print("  y  log q* / log log n = Theta(log n / (log log n)^2) -> infinito")
    print("  => q* / log n -> infinito. #82 SE SEGUIRIA.")
    print()
    print("Sensibilidad ASINTOTICA (forma cerrada, no evaluada en un n fijo):")
    print()
    print("  log q* = log n / (1 + log2 L)")
    print()
    print(f"{'perdida por nivel L':>24} | {'1 + log2 L':>22} | {'log q*':>26} | veredicto")
    print("-" * 96)
    rows = [
        ("polylog: log^a n", "1 + a*log2(log n) = O(log log n)",
         "Theta(log n / log log n)", "GANA: q* = n^{Theta(1/log log n)} = omega(log n)"),
        ("cuasi-poly: 2^{(log n)^b}, b<1", "Theta((log n)^b)",
         "Theta((log n)^{1-b})", "GANA si b<1 (q* = exp((log n)^{1-b}))"),
        ("polinomial: n^eps", "Theta(eps * log n)",
         "Theta(1/eps) = O(1)", "PIERDE: q* = O(1), peor que log n"),
    ]
    for name, den, lq, verd in rows:
        print(f"{name:>24} | {den:>22} | {lq:>26} | {verd}")
    print()
    print("=> El umbral esta en perdida CUASI-POLINOMICA por nivel.")
    print("   Polylog (lo que da la derivacion via Ramsey: m=O(log^3 n) => L=O(log^12 n))")
    print("   esta comodamente del lado bueno.")
    print()
    print("CAVEAT cuantitativo: la conclusion es asintotica pero con umbral enorme --")
    print("   con L=2log^12 n el cruce q* solo supera log n alrededor de n ~ 1e320.")
    print("   Valido para la conjetura (que es asintotica), pero sin contenido practico.")
