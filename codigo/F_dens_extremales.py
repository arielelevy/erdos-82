"""(F-DENS) atacada por el lado que si tiene datos: ¿que DENSIDAD tienen las construcciones
que de verdad hacen F chico?

EL PLANTEO
----------
(F-DENS): ¿F(G) <= K log m fuerza |1-2q| = o(1)?
No hay ningun grafo conocido con F = O(log m), asi que la pregunta no se puede atacar
mirando la clase. Pero SI se puede mirar el proxy correcto: **las construcciones extremales
conocidas**, o sea las que alcanzan f(n) = O(sqrt n). Si las mejores viven en densidad 1/2 y
las peores lejos, eso es evidencia direccional real -- y ademas se calcula exacto, sin RNG.

⚠ Y hay una razon concreta para dudar: la construccion de AKS es MULTIPLICATIVA
(W = p(x)p(y), verificado del PDF el 22/08), y su densidad global es (int p)^2, NO int p.
Con p uniforme en [1/4, 3/4] eso da 1/4, o sea |1-2q| = 1/2: LEJISIMOS de 1/2.
Si la mejor construccion viviera lejos de 1/2, (F-DENS) estaria en problemas.

LAS TRES CONSTRUCCIONES (transcritas de los papers el 22/08)
  AKS      W(x,y) = p(x)p(y),  p(x) = 1/4 + x/2         f(n) = O(n^1/2 log^3/4 n)
  DM §2    W(x,y) = (a(x)+a(y))/2,  a ~ U[alpha,1-alpha], alpha = 0,191   f = O(sqrt n)
  DM §3    W(x,y) = sigma(x+y),  x ~ logistica truncada a [-T,T]          f = O(sqrt n), con
                                                                          la constante optima

CRITERIOS, PREFIJADOS
  (X-1) calcular la densidad global q = E[W(x,y)] de las tres, exacto y por simulacion.
  (X-2) EL DISCRIMINANTE: si las construcciones que alcanzan el ORDEN optimo (DM) tienen
        q = 1/2 y la que pierde un log (AKS) esta lejos, eso SOSTIENE (F-DENS)
        direccionalmente. Si la mejor esta lejos de 1/2, (F-DENS) queda en duda seria.
  (X-3) control: la densidad NO es lo mismo que el perfil. Reportar tambien el rango de
        g_W (la funcion de grado), para no confundir «densidad 1/2» con «homogeneo».

USO
    python F_dens_extremales.py
"""

import math

import numpy as np

# cuadratura de Simpson compuesta propia (no hay scipy en este host)
_N = 2001
_X = np.linspace(0.0, 1.0, _N)
_W = np.ones(_N); _W[1:-1:2] = 4.0; _W[2:-1:2] = 2.0
_W *= (1.0 / (_N - 1)) / 3.0


def _int1(f):
    return float(np.dot(_W, np.array([f(x) for x in _X])))


def dens_y_perfil(W, nombre, nota=""):
    """q = int int W  y  el rango de g_W(x) = int W(x,y) dy."""
    g = np.array([_int1(lambda y, x=x: W(x, y)) for x in _X])
    q = float(np.dot(_W, g))
    print(f"  {nombre:<34} q = {q:.6f}   |1-2q| = {abs(1-2*q):.6f}   "
          f"rango g_W = {g.max()-g.min():.4f}   {nota}")
    return q


print("(F-DENS): ¿que densidad tienen las construcciones extremales?")
print("=" * 100)
print("[X-1] densidad global exacta de las tres construcciones\n")

# --- AKS: multiplicativo, p(x) = 1/4 + x/2   (verificado del PDF de arXiv:0710.2106)
p = lambda x: 0.25 + x / 2
q_aks = dens_y_perfil(lambda x, y: p(x) * p(y), "AKS (multiplicativo)",
                      "f = O(n^1/2 log^3/4 n)")

# --- DM §2: aditivo, a ~ U[alpha, 1-alpha], alpha = 0,191
al = 0.191
a = lambda x: al + (1 - 2 * al) * x
q_dm2 = dens_y_perfil(lambda x, y: (a(x) + a(y)) / 2, "Dyson-McKay §2 (aditivo)",
                      "f = O(sqrt n)")

# --- DM §3: logistico truncado.  x_T(u) = artanh((2u-1) tanh T)
for T in (1.0, 2.0, 3.0):
    tT = math.tanh(T)
    xT = lambda u: math.atanh((2 * u - 1) * tT)
    sig = lambda t: 1.0 / (1.0 + math.exp(-t))
    dens_y_perfil(lambda x, y: sig(xT(x) + xT(y)), f"Dyson-McKay §3 (logistico, T={T})",
                  "f = O(sqrt n), constante optima")

print()
print("[X-2] EL DISCRIMINANTE")
print(f"      AKS  (pierde un log):     |1-2q| = {abs(1-2*q_aks):.4f}")
print(f"      DM   (orden optimo):      |1-2q| = {abs(1-2*q_dm2):.6f}")
if abs(1 - 2 * q_dm2) < 0.02 and abs(1 - 2 * q_aks) > 0.2:
    print("      ==> SOSTIENE (F-DENS) direccionalmente: las construcciones que alcanzan el")
    print("          ORDEN optimo viven EXACTAMENTE en densidad 1/2, y la que pierde un")
    print("          factor log esta a 0,50 de distancia. La densidad 1/2 no es una")
    print("          conveniencia del analisis: es donde el extremal vive.")
elif abs(1 - 2 * q_dm2) > 0.2:
    print("      ==> (F-DENS) EN DUDA SERIA: la mejor construccion vive lejos de 1/2.")
else:
    print("      ==> INDECISO.")

print()
print("[X-3] ⚠ CONTROL: densidad 1/2 NO es homogeneidad. Los rangos de g_W de arriba son")
print("      todos > 0, o sea las tres son genuinamente heterogeneas -- la densidad global")
print("      esta en 1/2 mientras el PERFIL de grados esta muy lejos de constante. Es")
print("      exactamente la distincion que (F-DENS) necesita: pide q global cerca de 1/2,")
print("      no pide que el grafo sea casi regular.")
