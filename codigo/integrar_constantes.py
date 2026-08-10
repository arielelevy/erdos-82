# -*- coding: utf-8 -*-
"""
INTEGRACION FINAL DE CONSTANTES DE LA CADENA (RAM).

Resuelve numericamente el sistema de desigualdades simultaneas de todas las piezas:
clausura (c*, x*, nu), telescopio (K, nu'), layer-cake (gamma, r, w3, P0, C_r),
dicotomia GNNW (K(p), C_boost vs C_cake), (TD)/C1-E (B_spec), RES (gamma_FK, K_FK).

CRITERIOS PREFIJADOS (escritos antes de correr):
  S1  existe asignacion simultanea con delta* > 0.0192 (vara GNNW)      -> SI/NO
  S2  el telescopio cierra con K = 1.5 en TODA la ventana delta         -> SI/NO
      (K = 1.5 < 2/(1-nu') con nu' = nu = 1 - c/c*, el caso conservador)
  S3  margen de la conjunta >= 0.005 en delta (o sea delta* >= 0.0242)  -> SI/NO
  S4  presupuesto de casi-regularidad eps_reg > 0 no vacio              -> SI/NO
Salida: resultados_funsearch/integracion_constantes.json
"""
import math, json, os


# ---------------------------------------------------------------- K(p) de GNNW
# (copia verbatim de K_p_gnnw.py, con el fix lambda>1 -> lambda*G(1/lambda))
def G(l):
    return (-0.25 * l + 0.03 * l * l + 0.08 * l ** 3) * math.exp(-l)

def h(l):
    expo = G(l) if l <= 1 else l * G(1.0 / l)
    return math.exp(-expo) * l ** l / (1 + l) ** (1 + l)

LAMS = [0.02 * i for i in range(1, 500)]

def ymax(x):
    """min_l (h(l)/x)^{1/l}, calculado en logaritmos y clampeado a 1 (y <= 1)."""
    if x <= 1e-300:
        return 1.0
    lb = 0.0                                  # log de la mejor cota (<= 0)
    for l in LAMS:
        v = (math.log(h(l)) - math.log(x)) / l
        if v < lb:
            lb = v
    return math.exp(lb)

def _K_raw(p):
    """Exponente de hom (en unidades de log2 m) que el Lema 11 entrega a un
    candidato (X,Y) con densidad garantizada >= p y |X||Y| = m^2."""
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

# tabla precomputada + interpolacion lineal (K(p) es suave y creciente)
_PGRID = [0.5 + 0.002 * i for i in range(0, 251)]        # 0.500 .. 1.000
_KGRID = None
_KCACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "resultados_funsearch", "K_p_grid.json")
def _build():
    global _KGRID
    if os.path.exists(_KCACHE_FILE):
        with open(_KCACHE_FILE, encoding="utf-8") as f:
            _KGRID = json.load(f)
        if len(_KGRID) == len(_PGRID):
            return
    _KGRID = [_K_raw(min(p, 0.9999)) for p in _PGRID]
    with open(_KCACHE_FILE, "w", encoding="utf-8") as f:
        json.dump(_KGRID, f)
def K(p):
    if _KGRID is None:
        _build()
    if p <= _PGRID[0]:
        return _KGRID[0]
    if p >= _PGRID[-1]:
        return _KGRID[-1]
    i = int((p - 0.5) / 0.002)
    i = min(i, len(_PGRID) - 2)
    w = (p - _PGRID[i]) / 0.002
    return _KGRID[i] * (1 - w) + _KGRID[i + 1] * w

VARA = 1 / math.log2(3.7992) - 0.5          # 0.019213... (GNNW 2024, B = 3.8)

# ------------------------------------------------- las dos curvas de la conjunta
def C_cake(t, c, gamma, lratio):
    """Rareza que el layer-cake EXIGE a la capa de sesgo t (Hcola_layercake 3bis).
    C_cake(t) = c*(1 - (l/y)*log2(1/t)) + 4*gamma ; <= 0 == capa libre."""
    return c * (1.0 - lratio * math.log2(1.0 / t)) + 4.0 * gamma

def C_boost(t, delta, eps_reg=0.0):
    """Rareza que el pivote + Lema 11 TOLERA en la capa t.
    masa > m^-C -> |B||Z| >= m^{2-C}/2 -> hom >= (1-C/2)K(p)log2 m >= (1/2+delta)log2 m.
    La casi-regularidad eps_reg erosiona la densidad garantizada: p = 1/2 + t/2 - eps_reg."""
    p = 0.5 + t / 2.0 - eps_reg
    if p <= 0.5:
        return -9.9
    k = K(p)
    return 2.0 * (k - 0.5 - delta) / k

