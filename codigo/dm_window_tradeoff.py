"""El costo de la casi-regularidad DENTRO de la familia de construcciones de Dyson-McKay.

Contexto (MAPA.md §4). El bootstrap de AKS necesita la hipotesis (H_alpha): la clase
(1+eps)-casi-regular es un factor constante alpha > 1 peor que el minimo global. Toda la
evidencia que se tenia era "las construcciones extremales conocidas son heterogeneas". Al leer
los papers eso resulta ENGANOSO: la heterogeneidad esta en el perfil de probabilidades, no en
los grados.

  AKS 2008 (Teor 1.4, f(n,1) <= O(sqrt(n) log^{3/4} n)):  p_i = 1/4 + i/(2n), arista con
      probabilidad p_i p_j. Grado esperado ~ p_i * n/2, luego Delta/delta ~ 3.
  Dyson-McKay 2026 (Teor 1.1, f(n) <= 4.257 sqrt(n)):  a_i iid uniforme en [alpha, 1-alpha]
      con alpha = 0.191, arista ij con probabilidad (a_i+a_j)/2. Grado esperado proporcional a
      a_i + 1/2, luego Delta/delta = (1.5-alpha)/(0.5+alpha) = 1.894.

O sea que la mejor construccion conocida YA es 1.9-casi-regular: la casi-regularidad con c ~ 2
no cuesta nada. La pregunta que queda viva es la ventana ESTRECHA, c = 1+eps chico, que es la
clase que entrega el Teorema 1.2 de AKS (tamano lineal). Y ahi el funcional de DM se puede
evaluar en forma cerrada.

Reingenieria del funcional de DM (verificada contra su numero). Su cota final es

    P(hay regular de orden k) <= O(k^2) * base^k,
    base = 2*C*e*(1-alpha) / ( (1-2 alpha) sqrt((alpha-eps)(1-alpha+eps)) ),   n <= C k^2

Con eps -> 0, definiendo X(alpha) = 2(1-alpha) / ( (1-2 alpha) sqrt(alpha (1-alpha)) ), la
condicion base < 1 es C < 1/(e X(alpha)), y entonces

    f(n) <= sqrt(n / C) = A(alpha) sqrt(n),    A(alpha) = sqrt(e X(alpha)).

Chequeo: alpha = 0.191 da C = 0.05522 contra 9/163 = 0.05521 y A = 4.256 contra 4.257. Exacto.

Lo que este script calcula: A como funcion de la razon de casi-regularidad
r(alpha) = (1.5-alpha)/(0.5+alpha). Al angostar la ventana (alpha -> 1/2, r -> 1) el factor
(1-2 alpha) del denominador de X tiende a 0, luego A -> infinito: la familia de DM **no puede**
construir grafos casi-regulares con constante chica. El cociente A(r)/A(1.894) es el costo de la
casi-regularidad dentro de la unica familia conocida, y es exactamente la forma de alpha que el
bootstrap necesita.

ADVERTENCIA de direccion. A(r) es una cota SUPERIOR de f_r, no inferior. Que la familia de DM
empeore al angostar la ventana NO prueba (H_alpha): probaria (H_alpha) solo si esa familia fuera
optima en las dos clases. Es evidencia cuantitativa sobre la unica familia conocida, no un
teorema.
"""
import math


def X(alpha):
    return 2 * (1 - alpha) / ((1 - 2 * alpha) * math.sqrt(alpha * (1 - alpha)))


def C_max(alpha):
    """Mayor C con n <= C k^2 admisible: la cota de DM es f(n) <= sqrt(n/C)."""
    return 1.0 / (math.e * X(alpha))


def A(alpha):
    """Constante de la cota superior: f(n) <= A sqrt(n)."""
    return math.sqrt(math.e * X(alpha))


def ratio(alpha):
    """Razon de casi-regularidad Delta/delta del grafo construido."""
    return (1.5 - alpha) / (0.5 + alpha)


def alpha_de_ratio(r):
    """Inversa: la ventana [alpha, 1-alpha] que da razon de grados r."""
    return (1.5 - 0.5 * r) / (1.0 + r)


def main():
    a_dm = 0.191
    print("Verificacion contra Dyson-McKay (alpha = 0.191, su eps = 0.0001):")
    print(f"  C_max      = {C_max(a_dm):.6f}   contra 9/163 = {9 / 163:.6f}")
    print(f"  A          = {A(a_dm):.4f}       contra sqrt(163/9) = {math.sqrt(163 / 9):.4f}")
    print(f"  razon D/d  = {ratio(a_dm):.4f}")
    print()
    print("AKS 2008, mismo calculo de grados: p_i = 1/4 + i/(2n), grado ~ p_i n/2")
    print(f"  razon D/d  = {(3 / 4) / (1 / 4):.2f}  (p_i de 1/4 a 3/4)")
    print()
    print("Costo de angostar la ventana de grados, dentro de la familia de DM:")
    print(f"{'r = D/d':>9} {'alpha':>8} {'C_max':>10} {'A(r)':>9} {'A(r)/A(1.894)':>14}"
          f" {'f(n) <=':>14}")
    base = A(a_dm)
    for r in (1.894, 1.8, 1.6, 1.4, 1.3, 1.2, 1.1, 1.05, 1.02, 1.01):
        al = alpha_de_ratio(r)
        if not (0 < al < 0.5):
            continue
        print(f"{r:9.3f} {al:8.4f} {C_max(al):10.6f} {A(al):9.3f} {A(al) / base:14.2f}"
              f"   {A(al):.2f} sqrt(n)")
    print()
    print("Lectura. A(r) -> infinito cuando r -> 1 porque el factor (1-2 alpha) del")
    print("denominador de X(alpha) tiende a 0. El cociente A(r)/A(1.894) es el costo de exigir")
    print("casi-regularidad r en la unica familia de construcciones conocida, y es la forma")
    print("exacta de la ganancia alpha que pide el bootstrap (MAPA.md §4).")
    print()
    print("Consecuencia para el bootstrap: con la ganancia alpha y gamma = (eps/12)^{208/eps^2}")
    print("del Teorema 1.2 de AKS, el exponente que sale es delta = log(alpha)/log(1/gamma).")
    print(f"{'eps':>7} {'r = 1+eps':>10} {'alpha (costo)':>14} {'log(1/gamma)':>13} {'delta':>12}")
    for eps in (0.5, 0.3, 0.2, 0.1, 0.05):
        r = 1 + eps
        al = alpha_de_ratio(r)
        if not (0 < al < 0.5):
            continue
        gain = A(al) / base
        log_inv_gamma = (208.0 / eps ** 2) * math.log(12.0 / eps)
        delta = math.log(gain) / log_inv_gamma
        print(f"{eps:7.2f} {r:10.2f} {gain:14.2f} {log_inv_gamma:13.1f} {delta:12.3e}")
    print()
    print("El exponente es minusculo pero POSITIVO, y cualquier potencia positiva de n aplasta")
    print("log n. La constante gamma solo mueve el exponente, no su signo.")


if __name__ == "__main__":
    main()
