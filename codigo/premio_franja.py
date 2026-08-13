# -*- coding: utf-8 -*-
"""CUANTO VALE correr el binding: delta* si otro mecanismo cubriera la franja t < t0.

2026-08-13. El mapa lam_bind(p) (K_p_gnnw) muestra que subiendo el punto de operacion
K(p) SUBE y el lambda de Ramsey pedido BAJA hacia donde las cotas son mejores: los dos
efectos empujan igual. Y el binding esta clavado en el BORDE DE LA ZONA LIBRE, o sea que
quien elige el punto de operacion es el LAYER-CAKE, no Ramsey.

=> Pregunta bien planteada y NUESTRA: si la franja t <= t0 se cubriera con otro mecanismo,
   cuanto delta* daria el resto? Esto acota el premio ANTES de perseguirlo.

CRITERIO PREFIJADO (antes de correr): si delta*(t0) se queda debajo de ~0.035 para todo
t0 alcanzable, la franja NO es el cuello y la ruta se descarta. Si sube fuerte, es la
ruta correcta y hay que preguntarse que mecanismo cubre t chico.
"""
import importlib.util, io, contextlib, math, sys

spec = importlib.util.spec_from_file_location("cnp", "conjunta_np.py")
m = importlib.util.module_from_spec(spec)
sys.argv = ["x"]
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(m)
from K_p_gnnw import h

def H(s):
    if s <= 0 or s >= 1: return 0.0
    return -s*math.log2(s) - (1-s)*math.log2(1-s)

def cake_ws(s, t, c, gamma):
    lr = max(s, 1.0 - s)
    return c*(H(s) - lr*math.log2(1.0/t)) + 4.0*gamma

NS, NT = 200, 800
def cubre(delta, gamma, t0):
    c = 0.5 + delta
    for i in range(1, NS):
        s = i/float(NS)
        for j in range(1, NT):
            t = j/float(NT)
            if t < t0: continue
            cc = cake_ws(s, t, c, gamma)
            if cc <= 0.0: continue
            if m.C_boost(t, delta) < cc: return False
    return True

def dstar(gamma, t0):
    lo, hi = 0.0, 0.30
    if not cubre(lo, gamma, t0): return 0.0
    for _ in range(28):
        mid = (lo+hi)/2
        if cubre(mid, gamma, t0): lo = mid
        else: hi = mid
    return lo

def peor(delta, gamma, t0):
    c = 0.5+delta; best = 1e9; arg = None
    for i in range(1, NS):
        s = i/float(NS)
        for j in range(1, NT):
            t = j/float(NT)
            if t < t0: continue
            cc = cake_ws(s, t, c, gamma)
            if cc <= 0.0: continue
            d = m.C_boost(t, delta) - cc
            if d < best: best, arg = d, (s, t)
    return arg, best

LAMS = [0.02*i for i in range(1, 500)]
def lam_bind_de_p(p):
    from K_p_gnnw import ymax
    best = (0, None, None)
    for imu in range(2, 98):
        mu = imu/100
        x = p**(1/(1-mu))*(1-mu)
        if not 0 < x < 1: continue
        v = x*ymax(x)*mu
        if v > best[0]: best = (v, mu, x)
    x = best[2]
    ys = [((h(l)/x)**(1/l), l) for l in LAMS]
    y, l = min(ys)
    return l, 1.0/h(l)

for gamma in (0.01, 0.005):
    print(f"\n=== gamma = {gamma} ===")
    print("  t0     delta*    peor (s,t)        p = 1/2+t/2   lam_bind   base Ramsey")
    for t0 in (0.0, 0.15, 0.225, 0.30, 0.40, 0.50, 0.60, 0.70):
        d = dstar(gamma, t0)
        arg, mar = peor(d, gamma, t0)
        if arg is None:
            print(f"  {t0:.3f}  {d:.5f}   (sin binding)")
            continue
        s, t = arg
        p = 0.5 + t/2
        l, base = lam_bind_de_p(p)
        print(f"  {t0:.3f}  {d:.5f}   s={s:.3f} t={t:.4f}   {p:.4f}      {l:5.2f}    {base:7.3f}")
    sys.stdout.flush()
