# -*- coding: utf-8 -*-
"""
RE-CORRIDA DE LA OPTIMIZACION CONJUNTA (w,t) DE (RAM), CON TODO CENTRADO.

Cambios respecto de integrar_constantes.py (bloque 1):
  (1) K(p) post-fix (lambda>1 -> lambda*G(1/lambda)), grilla fina propia.
  (2) La conversion sesgo->densidad se recalcula en la normalizacion CENTRADA:
          p = q + t*(1-q) ,   t = beta2_c = coef. de correlacion de codegrees
      (verificada exacta en verificar_centrado.py, criterio C6).
      A q = 1/2 recupera p = 1/2 + t/2, la formula vieja.
  (3) La erosion por casi-regularidad se toma de la medicion C6(b):
          |dens - (q + t(1-q))| <= 1.5 * max|p_v - q| = 1.5 * q * eps_reg .
  (4) C_cake(t) queda density-free (en variables centradas t es un coeficiente
      de correlacion en [-1,1], igual que a q = 1/2).
  (5) t_boost se computa con la K(p) post-fix (0.063-0.087, NO el 0.134 de
      calco_GNNW que venia de la tabla pre-fix).

CRITERIO PREFIJADO (escrito ANTES de correr; si falla, ESE es el resultado):
  D1  delta*(gamma) > 0.0192 (vara GNNW) para gamma en {0.02, 0.015, 0.01, 0.005}
      en el escenario conservador l/y = 1/2 y en el peor q admisible.
  D2  delta*(q) NO decreciente en q para q >= 1/2  (=> q = 1/2 es el peor caso
      y "WLOG q >= 1/2 por complemento" es la salida limpia).
  D3  t_free > t_boost (la dicotomia se solapa) en el delta* declarado.
  D4  el rango de q que necesita la maquinaria es [1/2, p_delta] con
      K(p_delta) = 1/2 + delta  (arriba de p_delta el Lema 11 cierra directo).

Salida: resultados_funsearch/conjunta_centrada.json
"""
import json
import math
import os

# ------------------------------------------------------------------ K(p)
def G(l):
    return (-0.25 * l + 0.03 * l * l + 0.08 * l ** 3) * math.exp(-l)


def h(l):
    expo = G(l) if l <= 1 else l * G(1.0 / l)
    return math.exp(-expo) * l ** l / (1 + l) ** (1 + l)


LAMS = [0.02 * i for i in range(1, 500)]
_LOGH = [(math.log(h(l)), l) for l in LAMS]


def ymax(x):
    if x <= 1e-300:
        return 1.0
    lx = math.log(x)
    lb = 0.0
    for lh, l in _LOGH:
        v = (lh - lx) / l
        if v < lb:
            lb = v
    return math.exp(lb)


def _K_raw(p):
    best = 0.0
    for imu in range(1, 990):
        mu = imu / 1000.0
        x = p ** (1.0 / (1.0 - mu)) * (1.0 - mu)
        if not 0 < x < 1:
            continue
        val = x * ymax(x) * mu
        if val > best:
            best = val
    return 2 * math.log(2) / math.log(1 / best)


_PGRID = [0.5 + 0.002 * i for i in range(0, 251)]
_KCACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "resultados_funsearch", "K_p_grid.json")
_KGRID = None


def _build():
    global _KGRID
    if os.path.exists(_KCACHE):
        with open(_KCACHE, encoding="utf-8") as f:
            g = json.load(f)
        if len(g) == len(_PGRID):
            _KGRID = g
            return
    _KGRID = [_K_raw(min(p, 0.9999)) for p in _PGRID]
    with open(_KCACHE, "w", encoding="utf-8") as f:
        json.dump(_KGRID, f)


def K(p):
    if _KGRID is None:
        _build()
    if p <= _PGRID[0]:
        return _KGRID[0]
    if p >= _PGRID[-1]:
        return _KGRID[-1]
    i = min(int((p - 0.5) / 0.002), len(_PGRID) - 2)
    w = (p - _PGRID[i]) / 0.002
    return _KGRID[i] * (1 - w) + _KGRID[i + 1] * w


VARA = 1 / math.log2(3.7992) - 0.5          # 0.0192135...