def cubre(delta, gamma, lratio, eps_reg=0.0, ngrid=4000):
    """True sii para toda capa t: C_cake(t) <= 0 (libre) o C_boost(t) >= C_cake(t)."""
    c = 0.5 + delta
    for i in range(1, ngrid):
        t = i / float(ngrid)
        cc = C_cake(t, c, gamma, lratio)
        if cc <= 0.0:
            continue
        if C_boost(t, delta, eps_reg) < cc:
            return False
    return True

def delta_star(gamma, lratio, eps_reg=0.0, lo=0.0, hi=0.20):
    """Mayor delta que cumple la cobertura (biseccion; la cobertura es monotona
    decreciente en delta: C_boost baja y C_cake sube con c = 1/2+delta)."""
    if not cubre(lo, gamma, lratio, eps_reg):
        return 0.0
    for _ in range(60):
        mid = (lo + hi) / 2.0
        if cubre(mid, gamma, lratio, eps_reg):
            lo = mid
        else:
            hi = mid
    return lo

def binding_t(delta, gamma, lratio, eps_reg=0.0, ngrid=4000):
    c = 0.5 + delta
    best, bt = 1e9, None
    for i in range(1, ngrid):
        t = i / float(ngrid)
        cc = C_cake(t, c, gamma, lratio)
        if cc <= 0.0:
            continue
        s = C_boost(t, delta, eps_reg) - cc
        if s < best:
            best, bt = s, t
    return bt, best

# ------------------------------------------------------------------ RESULTADOS
res = {}

print("=" * 78)
print("BLOQUE 0 -- K(p) recomputada (control contra perfil_capas 5)")
print("=" * 78)
tabla = {}
for p in (0.50, 0.55, 0.567, 0.60, 0.625, 0.65, 0.70, 0.80, 0.90):
    tabla["%.3f" % p] = round(K(p), 4)
    print("  p=%.3f   K(p)=%.4f" % (p, K(p)))
print("  vara GNNW (delta minimo publicable) = %.5f" % VARA)
res["K_tabla"] = tabla
res["vara"] = VARA

print()
print("=" * 78)
print("BLOQUE 1 -- LA CONJUNTA (w,t): delta* por (gamma, l/y)")
print("=" * 78)
conj = []
for lratio in (0.5, 0.75, 1.0):
    for gamma in (0.0005, 0.005, 0.01, 0.02, 0.05):
        d = delta_star(gamma, lratio)
        bt, slack = binding_t(d, gamma, lratio)
        ok = d > VARA
        conj.append(dict(lratio=lratio, gamma=gamma, delta_star=round(d, 5),
                         binding_t=bt, supera_vara=ok))
        print("  l/y=%.2f  gamma=%.4f  ->  delta* = %.4f   (binding t = %.3f)  %s"
              % (lratio, gamma, d, bt if bt else -1, "OK" if ok else "<-- BAJO LA VARA"))
res["conjunta"] = conj

# el escenario declarado en perfil_capas 5
D_STAR_LO = delta_star(0.01, 0.5)
D_STAR_HI = delta_star(0.005, 0.5)
res["delta_star_declarado"] = dict(gamma_0p01=round(D_STAR_LO, 5),
                                   gamma_0p005=round(D_STAR_HI, 5))

print()
print("=" * 78)
print("BLOQUE 2 -- PRESUPUESTO DE CASI-REGULARIDAD eps_reg (nuevo: nadie lo acoto)")
print("=" * 78)
print("  la identidad acuerdo = 2|N(v) cap Z| pierde eps_reg de densidad garantizada")
eps_tab = []
for gamma in (0.005, 0.01):
    lo, hi = 0.0, 0.15
    for _ in range(40):
        mid = (lo + hi) / 2
        if delta_star(gamma, 0.5, eps_reg=mid) > VARA:
            lo = mid
        else:
            hi = mid
    eps_tab.append(dict(gamma=gamma, eps_reg_max=round(lo, 5)))
    print("  gamma=%.3f  ->  eps_reg admisible  <=  %.4f   (para delta* > vara)" % (gamma, lo))
res["eps_reg"] = eps_tab

print()
print("=" * 78)
print("BLOQUE 3 -- TELESCOPIO: K = 1.5 contra 2/(1-nu') en toda la ventana")
print("=" * 78)
CSTAR_MAX = 1 / math.log2(3)          # 0.630930
K_DECL = 1.5
tel = []
print("  c* < 1/log2(3) = %.6f ; nu = 1 - c/c* ; conservador nu' = nu" % CSTAR_MAX)
print("  delta    c       c*      nu      K_max=2c*/c   K=1.5?  margen   exp. sobrante")
for delta in (0.0192, 0.020, 0.022, 0.025, 0.028, 0.030, 0.035):
    c = 0.5 + delta
    for cstar in (0.60, 0.62, CSTAR_MAX - 1e-6):
        nu = 1 - c / cstar
        Kmax = 2 * cstar / c
        margen = Kmax / K_DECL
        # exponente de margen del telescopio, en unidades de y:
        # masa inicial m^y ; perdida m^{-(1-nu')*K*y/2} ; sobrante:
        sobra = 1 - (1 - nu) * K_DECL / 2
        tel.append(dict(delta=delta, c=round(c, 4), cstar=round(cstar, 5),
                        nu=round(nu, 4), Kmax=round(Kmax, 4),
                        ok=K_DECL < Kmax, margen=round(margen, 3),
                        exp_sobrante_en_y=round(sobra, 4)))
        print("  %.4f  %.4f  %.4f  %.4f  %.4f       %s    %.2fx   %.3f*y"
              % (delta, c, cstar, nu, Kmax, "SI" if K_DECL < Kmax else "NO",
                 margen, sobra))
