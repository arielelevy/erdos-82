# K(p): el exponente de hom que el Lema 11 de GNNW (arXiv 2407.19026) entrega a un
# candidato (X,Y) con densidad GARANTIZADA d >= p y |X||Y| = m^2 (presupuesto pleno).
# max x*y*mu  s.a.  x <= p^{1/(1-mu)}(1-mu)  y  (x,y) en R, con R bootstrapeada de su
# propio Teorema 1: x*y^lam <= h(lam) = e^{-G(lam)} lam^lam/(1+lam)^{1+lam}.
# Salida verificada 2026-08-09 POST-FIX (lam>1 => lam*G(1/lam)): K(0.5)=0.5048,
# K(0.567)=0.5357, K(0.625)=0.5624; cruce con la vara 0.51929 en p ~ 0.531
# => t_boost = 0.0626 a la vara, 0.0871 a delta*=0.0249, 0.1102 a delta*=0.0302.
# (Los valores viejos "cruce en p ~ 0.567, K(0.625)=0.5448" son PRE-FIX: muertos.)
# Uso en calco_GNNW_2026-08-09.md secc. 3-4 (dicotomia por capas de (RAM) incondicional).
#
# ROBUSTEZ DE GRILLA — VERIFICADA 2026-08-12 (K_p_refinar.py).
# Las dos grillas de aca empujan en direcciones OPUESTAS y conviene tenerlo escrito:
#   - la de mu es un MAXIMO   -> grilla gruesa SUBESTIMA K (conservador)
#   - la de lambda es un MINIMO (ymax = min_lam ...) -> grilla gruesa SOBREestima K
# O sea que "aproximacion interior, solo puede mejorar" (perfil_capas §5) vale para mu
# y NO para lambda. Medido: refinando hasta 100x (lambda 0.05->0.0005 y rango 10->30,
# mu 0.01->0.0002), K(p) se mueve <= +0.00004 y SIEMPRE hacia arriba; los cuatro niveles
# coinciden en 5 decimales y el cruce con la vara da p ~ 0.5313 (declarado ~0.531).
# ⟹ delta* = 0.025-0.030 NO depende de la grilla. La reserva queda cerrada.
import math

def G(l):
    return (-0.25 * l + 0.03 * l * l + 0.08 * l ** 3) * math.exp(-l)

def h(l):
    # R(k, l*k): para l <= 1 usa G(l) directo; para l > 1, swap (Teorema 1 vale
    # para ell <= k): exponente por k = l * G(1/l).
    expo = G(l) if l <= 1 else l * G(1.0 / l)
    return math.exp(-expo) * l ** l / (1 + l) ** (1 + l)

LAMS = [0.05 * i for i in range(1, 200)]

def ymax(x):
    best = 1.0
    for l in LAMS:
        best = min(best, (h(l) / x) ** (1.0 / l))
    return best

def K(p):
    best = (0.0, None)
    for imu in range(5, 95):
        mu = imu / 100
        x = p ** (1.0 / (1.0 - mu)) * (1.0 - mu)
        if not 0 < x < 1:
            continue
        val = x * ymax(x) * mu
        if val > best[0]:
            best = (val, mu)
    return 2 * math.log(2) / math.log(1 / best[0]), best[1]

if __name__ == '__main__':
    print('p      K(p)/log2m   mu*')
    for p in (0.50, 0.55, 0.567, 0.588, 0.60, 0.625, 0.65, 0.70, 0.75):
        k, mu = K(p)
        print(f'{p:.3f}  {k:.4f}      {mu:.2f}')
    print('vara GNNW =', 1 / math.log2(3.7992))
