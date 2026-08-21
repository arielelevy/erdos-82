"""AUDIT 2 — el techo del PRIMER MOMENTO sobre PERFILES, sin Fourier en ningun lado.

Pregunta: el referee dice que "el techo real del conteo es Theta(m^{2/3})". Eso es el
cruce para el perfil PLANO (= gnp = KSW). R1 tiene que valer para TODO host C-Ramsey, asi
que el techo de la RUTA es el MINIMO sobre perfiles del mismo cruce N_y >= 1.

Modelo (el de R1_techo.jl / R1_p1_banda.py, escrito en cerrado):
  host con densidades p_v; P(arista uv) = (p_u+p_v)/2
  para S de tamano y:  mu_u = ((y-1)/2)(p_u + pbar_S),  sigma^2 = (y-1)/4
  LCLT:  log P(S regular) = log p_eq_plano(y) - y*Var_S(mu)/(2 sigma^2)
                          = log p_eq_plano(y) - (y(y-1)/2)*Var_S(p)
  y la suma sobre S se hace por BANDAS de densidad (el ensemble correcto: restringirse a
  una banda casi plana es gratis y es lo que hace AKS Teor 1.2):
      log E[N_y] >= max_w [ log C(n_w, y) + log p_eq(y) - (y(y-1)/2)*(w^2/12) ]
  con n_w = # vertices en una ventana de ancho w  (perfil uniforme en [1/2-s,1/2+s]).

Es una COTA INFERIOR de log E[N_y] (elegir una banda concreta), o sea que si aun asi el
cruce se queda en sqrt(m), el techo sqrt(m) NO es artefacto de Fourier.
"""
import math

def log_comb(n, k):
    if k < 0 or k > n:
        return -math.inf
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


from functools import lru_cache


@lru_cache(maxsize=None)
def log_p_eq(y):
    """LCLT del caso plano, Sigma=(1/4)[(y-2)I+J], covolumen de red 2."""
    c = (math.log(2.0) + y * math.log(2.0) - (y / 2) * math.log(2 * math.pi)
         - ((y - 1) / 2) * math.log(y - 2) - 0.5 * math.log(2 * y - 2))
    mu = (y - 1) / 2.0
    # suma sobre d admisibles (y*d par) de exp(-2y(d-mu)^2/(y-1)); truncada a +-6 sigmas
    sig = math.sqrt((y - 1) / (4.0 * y))
    lo = max(0, int(mu - 8 * sig) - 2)
    hi = min(y - 1, int(mu + 8 * sig) + 2)
    s = sum(math.exp(-2.0 * y * (d - mu) ** 2 / (y - 1))
            for d in range(lo, hi + 1) if (y * d) % 2 == 0)
    return c + math.log(s)


def log_EN(m, y, s, kpen=1.0):
    """cota inferior de log E[N_y] para perfil uniforme en [1/2-s,1/2+s], optimizando banda.
       kpen escala la penalizacion (sensibilidad a la constante de la derivacion)."""
    if y < 4 or y > m:
        return -math.inf
    best = -math.inf
    L = 2 * s if s > 0 else 0.0
    if L == 0:
        return log_comb(m, y) + log_p_eq(y)
    # barrido geometrico de anchos de banda
    w = L
    while w > L * 1e-9:
        nw = max(int(m * w / L), 0)
        if nw >= y:
            pen = kpen * (y * (y - 1) / 2.0) * (w * w / 12.0)
            v = log_comb(nw, y) + log_p_eq(y) - pen
            if v > best:
                best = v
        w *= 0.8
    return best


def y_star(m, s, kpen=1.0):
    """busqueda binaria: log_EN es decreciente en y una vez pasado el maximo."""
    lo, hi = 4, m - 2
    if log_EN(m, lo, s, kpen) < 0:
        return 0
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if log_EN(m, mid, s, kpen) >= 0:
            lo = mid
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    ms = [256, 1024, 4096, 16384, 65536, 262144, 1000000]
    print("y* = max{y : E[N_y] >= 1}  (primer momento, band-optimizado, SIN Fourier)\n")
    for s, nombre in [(0.0, "plano p=1/2 (gnp/KSW)"),
                      (0.25, "AKS 1/4..3/4"),
                      (0.45, "spread 0,05..0,95"),
                      (0.10, "spread 0,4..0,6")]:
        ys = [y_star(m, s) for m in ms]
        xs = [math.log(m) for m in ms]
        ls = [math.log(v) for v in ys]
        mx = sum(xs) / len(xs); my = sum(ls) / len(ls)
        expo = (sum((x - mx) * (l - my) for x, l in zip(xs, ls))
                / sum((x - mx) ** 2 for x in xs))
        print(f"{nombre:>24}  exponente m^{expo:.3f}")
        print("        " + "  ".join(f"m={m}:y*={v} (y*/sqrt(m)={v/math.sqrt(m):.2f},"
                                     f" /m^2/3={v/m**(2/3):.2f})"
                                     for m, v in zip(ms[:4], ys[:4])))
        print("        " + "  ".join(f"m={m}:y*={v}" for m, v in zip(ms[4:], ys[4:])))
        print()

    print("SENSIBILIDAD a la constante de la penalizacion (perfil AKS 1/4..3/4):")
    for kpen in (0.25, 1.0, 4.0):
        ys = [y_star(m, 0.25, kpen) for m in ms]
        xs = [math.log(m) for m in ms]; ls = [math.log(v) for v in ys]
        mx = sum(xs) / len(xs); my = sum(ls) / len(ls)
        expo = (sum((x - mx) * (l - my) for x, l in zip(xs, ls))
                / sum((x - mx) ** 2 for x in xs))
        print(f"   kpen={kpen:>5}  exponente m^{expo:.3f}   y*(256)={ys[0]}  "
              f"y*(1e6)={ys[-1]}  y*/sqrt(m)|1e6 = {ys[-1]/1000:.2f}")
