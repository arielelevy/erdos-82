"""El conteo de conjuntos regulares esta gobernado por un DETERMINANTE. Test exacto.

abundancia_spread1.py midio un desvio sistematico +0.63 contra la prediccion generica
    log N_y ~ log C(m,y) - ((y-1)/2) log(2 pi sigma^2),   sigma^2 = y p (1-p)
o sea que hay MAS conjuntos regulares de los predichos. La sospecha: sigma^2 binomial es la
varianza equivocada. Para S aleatorio de tamano y, el vector de grados (deg_S(v))_{v in S} es
INTERCAMBIABLE y tiene covarianza no nula entre coordenadas:

    Var(deg_S(v)) = sigma^2 ,   Cov(deg_S(u), deg_S(v)) = rho   (u != v)

y la covarianza entre coordenadas es, a primer orden, q(1-q)*codeg(u,v): la matriz de
CODEGREES, o sea (A^2)_{S,S}. Regularidad = el vector de y-1 diferencias cae en 0. Para un
vector intercambiable, la covarianza de las diferencias es (sigma^2 - rho)(I + J), con

    det = (sigma^2 - rho)^{y-1} * y

y el CLT local en reticulo Z^{y-1} (covolumen 1) da la masa puntual det(2 pi Sigma)^{-1/2}:

    log N_y  ~  log C(m,y) - (y-1)/2 * log(2 pi (sigma^2 - rho))  -  1/2 * log y      (*)

Predicion (*) contra el conteo EXACTO. Si el desvio +0.63 se va a ~0, el mecanismo esta
identificado exactamente y el teorema a probar para T1 se vuelve concreto: acotar por abajo
el determinante de codegrees en todo grafo de spread acotado.

sigma^2 y rho se estiman por Monte Carlo sobre subconjuntos aleatorios de tamano y, o sea
que la correccion hipergeometrica entra sola, sin modelarla.

Uso: python abundancia_det.py --m 20 --ys 4,5,6,7,8 --muestras 2
"""
import argparse
import itertools
import math
import os

import numpy as np

from half_degree_set import save
from spread1_certified import spread1_graph


def cuenta_exacta(adj, m, y):
    n = 0
    for comb in itertools.combinations(range(m), y):
        mask = 0
        for v in comb:
            mask |= 1 << v
        d0 = (adj[comb[0]] & mask).bit_count()
        if all((adj[v] & mask).bit_count() == d0 for v in comb[1:]):
            n += 1
    return n


def momentos(adj, m, y, rng, T=40000):
    """sigma^2 = Var(deg_S(v)) y rho = Cov(deg_S(u), deg_S(v)) sobre S aleatorio de tam. y.

    Intercambiabilidad: se estiman promediando sobre los vertices de cada S muestreado.
    """
    s1 = s2 = 0.0        # suma y suma de cuadrados de los grados individuales
    cross = 0.0          # suma de productos de pares distintos dentro del mismo S
    n1 = n2 = 0
    for _ in range(T):
        S = rng.choice(m, size=y, replace=False)
        mask = 0
        for v in S:
            mask |= 1 << int(v)
        g = np.array([(adj[int(v)] & mask).bit_count() for v in S], dtype=float)
        s1 += g.sum()
        s2 += (g * g).sum()
        n1 += y
        tot = g.sum()
        cross += (tot * tot - (g * g).sum())   # sum_{u != v} g_u g_v
        n2 += y * (y - 1)
    mu = s1 / n1
    sigma2 = s2 / n1 - mu * mu
    rho = cross / n2 - mu * mu
    return mu, sigma2, rho


def pred_vieja(m, y, p):
    logC = math.lgamma(m + 1) - math.lgamma(y + 1) - math.lgamma(m - y + 1)
    sigma2 = max(y * p * (1 - p), 0.25)
    return logC - (y - 1) / 2 * math.log(2 * math.pi * sigma2)


def pred_det(m, y, sigma2, rho):
    logC = math.lgamma(m + 1) - math.lgamma(y + 1) - math.lgamma(m - y + 1)
    v = max(sigma2 - rho, 1e-9)
    return logC - (y - 1) / 2 * math.log(2 * math.pi * v) - 0.5 * math.log(y)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=20)
    ap.add_argument("--ys", default="4,5,6,7,8")
    ap.add_argument("--muestras", type=int, default=2)
    ap.add_argument("--mc", type=int, default=40000)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="resultados_funsearch/abundancia_det.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    m = args.m
    ys = [int(x) for x in args.ys.split(",")]
    res = []
    print(f"{'d':>3} {'y':>3} {'N_y':>8} {'log N':>7} {'pred vieja':>11} {'desv':>6} "
          f"{'pred det':>9} {'desv':>6}   {'sigma2':>7} {'rho':>7}", flush=True)
    for d in (max(2, (m - 3) // 2), max(2, m // 4)):
        for _ in range(args.muestras):
            adj, _b = spread1_graph(m, d, rng)
            if adj is None:
                continue
            p = sum(adj[v].bit_count() for v in range(m)) / (m * (m - 1))
            for y in ys:
                N = cuenta_exacta(adj, m, y)
                if N == 0:
                    continue
                mu, s2, rh = momentos(adj, m, y, rng, args.mc)
                pv, pd = pred_vieja(m, y, p), pred_det(m, y, s2, rh)
                lg = math.log(N)
                res.append({"m": m, "d": d, "y": y, "N": N, "log_N": round(lg, 3),
                            "pred_vieja": round(pv, 3), "desv_vieja": round(lg - pv, 3),
                            "pred_det": round(pd, 3), "desv_det": round(lg - pd, 3),
                            "sigma2": round(s2, 4), "rho": round(rh, 4)})
                save(args.out, res)
                print(f"{d:3} {y:3} {N:8} {lg:7.2f} {pv:11.2f} {lg - pv:6.2f} "
                      f"{pd:9.2f} {lg - pd:6.2f}   {s2:7.3f} {rh:7.3f}", flush=True)
    if res:
        dv = [r["desv_vieja"] for r in res]
        dd = [r["desv_det"] for r in res]
        print(f"\ndesvio prediccion VIEJA (binomial):  medio {sum(dv) / len(dv):+.3f}  "
              f"rango [{min(dv):+.2f}, {max(dv):+.2f}]", flush=True)
        print(f"desvio prediccion DETERMINANTE:      medio {sum(dd) / len(dd):+.3f}  "
              f"rango [{min(dd):+.2f}, {max(dd):+.2f}]", flush=True)
        print("\nlectura: si |medio| y el rango se achican, el mecanismo es el determinante "
              "de codegrees\n         y T1 se reduce a acotarlo por abajo en spread acotado.",
              flush=True)


if __name__ == "__main__":
    main()