# ------------------------------------------------------- las dos curvas
def C_cake(t, c, gamma, lratio):
    """density-free en variables centradas."""
    return c * (1.0 - lratio * math.log2(1.0 / t)) + 4.0 * gamma


def C_boost(t, delta, q=0.5, eps_reg=0.0):
    """p = q + t(1-q) - 1.5*q*eps_reg   (centrado; C6 de verificar_centrado)."""
    p = q + t * (1.0 - q) - 1.5 * q * eps_reg
    if p <= 0.5:
        return -9.9
    k = K(p)
    return 2.0 * (k - 0.5 - delta) / k


def cubre(delta, gamma, lratio, q=0.5, eps_reg=0.0, n=4000):
    c = 0.5 + delta
    for i in range(1, n):
        t = i / float(n)
        cc = C_cake(t, c, gamma, lratio)
        if cc <= 0.0:
            continue
        if C_boost(t, delta, q, eps_reg) < cc:
            return False
    return True


def delta_star(gamma, lratio, q=0.5, eps_reg=0.0, lo=0.0, hi=0.25):
    if not cubre(lo, gamma, lratio, q, eps_reg):
        return 0.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if cubre(mid, gamma, lratio, q, eps_reg):
            lo = mid
        else:
            hi = mid
    return lo


def binding(delta, gamma, lratio, q=0.5, eps_reg=0.0, n=4000):
    c = 0.5 + delta
    best, bt = 1e9, None
    for i in range(1, n):
        t = i / float(n)
        cc = C_cake(t, c, gamma, lratio)
        if cc <= 0.0:
            continue
        s = C_boost(t, delta, q, eps_reg) - cc
        if s < best:
            best, bt = s, t
    return bt, best


def t_free(c, gamma, lratio, n=100000):
    """mayor t con C_cake(t) <= 0."""
    tf = 0.0
    for i in range(1, n):
        t = i / float(n)
        if C_cake(t, c, gamma, lratio) <= 0:
            tf = t
    return tf


def t_boost(delta, q=0.5, eps_reg=0.0, n=20000):
    for i in range(1, n):
        t = i / float(n)
        p = q + t * (1 - q) - 1.5 * q * eps_reg
        if p > 0.5 and K(p) >= 0.5 + delta:
            return t
    return None


RES = {"vara": VARA}

print("=" * 92)
print("CONTROL -- K(p) post-fix")
print("=" * 92)
tab = {}
for p in (0.50, 0.52, 0.531, 0.544, 0.567, 0.60, 0.625, 0.70, 0.815, 0.90):
    tab["%.3f" % p] = round(K(p), 4)
    print("   p=%.3f   K(p)=%.4f" % (p, K(p)))
print("   vara GNNW = %.6f    (K(p) = 1/2 + vara  en  p = ?)" % VARA)
RES["K_tabla"] = tab

print()
print("=" * 92)
print("D4 -- el rango de q que NECESITA la maquinaria:  [1/2, p_delta],  K(p_delta) = 1/2+delta")
print("=" * 92)
pd_tab = []
for d in (0.0192, 0.020, 0.025, 0.030):
    pdel = None
    for i in range(0, 251):
        p = 0.5 + 0.002 * i
        if K(p) >= 0.5 + d:
            pdel = p
            break
    pd_tab.append(dict(delta=d, p_delta=pdel))
    print("   delta = %.4f  ->  p_delta = %.3f   (host con q >= p_delta: Lema 11 cierra"
          " directo, sin la cadena de conteo)" % (d, pdel))
RES["p_delta"] = pd_tab

print()
print("=" * 92)
print("D1 -- delta*(gamma) con TODO centrado, escenario conservador l/y = 1/2, q = 1/2")
print("=" * 92)
print("   gamma     delta*     binding t   t_free    t_boost   solape   vs vara")
d1 = []
for gamma in (0.020, 0.015, 0.010, 0.005):
    d = delta_star(gamma, 0.5, q=0.5)
    bt, slack = binding(d, gamma, 0.5, q=0.5)
    tf = t_free(0.5 + d, gamma, 0.5)
    tb = t_boost(d, q=0.5)
    ok = d > VARA
    d1.append(dict(gamma=gamma, delta_star=round(d, 5), binding_t=bt,
                   t_free=round(tf, 4), t_boost=round(tb, 4) if tb else None,
                   supera_vara=bool(ok)))
    print("   %.4f   %.5f    %.3f       %.4f    %.4f    %s     %s"
          % (gamma, d, bt if bt else -1, tf, tb if tb else -1,
             "SI" if (tb and tb < tf) else "NO", "OK" if ok else "<-- BAJO LA VARA"))
