# -*- coding: utf-8 -*-
"""TECHO DE LA RUTA 'mejorar K(p) en p alto' — cuanto puede dar, COMO MAXIMO.

Contexto (2026-08-12): con la conjunta (w,t) ya hecha (conjunta_ws.py), s=1/2 es el
peor caso DERIVADO y delta* = 0.0249/0.0302 queda confirmado. La ruta de subir l/y
murio. perfil_capas §3 deja dos candidatos de margen; este script acota el primero.

El binding esta en t = 0.624, o sea p = 1/2 + t/2 = 0.812. Ahi el Lema 11 nos da
K ~ 0.63 mientras el extremo-completo vale 1.0 (perfil_capas §2: "K(1) = 0.70 por mi
region, contra el 1.0 del extremo-completo"). La pregunta: si esa brecha se cerrara
en una fraccion theta, cuanto sube delta*?

  K_theta(p) = K(p) + theta * ramp(p) * (1 - K(p)),   ramp = 0 en p<=p0, 1 en p=1

theta = 1 es el TECHO ABSOLUTO de la ruta (K = 1 en p alto, el extremo-completo).
No es alcanzable; sirve para acotar el premio maximo.

CRITERIO PREFIJADO: si theta = 1 (el techo absoluto) no lleva delta* comodamente
arriba de 0.05, la ruta NO vale el trabajo analitico y el margen tiene que salir del
lado azul del candidato. Si lo lleva, se justifica atacar K(p) en p alto.
"""
import importlib.util, io, contextlib, math, sys, json

spec = importlib.util.spec_from_file_location("cnp", "conjunta_np.py")
M = importlib.util.module_from_spec(spec)
sys.argv = ["x"]
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(M)

P0 = 0.70   # desde donde se permite mejorar


def ramp(p):
    if p <= P0:
        return 0.0
    return (p - P0) / (1.0 - P0)


def K_theta(p, theta):
    k = M.K(p)
    return k + theta * ramp(p) * (1.0 - k)


def C_boost_theta(t, delta, theta):
    p = 0.5 + t / 2.0
    if not 0 < p < 1:
        return -9.9
    k = K_theta(p, theta)
    return 2.0 * (k - 0.5 - delta) / k


def H(s):
    if s <= 0 or s >= 1:
        return 0.0
    return -s * math.log2(s) - (1 - s) * math.log2(1 - s)


def cake(s, t, c, gamma):
    return c * (H(s) - max(s, 1 - s) * math.log2(1.0 / t)) + 4.0 * gamma


def cubre(delta, gamma, theta, ns=200, nt=1200):
    c = 0.5 + delta
    for i in range(1, ns):
        s = i / float(ns)
        for j in range(1, nt):
            t = j / float(nt)
            cc = cake(s, t, c, gamma)
            if cc <= 0.0:
                continue
            if C_boost_theta(t, delta, theta) < cc:
                return False
    return True


def delta_star(gamma, theta, lo=0.0, hi=0.5):
    if not cubre(lo, gamma, theta):
        return 0.0
    for _ in range(34):
        mid = (lo + hi) / 2
        if cubre(mid, gamma, theta):
            lo = mid
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    print(f"K(p) actual:  K(0.75)={M.K(0.75):.4f}  K(0.812)={M.K(0.812):.4f}  "
          f"K(0.90)={M.K(0.90):.4f}  K(0.99)={M.K(0.99):.4f}")
    print(f"binding actual: t = 0.624  =>  p = 0.812\n")
    print(" theta   K_th(0.812)   d*(g=.01)   d*(g=.005)   vs vara 0.0192")
    out = {}
    for th in (0.0, 0.10, 0.25, 0.50, 0.75, 1.0):
        a = delta_star(0.010, th)
        b = delta_star(0.005, th)
        out[th] = dict(d001=round(a, 5), d0005=round(b, 5))
        print(f" {th:.2f}     {K_theta(0.812, th):.4f}      {a:.5f}     {b:.5f}"
              f"      {a/0.01929:.2f}x / {b/0.01929:.2f}x")
    json.dump(out, open("resultados_funsearch/techo_Kp.json", "w"), indent=1)
    print("\ntheta=1 es el TECHO ABSOLUTO (K=1 en p alto). No alcanzable.")
