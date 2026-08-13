# -*- coding: utf-8 -*-
"""TECHO DE K(p), v2 — corrige DOS defectos de techo_Kp.py.

(A) p0 era FIJO en 0.70. La saturacion observada (delta* clavado en 0.0314) ocurrio
    exactamente cuando el binding llego a p = 0.700 = p0. O sea: pudo ser artefacto
    del diseno, no del problema. Aca p0 es variable.

(B) K(0.5) = 0.5048 esta POR DEBAJO de la vara GNNW 0.51929, y el teorema completo de
    GNNW aplica SIEMPRE (nuestro candidato no necesita nada para invocarlo). Entonces
    K_eff(p) >= max(K_lemma11(p), 0.51929) es GRATIS, y hoy no se esta usando.
    Con ese piso, el binding no puede bajar de p ~ 0.53.

CRITERIO PREFIJADO: si con p0 chico (0.55) + piso GNNW el delta* pasa de 0.05, la ruta
"mejorar K(p)" REVIVE y la conclusion de techo_Kp.py era un artefacto. Si se queda
cerca de 0.0314, la saturacion es real y estructural.
"""
import importlib.util, io, contextlib, math, sys, json

spec = importlib.util.spec_from_file_location("cnp", "conjunta_np.py")
M = importlib.util.module_from_spec(spec)
sys.argv = ["x"]
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(M)

VARA = 1 / math.log2(3.7992)     # 0.51929 — piso gratis por el teorema de GNNW


def K_eff(p, theta, p0, piso):
    k = M.K(p)
    if piso:
        k = max(k, VARA)
    if p > p0:
        k = k + theta * ((p - p0) / (1.0 - p0)) * (1.0 - k)
    return k


def C_boost_eff(t, delta, theta, p0, piso):
    p = 0.5 + t / 2.0
    if not 0 < p < 1:
        return -9.9
    k = K_eff(p, theta, p0, piso)
    return 2.0 * (k - 0.5 - delta) / k


def H(s):
    if s <= 0 or s >= 1:
        return 0.0
    return -s * math.log2(s) - (1 - s) * math.log2(1 - s)


def cake(s, t, c, gamma):
    return c * (H(s) - max(s, 1 - s) * math.log2(1.0 / t)) + 4.0 * gamma


def cubre(delta, gamma, theta, p0, piso, ns=120, nt=900):
    c = 0.5 + delta
    for i in range(1, ns):
        s = i / float(ns)
        for j in range(1, nt):
            t = j / float(nt)
            cc = cake(s, t, c, gamma)
            if cc <= 0.0:
                continue
            if C_boost_eff(t, delta, theta, p0, piso) < cc:
                return False
    return True


def delta_star(gamma, theta, p0, piso, lo=0.0, hi=0.9):
    if not cubre(lo, gamma, theta, p0, piso):
        return 0.0
    for _ in range(26):
        mid = (lo + hi) / 2
        if cubre(mid, gamma, theta, p0, piso):
            lo = mid
        else:
            hi = mid
    return lo


def binding(delta, gamma, theta, p0, piso, ns=120, nt=900):
    c = 0.5 + delta
    best, arg = 1e9, None
    for i in range(1, ns):
        s = i / float(ns)
        for j in range(1, nt):
            t = j / float(nt)
            cc = cake(s, t, c, gamma)
            if cc <= 0.0:
                continue
            g = C_boost_eff(t, delta, theta, p0, piso) - cc
            if g < best:
                best, arg = g, (s, t)
    return arg


if __name__ == "__main__":
    print(f"vara GNNW (piso gratis) = {VARA:.5f}")
    print(f"K(0.50)={M.K(0.50):.4f}  K(0.55)={M.K(0.55):.4f}  K(0.60)={M.K(0.60):.4f}"
          f"   <- por debajo del piso en p bajo\n")

    print("PASO 1 — solo el piso GNNW (theta = 0, gratis, sin mejorar nada):")
    for piso in (False, True):
        d = delta_star(0.010, 0.0, 0.70, piso)
        s, t = binding(d, 0.010, 0.0, 0.70, piso)
        print(f"   piso={str(piso):5s}  delta* = {d:.5f}   binding t={t:.3f} p={0.5+t/2:.4f}")

    print("\nPASO 2 — theta = 1 (techo absoluto) variando p0, CON piso:")
    print("   p0      delta*(g=.01)   binding p    vs vara")
    out = {}
    for p0 in (0.70, 0.65, 0.60, 0.55, 0.52):
        d = delta_star(0.010, 1.0, p0, True)
        s, t = binding(d, 0.010, 1.0, p0, True)
        out[p0] = round(d, 5)
        print(f"   {p0:.2f}    {d:.5f}        {0.5+t/2:.4f}      {d/0.01929:.2f}x")
    json.dump(out, open("resultados_funsearch/techo_Kp_v2.json", "w"), indent=1)