RES["D1"] = d1

print()
print("   mismo cuadro con l/y = 1 (la estructura real l = y - w, w chico):")
d1b = []
for gamma in (0.020, 0.015, 0.010, 0.005):
    d = delta_star(gamma, 1.0, q=0.5)
    bt, _ = binding(d, gamma, 1.0, q=0.5)
    d1b.append(dict(gamma=gamma, delta_star=round(d, 5), binding_t=bt))
    print("   %.4f   %.5f    %.3f" % (gamma, d, bt if bt else -1))
RES["D1_lratio1"] = d1b

print()
print("=" * 92)
print("D2 -- monotonia en q (WLOG q >= 1/2 por complemento: F(G) = F(Gbar))")
print("=" * 92)
print("     q     delta*(g=.01)  delta*(g=.005)   binding t")
d2 = []
for q in (0.50, 0.52, 0.544, 0.60, 0.70, 0.80, 0.90):
    a = delta_star(0.010, 0.5, q=q)
    b = delta_star(0.005, 0.5, q=q)
    bt, _ = binding(a, 0.010, 0.5, q=q)
    d2.append(dict(q=q, d_g001=round(a, 5), d_g0005=round(b, 5), binding_t=bt))
    print("   %.3f    %.5f        %.5f        %.3f" % (q, a, b, bt if bt else -1))
RES["D2"] = d2
mono = all(d2[i]["d_g001"] <= d2[i + 1]["d_g001"] + 1e-9 for i in range(len(d2) - 1))
print("   monotona no decreciente en q: %s" % ("SI" if mono else "NO"))

print()
print("=" * 92)
print("PRESUPUESTO eps_reg recalculado con la conversion centrada (1.5*q*eps_reg)")
print("=" * 92)
epstab = []
for gamma in (0.010, 0.005):
    lo, hi = 0.0, 0.30
    for _ in range(40):
        mid = (lo + hi) / 2
        if delta_star(gamma, 0.5, q=0.5, eps_reg=mid) > VARA:
            lo = mid
        else:
            hi = mid
    epstab.append(dict(gamma=gamma, eps_reg_max=round(lo, 5)))
    print("   gamma=%.3f  ->  eps_reg admisible <= %.4f" % (gamma, lo))
RES["eps_reg"] = epstab

print()
print("=" * 92)
print("VEREDICTO (criterios prefijados)")
print("=" * 92)
D1 = all(r["supera_vara"] for r in d1)
D1_estricto = all(r["delta_star"] > VARA for r in d1)
D2 = mono
D3 = all((r["t_boost"] is not None and r["t_boost"] < r["t_free"]) for r in d1)
D4 = pd_tab[2]["p_delta"] is not None
print("   D1  delta* > vara para gamma en {0.02,0.015,0.01,0.005} : %s"
      % ("CUMPLE" if D1 else "FALLA"))
for r in d1:
    print("         gamma=%.3f -> delta* = %.5f  (%s vara %.5f)"
          % (r["gamma"], r["delta_star"], ">" if r["delta_star"] > VARA else "<", VARA))
print("   D2  delta*(q) no decreciente (q=1/2 peor caso)          : %s"
      % ("CUMPLE" if D2 else "FALLA"))
print("   D3  t_boost < t_free (solapamiento)                     : %s"
      % ("CUMPLE" if D3 else "FALLA"))
print("   D4  rango de q reducido a [1/2, p_delta]                : %s (p_delta=%.3f a delta=0.025)"
      % ("CUMPLE" if D4 else "FALLA", pd_tab[2]["p_delta"]))
RES["veredicto"] = dict(D1=bool(D1), D2=bool(D2), D3=bool(D3), D4=bool(D4))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "resultados_funsearch", "conjunta_centrada.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(RES, f, indent=1, ensure_ascii=False)
print("\n   -> " + out)
