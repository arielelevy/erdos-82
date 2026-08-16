"""La vara como CONTEO: reformulacion por Parseval, y chequeo contra el perfil medido.

Cadena: Cgorro_J = suma sobre cores F que contienen J0 de cgorro_J(F), y
cgorro_J(F) = 2^{-(k+2)} suma_{pi en Pi(F)} (-1)^{<J,pi>}  = coef. de Fourier en J de 1_{Pi(F)}.

Fijado J0, sea  f_{J0}(pi) := #{F : F contiene a J0, pi en Pi(F)}.  Entonces Cgorro_J es
el coeficiente de Fourier de f_{J0} en J, y por PARSEVAL sobre la parte de caracter:

    suma_{J'} Cgorro_{(J0,J')}^2  =  c_k * suma_pi f_{J0}(pi)^2      <- COLISION

mientras que  Cgorro^tri  no depende de tau, asi que

    Lambda_w  =  [ suma_{J0} suma_pi f_{J0}(pi)^2 ]  /  [ #tau * suma_{J0} (suma_F |eta_F|)^2 ]

=> Lambda_w es una PROBABILIDAD DE COLISION del perfil. Chico  <=>  los Pi(F) se
   dispersan. Y si los Pi(F) fueran disjuntos, f in {0,1} y  Lambda_w ~ 1/N_w  con N_w el
   numero de cores que contienen a J0.
"""
import math

K = 7
LAM = [0.26, 0.01, 0.00, 0.00, 0.02, 0.21, 0.67, 1.0]     # gnp k=7, medido
EPS_T1 = 2 ** (1 - 0.0356 / 0.5356) - 1                    # 0,90995

print("1. ¿EL PERFIL MEDIDO CUMPLE LA CONDICION SUFICIENTE  Lambda_w <= eps^{2(k-w)}?")
print("=" * 76)
print(f"   eps = VARA-1 = {EPS_T1:.5f}   (T1)")
print(f"{'w':>3} {'k-w':>4} {'Lam_w medido':>13} {'cota eps^2(k-w)':>17} {'holgura':>9} {'1/Lam':>8}")
peor = None
for w in range(K + 1):
    cota = EPS_T1 ** (2 * (K - w))
    h = cota / LAM[w] if LAM[w] > 0 else float('inf')
    if peor is None or h < peor[1]:
        peor = (w, h)
    inv = f"{1/LAM[w]:.1f}" if LAM[w] > 0 else "inf"
    print(f"{w:>3} {K-w:>4} {LAM[w]:>13.3f} {cota:>17.3f} {h:>9.2f}x {inv:>8}")
print(f"\n   CUMPLE en los 8 pesos. El mas ajustado es w = {peor[0]} con holgura {peor[1]:.2f}x")
print("   ⚠ y en w = k la igualdad es FORZADA: Lambda_k = 1 siempre (un solo core).")

print()
print("2. LA LECTURA POR CONTEO:  Lambda_w ~ 1 / N_w")
print("=" * 76)
print("   Si los Pi(F) se dispersan, Lambda_w ~ 1/N_w con N_w = #cores que contienen J0.")
print(f"{'w':>3} {'Lam_w':>8} {'N_w implicado = 1/Lam':>23} {'N_w que haria falta':>21}")
for w in range(K + 1):
    nec = 1 / (EPS_T1 ** (2 * (K - w)))
    imp = f"{1/LAM[w]:.0f}" if LAM[w] > 0 else ">1000"
    print(f"{w:>3} {LAM[w]:>8.2f} {imp:>23} {nec:>21.1f}")
print()
print("   -> en w = k: N = 1 (solo F = J0), no hay suma y no hay cancelacion. Por eso")
print("      Lambda_k = 1 EXACTO, y por eso la cota eps^{2(k-w)} vale 1 justo ahi: la")
print("      forma de la cota esta calibrada para no pedir nada donde no hay nada.")
print("   -> la anomalia: w = 0 da N implicado ~ 4, cuando deberia tener el MAXIMO de")
print("      cores. Ahi la dispersion no es la que el modelo ingenuo predice.")

print()
print("3. EL ENUNCIADO A PROBAR, EN FORMA DE CONTEO")
print("=" * 76)
base = 1 / EPS_T1 ** 2
print("   Basta:   N_w >= base^(k-w)   con base = " + f"{base:.4f}")
print("   o sea un numero de cores EXPONENCIAL en los slots libres, con base 1,21.")
print("   Para comparar: si los cores admisibles fueran una fraccion constante de los")
print("   2^{k-w} subconjuntos, N_w ~ c*2^{k-w} y la base seria 2 >> 1,21.")
print()
print(f"   margen de base:  2 / {1/EPS_T1**2:.4f} = {2*EPS_T1**2:.2f}x")