res["telescopio"] = tel

# el peor caso de todo el sistema
peor = min(tel, key=lambda r: r["Kmax"])
res["telescopio_peor_caso"] = peor

print()
print("=" * 78)
print("BLOQUE 4 -- CONSTANTES DEL LAYER-CAKE Y n0 IMPLICADO")
print("=" * 78)
lc = []
for gamma in (0.125, 0.0625, 0.01, 0.005):
    c = 0.5 + max(D_STAR_LO, VARA)
    # w3 = ceil(2c/gamma): asi gamma*w3 - c >= c y ese termino NO es el binding
    w3 = math.ceil(2 * c / gamma)
    # el perfil graduado (3bis) deja exactamente 4*gamma de holgura => delta_cake = 4g
    dcake = 4 * gamma
    L = 10.0
    for _ in range(20000):                  # punto fijo: L = log2 m
        L = max(L, (w3 / dcake) * math.log2(max(L, 2.0)))
    lc.append(dict(gamma=gamma, w3=w3, delta_cake=dcake, log2_m0=round(L, 1)))
    print("  gamma=%.4f -> w3 = %3d ; delta_cake = 4g = %.3f ; polylog vencida en log2 m ~ %.0f"
          % (gamma, w3, dcake, L))
res["layercake"] = lc

# RES / Frieze-Kannan
print()
# t_boost corregido: primer t con K(1/2+t/2) >= 1/2 + delta*
T_BOOST = next(i / 4000.0 for i in range(1, 4000)
               if K(0.5 + (i / 4000.0) / 2) >= 0.5 + D_STAR_LO)
print("  RES (Frieze-Kannan): masa F=Theta(1) a escala t < t_boost = %.4f" % T_BOOST)
print("  (ATENCION: calco_GNNW dice 0.134 con la tabla K(p) previa al fix lambda>1)")
for F, t, CFK in ((1.0, T_BOOST, 1.0), (0.5, T_BOOST, 1.0), (1.0, 0.134, 1.0)):
    gfk = F * t * t / CFK
    bits = 1.0 / gfk ** 2
    print("    F=%.2f t=%.3f -> gamma_FK < %.5f  =>  log2 K_FK = O(1/g^2) ~ %.0f bits"
          % (F, t, gfk, bits))
res["RES"] = dict(t_boost=T_BOOST, gamma_FK_max=round(T_BOOST ** 2, 5),
                  log2_K_FK_orden=round(1 / (T_BOOST ** 2) ** 2, 0))

print()
print("=" * 78)
print("BLOQUE 5 -- VEREDICTO DE COMPATIBILIDAD SIMULTANEA")
print("=" * 78)
S1 = D_STAR_LO > VARA
S2 = all(r["ok"] for r in tel)
S3 = D_STAR_LO >= VARA + 0.005
epsmax = eps_tab[1]["eps_reg_max"]      # gamma = 0.01
S4 = epsmax > 0
print("  S1 (existe asignacion con delta* > vara)   : %s   (delta* = %.4f vs %.4f)"
      % ("CUMPLE" if S1 else "FALLA", D_STAR_LO, VARA))
print("  S2 (telescopio K=1.5 en toda la ventana)   : %s   (peor K_max = %.3f)"
      % ("CUMPLE" if S2 else "FALLA", peor["Kmax"]))
print("  S3 (margen en delta >= 0.005)              : %s   (margen = %.4f)"
      % ("CUMPLE" if S3 else "FALLA", D_STAR_LO - VARA))
print("  S4 (presupuesto eps_reg no vacio)          : %s   (eps_reg <= %.4f)"
      % ("CUMPLE" if S4 else "FALLA", epsmax))
res["veredicto"] = dict(S1=S1, S2=S2, S3=S3, S4=S4,
                        delta_star=round(D_STAR_LO, 5),
                        delta_star_gamma_0p005=round(D_STAR_HI, 5),
                        margen_sobre_vara=round(D_STAR_LO - VARA, 5))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "resultados_funsearch", "integracion_constantes.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=1, ensure_ascii=False)
print()
print("  -> " + out)
