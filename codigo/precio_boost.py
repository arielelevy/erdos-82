# -*- coding: utf-8 -*-
"""PRECIO DE DESTRABAR LA CONJUNTA — agnostico al mecanismo.

Contexto (2026-08-12). Tres rutas de margen quedaron acotadas o muertas:
  - subir l/y: NO existe (l/y=1 solo donde H(s)->0)                  [conjunta_ws.py]
  - mejorar K(p) en p alto: satura en delta* = 0.0314, +26 %          [techo_Kp.py]
  - lado azul: es MOLIENDA (Lema 11 ya es bicolor), no margen         [teorema_RAM §0.2]
Y el diagnostico comun: C_boost y C_cake son casi PARALELAS en t en [0.4, 0.8]
(margen 0.0062/0.0021/0.0002/0/0.0003/0.0019), asi que toda mejora LOCAL corre el
binding al tramo vecino.

Entonces la pregunta correcta no es "que da el mecanismo X" sino: cuanto tiene que
entregar CUALQUIER mecanismo, uniformemente sobre la ventana, para llegar a un delta*
dado. Esto pone precio antes de buscar.

  C_boost_lift(t) = C_boost(t) + Delta      (Delta = levante uniforme)

Interpretacion de Delta: cuanto mas rara puede ser una capa y todavia forzar
hom >= (1/2+delta)log2 m. Es el "poder extra" que el mecanismo debe dar.

CRITERIO PREFIJADO: se reportan los Delta necesarios para delta* = 0.03 / 0.05 /
0.0970 (la holgura medida de la cancelacion en el PEOR host duro). Si el Delta para
0.0970 es grande comparado con el C_boost tipico (~0.39 en el binding), entonces la
holgura de (TD) es inaccesible en principio y (RAM) se queda en delta ~ 0.03: ESE es
el resultado, y el esfuerzo va al manuscrito.
"""
import importlib.util, io, contextlib, math, sys, json

spec = importlib.util.spec_from_file_location("cnp", "conjunta_np.py")
M = importlib.util.module_from_spec(spec)
sys.argv = ["x"]
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(M)


def H(s):
    if s <= 0 or s >= 1:
        return 0.0
    return -s * math.log2(s) - (1 - s) * math.log2(1 - s)


def cake(s, t, c, gamma):
    return c * (H(s) - max(s, 1 - s) * math.log2(1.0 / t)) + 4.0 * gamma


def cubre(delta, gamma, D, ns=200, nt=1200):
    c = 0.5 + delta
    for i in range(1, ns):
        s = i / float(ns)
        for j in range(1, nt):
            t = j / float(nt)
            cc = cake(s, t, c, gamma)
            if cc <= 0.0:
                continue
            if M.C_boost(t, delta) + D < cc:
                return False
    return True


def delta_star(gamma, D, lo=0.0, hi=0.9):
    if not cubre(lo, gamma, D):
        return 0.0
    for _ in range(34):
        mid = (lo + hi) / 2
        if cubre(mid, gamma, D):
            lo = mid
        else:
            hi = mid
    return lo


def D_para(objetivo, gamma, lo=0.0, hi=2.0):
    for _ in range(40):
        mid = (lo + hi) / 2
        if delta_star(gamma, mid) >= objetivo:
            hi = mid
        else:
            lo = mid
    return hi


if __name__ == "__main__":
    print("C_boost en el binding actual (t=0.624, delta=0.0249) =",
          round(M.C_boost(0.624, 0.02489), 5))
    print("\n Delta    d*(g=.01)   d*(g=.005)    ganancia en d* (g=.01)")
    base = delta_star(0.010, 0.0)
    for D in (0.0, 0.01, 0.02, 0.05, 0.10, 0.20, 0.40):
        a = delta_star(0.010, D)
        b = delta_star(0.005, D)
        print(f" {D:.3f}   {a:.5f}     {b:.5f}      {a - base:+.5f}")
    print("\n objetivo d*   Delta necesario (g=.01)   como % del C_boost del binding (0.386)")
    out = {}
    for obj in (0.030, 0.050, 0.0970):
        D = D_para(obj, 0.010)
        out[obj] = round(D, 5)
        print(f"   {obj:.4f}        {D:.4f}                    {100*D/0.386:.0f} %")
    json.dump(out, open("resultados_funsearch/precio_boost.json", "w"), indent=1)
