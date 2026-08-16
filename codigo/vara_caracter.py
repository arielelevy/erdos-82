"""La vara es una SUMA DE CARACTER sobre un ensemble con ventana de grados.

De p1_puro.jl:
    sg    = (-1)^{alpha - a_1 + d_1}                 <- una PARIDAD de la configuracion
    ratio = |sum_{adm} g_tau * sg| / sum_{adm} |g_tau|

o sea  rho^{k-w} = |correlacion entre la paridad y el peso, sobre el ensemble admisible|.
El ensemble admisible es {deg_i + a_i + b_i en {q, q+1} para todo i}: una VENTANA DE GRADOS.

=> la vara NO es "cancelacion de signos" generica: es ANTI-CONCENTRACION de una paridad
   sobre un ensemble condicionado por grados. Y eso decide si decae exponencial o
   polinomialmente.
"""
K = 7
LAM = [0.26, 0.01, 0.0005, 0.0005, 0.02, 0.21, 0.67, 1.0]   # k=7 gnp; w=2,3 bajo resolucion
EPS = 2 ** (1 - 0.0356 / 0.5356) - 1

print("rho_eff(w) = Lambda_w^{1/(2(k-w))}  —  la tasa por vertice, peso por peso")
print("=" * 78)
print(f"{'w':>3} {'k-w':>4} {'Lam_w':>9} {'rho_eff':>9} {'vs eps=0,90995':>16} {'zona':>12}")
for w in range(K + 1):
    j = K - w
    r = LAM[w] ** (1 / (2 * j)) if j > 0 else 1.0
    zona = "REGALABLE" if (w <= 0.1 * K or w >= 0.9 * K) else "hay que probar"
    marca = "CUMPLE" if r <= EPS else "excede"
    print(f"{w:>3} {j:>4} {LAM[w]:>9.4f} {r:>9.4f} {marca:>16} {zona:>12}")

print()
print("LO QUE SE SABE Y LO QUE NO, POR ZONA DE w")
print("=" * 78)
print("  w = 1  (REGALABLE): medido por DFT hasta k = 80. rho_eff CRECE: 0,862 -> 0,945,")
print("         decaimiento POLINOMIAL ~k^{-0,9} => rho_eff -> 1. Excede la vara en k~40.")
print("         No importa: esta en la zona que se regala (C(k,1) es despreciable).")
print()
print("  w MEDIOS (HAY QUE PROBAR): rho_eff medido 0,52-0,68 a k = 7. Comodo.")
print("         ⚠ PERO NO HAY NINGUNA MEDICION A k GRANDE. La DFT de p1_rho esta")
print("         construida para w = 1 ('nivel k, w=1') y nunca se extendio.")
print()
print("  ⟹ LA PREGUNTA DECISIVA, Y NADIE LA MIDIO: en los w medios, rho_eff(w) tambien")
print("     crece hacia 1 (y entonces la vara falla asintoticamente) o se queda acotado")
print("     debajo de 0,91?")
print()
print("EL EXPERIMENTO QUE LO DECIDE")
print("=" * 78)
print("  Extender la DFT de la transferencia a w >= 2. Es la MISMA maquinaria que ya")
print("  llego a k = 80 en w = 1: hay que cambiar el conjunto J0 sobre el que se suma.")
print("  Sin eso, todo lo que hay en los w que sostienen la vara es k <= 7 — y la leccion")
print("  del propio proyecto es que a k <= 8 una ley 1/k se disfraza de geometrica.")
