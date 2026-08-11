# -*- coding: utf-8 -*-
"""SIGMA^{1/k} COMPLETA (todos los pesos w) SOBRE la curva operativa k = 0.52*log2(m) - 3.

QUE FALTA MEDIR, Y POR QUE. La cadena de (TD) no consume Lambda_1 sino
    Lambda_w = Ccal_w / Ccal_w^{tri} ,   SIGMA = sum_{w=0}^{k} C(k,w) sqrt(Lambda_w) ,
    cierre  <==>  SIGMA^{1/k} <= 2^{1-delta/c} = 1.94739       (TD_cierre 3.1)
y el perfil en w NUNCA se midio sobre la curva. Los valores que circulan
(SIGMA^{1/k} = 1.678-1.787, estado 3) son a m <= 40, o sea con el core ocupando 15-20%
del host: FUERA de la curva operativa. Todo lo que si esta medido sobre la curva
(TD_lambda_deriva 5bis/5ter) es Lambda_1 = E[s^2], UN solo peso.

Y hoy (TD_leyk 3-4) se probo que las tres escalas son:
    sum_w C(k,w)|media_w|  <= 2^{k-L} ~ 2^{k/2}   [Lema TD-Sigma, PROBADO: el objeto firmado]
    sum_w C(k,w)  RMS_w     =  SIGMA  <= 1.947^k   [lo que la cadena pide]
    sum_w C(k,w)  1         =  2^k                 [el trivial]
o sea la cadena pelea en el 2.7% que separa 1.947 de 2, despues de tirar un factor
sqrt(2) por unidad de k en el Cauchy-Schwarz sobre J0. TODA la discriminacion entre host
sano y estructurado vive en el cociente RMS/media, que es exactamente lo que este script
mide -- y lo mide LIMPIO: RMS contra media DENTRO de cada plantilla, sin el defecto de
TD_leyk 4 (el valor absoluto afuera del promedio sobre plantillas, que recoge tambien la
cancelacion ENTRE plantillas y sobreestima la falta de planitud por un factor 1.10-5.19).

COMO SE HACE ALCANZABLE (las dos tecnicas de TD_lambda_deriva 5bis, mas una tercera):
 (a) HOST PEREZOSO POR HASH (verificar_TD_curva.Host): m = 2^20 cuesta lo mismo que m=40.
 (b) MUESTREO de cores: desaparece el C(m-4,k-1) que topaba m ~ 40.
 (c) NUEVO: J0 tambien se MUESTREA, y el muestreo de cores es UNIFORME DENTRO DEL
     ESTRATO z* (se eligen exactamente z*-w_in vertices de D' y k-z*-w_out de su
     complemento). La observacion que lo hace posible:
         r_J = |Chat_J| / Ctri_J = |E_F[c_J(F)]| / E_F[|c_J(F)|]
     -- el numero de cores que contienen a J0 se CANCELA en el cociente, asi que r_J es
     un cociente de dos promedios sobre la MISMA muestra de cores. Y
         Lambda_w = sum_{J0,tau} Chat^2 / sum_{J0,tau} Ctri^2
                  = E_{J0,tau}[ n(J0)^2 mu^2 ] / E_{J0,tau}[ n(J0)^2 nu^2 ]
     con n(J0) = #cores del estrato que contienen a J0 = C(D-w_in, z*-w_in)*
     C(E-w_out, k-z*-w_out), EXACTO en forma cerrada (se usa en log via lgamma).

CONVENCION (identica a verificar_TD_cierre.py / verificar_TD_curva.py):
    U0 = V\\{a,b,c};  D' = (N(a) xor N(c))\\{a,b,c};  x = |D'|/|U0|;  P = F u {a,b}
    c_J(F) = 2^{-(k+2)} sum_{pi in Pi(F)} (-1)^{<J,pi>},  J = (J0 subset F, tau en {a,b})
    Chat_J = sum_{F sup J0} c_J(F) ;  Ctri_J = sum_{F sup J0} |c_J(F)|
El factor 2^{-(k+2)} se cancela en todo cociente: se trabaja con el entero
    s_tau(F) = sum_{pi} (-1)^{<J,pi>}  en {0,+-1,+-2}   (|Pi| <= 2, Lema Pi).
Se reportan DOS lecturas, porque no son el mismo objeto:
    ESTRICTA  nu = E[|s_tau|], los 4 tau   <- la de la cadena (triangular POR CORE,
                                              TD_cierre) y la PRIMARIA de este script
    CURVA     nu' = E[|Pi(F)|], solo tau=0 <- el protocolo de verificar_TD_curva.py
                                              (den = sum_F n_F), extendido a todo w
A tau fijo nu' >= nu siempre, o sea el r del protocolo viejo es una COTA INFERIOR del
estricto: en el eslabon w=1 el protocolo viejo era optimista. Las dos SIGMA agregadas no
son comparables termino a termino (la estricta promedia 4 tau, la curva 1): la CURVA
esta para continuidad con lo ya publicado y para G3, no para decidir.

DOS ESTIMADORES DE mu^2, como pide el protocolo del proyecto:
  (i)  CON PISO RESTADO: mu^2_est = mu_hat^2 - Var_hat(s)/n_comp  (el piso explicito).
  (ii) SIN PISO: la muestra de cores se parte en dos mitades alternadas y se usa el
       PRODUCTO CON SIGNO mu_A*mu_B, insesgado para mu^2 sin ningun supuesto sobre la
       varianza (la tecnica validada en verificar_TD_cruzado.py, ratio 1.00 en 3 hosts).
El primario para el punto es (i); el primario para las barras y para SIGMA_hi es (ii).

=====================================================================================
CRITERIO FIJADO ANTES DE MEDIR (2026-08-11). Cada barra, con su justificacion.
=====================================================================================
IDENTIDADES Y CONTROLES INTERNOS (tolerancia CERO: son teoremas, no mediciones)

 G0  EQUIVALENCIA DEL NUCLEO. perfiles_core (la version con J0 precomputado) devuelve
     EXACTAMENTE el mismo conjunto de perfiles que perfiles_local de verificar_TD_curva.py
     sobre el mismo F. 0 fallas en >= 2000 cores. Barra 0 porque toda la medicion
     reproduce el pipeline existente (Lema Pi): una divergencia silenciosa cambiaria
     todo lo medido y no se veria en ningun numero agregado.

 G1  LAMBDA EN [0,1]. |Chat_J| <= Ctri_J es la desigualdad triangular => Lambda_w <= 1
     es TEOREMA. Barra: ninguna celda con Lambda_cruzado > 1 + 3*SE (el estimador sin
     piso puede pasarse por ruido, el teorema no). Y Lambda_k = 1 EXACTO (con w = k hay
     un solo core que contiene a J0 = F, luego |Chat| = Ctri): se fija analiticamente,
     no se muestrea, y sirve de ancla.

 G2  IDENTIDAD DE KRAWTCHOUK (Lema TD-Sigma, TD_leyk 3). Para cada core admisible y cada
     perfil pi con L = sum pi_u:
         sum_{|J0|=w} (-1)^{<J0,pi>}  =  [t^w] (1+t)^{k-L} (1-t)^L  =  kraw(w,L,k)
     verificado por FUERZA BRUTA sobre los 2^k <= 128 subconjuntos, en enteros.
     0 fallas. Y, cuando k >= 2L, sum_w |kraw(w,L,k)| <= 2^{k-L} (la cota del lema).
     Barra 0: es aritmetica exacta.

 G3  CONSISTENCIA CON LO YA MEDIDO. Lambda_1 en la variante CURVA (denominador
     sum_F n_F) contra E[s^2] corregido de TD_curva2_gnp.log sobre la curva
     (0.0942, 0.0323, 0.0285, 0.0321, 0.0171 en k=3..7): factor <= 2.0 en las 5 celdas.
     Por que 2.0 y no 1.2: el protocolo viejo fija u0 y promedia sobre plantillas; este
     muestrea J0 uniforme, pesa por n(J0)^2 y agrega los 4 tau. Son estimadores de la
     misma cantidad por rutas distintas; exigir 20% seria la octava barra mal calibrada
     del proyecto. Exigir nada dejaria pasar un bug de indices. 2.0 es el punto medio
     defendible. (La variante ESTRICTA no entra en G3: es mayor por construccion.)

LA MEDICION (lo que se quiere saber)

 S1  SIGMA^{1/k} <= VARA = 1.94739, mediana sobre plantillas, en las 5 celdas de la
     curva (m = 2^12..2^20 <-> k = 3..7), en gnp y en spread.
     La barra NO es elegida: 1.94739 = 2^{1-delta/c} con c = 0.52, delta = 0.02 sale de
     la cadena (TD_cierre 3.1). Es LA condicion de cierre.
     VEREDICTO EN TRES ESTADOS, para no producir el octavo falso negativo del proyecto:
     el SIGMA de S1 reemplaza por el trivial sqrt(Lambda)=1 toda celda que falle S7, asi
     que si S1 se pasa de la vara se mira SIGMA_pt (estimador puntual en todo w, sin
     reemplazo): SIGMA_pt <= VARA => NO RESUELTO (falta presupuesto, no violacion);
     SIGMA_pt > VARA => FALLA de verdad.

 S2  RESOLUCION (anti-falso-POSITIVO). SIGMA_hi^{1/k} <= VARA, con
     SIGMA_hi = sum_w C(k,w) * min(1, sqrt(Lambda_w^cruzado) + 2*SE_w),
     SE_w = jackknife sobre J0. Si S1 CUMPLE y S2 no, el veredicto es NO RESUELTO, no
     "cumple": la medicion no tiene resolucion para distinguir 1.85 de 1.95.
     Por que el min(1,.): sqrt(Lambda) <= 1 es teorema (G1), asi que la cota superior
     nunca debe usar mas que el trivial. Por que 2*SE y no 1: 95% por celda, y las
     celdas con w chico son las ruidosas y pesan poco (C(k,0)+C(k,1) = 1+k contra 2^k,
     o sea 6% en k=7): aun poniendo el trivial en esas dos, SIGMA_hi sube <= 6%.

 S3  TENDENCIA EN k, contra el modelo w=1. Pendiente de SIGMA^{1/k} en k sobre la curva
     MENOS pendiente de (1 + rho_typ) con rho_typ = Lambda_1^{1/(2(k-1))}:
         pend(SIGMA^{1/k}) - pend(1+rho_typ)  <=  +0.015 por unidad de k.
     Por que asi y no "pendiente <= +0.02": la deriva +0.034..+0.055 YA esta medida y ya
     esta declarada FALLA (S1 de TD_lambda_deriva). Repetirla no informa. Lo que no se
     sabe es si el PERFIL COMPLETO en w deriva MAS RAPIDO que la foto de w=1; si asi
     fuera, toda la lectura de 5bis/5ter subestima. 0.015 = un tercio de la deriva
     medida (+0.046), o sea se dispara solo si el efecto de w es comparable al ya visto.

 S4  LA VENTANA DEL 2.7% (Lema TD-Sigma, TD_leyk 4). El objeto firmado esta en
     2^{1-L/k} (medido 1.32-1.40, con L = E[alpha]+1-E[p_b]) y la vara en 1.947:
         SIGMA^{1/k} / 2^{1-L/k}  <=  VARA / sqrt(2)  =  1.37701 .
     La barra es DERIVADA (TD_leyk 4: "la vara tolera hasta 1.947/1.414 = 1.377"), no
     elegida. Es el cociente RMS/media por unidad de k, la cantidad de la que se dijo
     "margen 3-8%, no 4-6x". Este script es el que la mide como corresponde.

 S5  COCIENTE LIMPIO RMS/MEDIA POR PLANTILLA (el defecto de TD_leyk 4, reparado).
     Dentro de CADA plantilla, con el peso natural W = n(J0)^2 nu^2:
         rms_w = sqrt(Lambda_w) ,  med_w = |sum W*(mu/nu)| / sum W  (media FIRMADA)
         Q(t)  = sum_w C(k,w) rms_w / sum_w C(k,w) |med_w|      >= 1 por Cauchy-Schwarz
     Criterios: (a) Q(t) >= 1 en toda plantilla (0 fallas: es Cauchy-Schwarz);
     (b) mediana de Q(t)^{1/k} <= 1.37701 (misma vara derivada de S4, medida limpia);
     (c) FACTOR DE CONTAMINACION = version-con-|.|-DESPUES-de-promediar-sobre-plantillas
     dividido la limpia. Por triangular |mean_t med_w| <= mean_t|med_w| el factor es
     >= 1 SIEMPRE: eso es control aritmetico (tolerancia 0). Su TAMANO no lleva barra --
     es la cuantificacion del artefacto de TD_leyk 4 (que ahi dio 1.10 -> 5.19).

 S6  CONTROL POSITIVO, OBLIGATORIO. twin (blow-up de ncl = 8 clases, el control del
     proyecto) debe dar SIGMA^{1/k} MAYOR que gnp en >= 4 de las 5 celdas, con margen
     >= 0.10. Justificacion de 0.10: en rho_typ el margen twin-gnp medido sobre la curva
     es 0.21-0.31 (TD_lambda_deriva 5ter) y SIGMA^{1/k} ~ 1 + rho_typ, asi que 0.10 es
     la MITAD del margen mas chico ya medido: se dispara solo si el perfil completo en w
     DILUYE la discriminacion. *** SI S6 FALLA, LA MEDICION NO VALE *** y ningun otro
     criterio se reporta como cumplido: querria decir que SIGMA no ve lo que rho_typ ve.

 S7  PISO. En toda celda que entra en S1: (a) senal >= 3x piso, o sea
     mu_hat^2 >= 3*Var_hat/n_comp en la mediana sobre J0; y (b) los dos estimadores
     coinciden: |Lambda_piso - Lambda_cruzado| <= max(0.5*Lambda_cruzado, 3*SE).
     Por que 0.5 y no 0.2: verificar_TD_cruzado obtuvo ratio 1.00 con J0 FIJO; aca hay
     una capa mas de variabilidad (el muestreo de J0) que el estimador cruzado tampoco
     ve, asi que 20% seria una barra prestada de otro diseno. Celda que falla S7 se
     marca NO RESUELTA y entra en SIGMA con el trivial sqrt(Lambda)=1 (conservador).

=====================================================================================
Uso:
    python3.13 verificar_TD_sigma_curva.py [gnp|spread|twin] [--humo|--rapido|--vm]
      --humo    prueba de humo de segundos (k=3, m=2^12, 2 plantillas). No mide nada.
      --rapido  presupuesto /4 (una noche local).
      (default) presupuesto nominal.
      --vm      presupuesto x8 (VM 80 cores, una celda por core).
      --celda=N corre SOLO m = 2^N (N en 12,14,16,18,20). Las 15 celdas (3 hosts x 5 m)
                son independientes: se despachan como 15 procesos y el reloj de pared
                es el de la celda k=7, que es la que domina.
    Salida: resultados_funsearch/TD_sigma_curva_{host}[_{modo}][_m{N}].json
"""
import json
import math
import os
import random
import sys
import time
from math import comb, lgamma

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from verificar_TD_curva import Host, plantilla, perfiles_local   # noqa: E402

C_PAR, DELTA = 0.52, 0.02
VARA = 2.0 ** (1.0 - DELTA / C_PAR)          # 1.94739  (S1, S2)
VARA_Q = VARA / math.sqrt(2.0)               # 1.37701  (S4, S5b)
# E[s^2] corregido, gnp SOBRE LA CURVA (resultados_funsearch/TD_curva2_gnp.log) -> G3
REF_S2_GNP = {3: 0.0942, 4: 0.0323, 5: 0.0285, 6: 0.0321, 7: 0.0171}
# los otros dos hosts, para eyeballing (no llevan criterio; ver docstring de G3):
#   spread : 0.0965 0.0927 0.0689 0.0630 0.0568
#   twin   : 0.3581 0.4515 0.3502 0.4702 0.3676


# --------------------------------------------------------------------------- utilidades
def lcomb(n, r):
    """log C(n,r) por lgamma; None si no existe. n puede ser float (m ~ 2^20)."""
    if r < 0 or r > n:
        return None
    return lgamma(n + 1.0) - lgamma(r + 1.0) - lgamma(n - r + 1.0)


def kraw(w, L, k):
    """[t^w] (1+t)^{k-L} (1-t)^L  = sum_i (-1)^i C(L,i) C(k-L, w-i).  Entero exacto."""
    return sum((-1) ** i * comb(L, i) * comb(k - L, w - i)
               for i in range(0, min(w, L) + 1) if 0 <= w - i <= k - L)


def mediana(v):
    v = sorted(z for z in v if z is not None)
    return v[len(v) // 2] if v else None


def jack_ratio(xs, ys):
    """Estimador de razon sum(x)/sum(y) y su SE por jackknife delete-one sobre J0."""
    n = len(xs)
    X, Y = sum(xs), sum(ys)
    if Y <= 0:
        return None, None
    th = X / Y
    if n < 3:
        return th, None
    reps = []
    for i in range(n):
        Yi = Y - ys[i]
        if Yi > 0:
            reps.append((X - xs[i]) / Yi)
    if len(reps) < 3:
        return th, None
    mb = sum(reps) / len(reps)
    var = (len(reps) - 1) / len(reps) * sum((t - mb) ** 2 for t in reps)
    return th, math.sqrt(max(var, 0.0))


def pend(ks, ys):
    n = len(ks)
    if n < 3:
        return float("nan")
    mk = sum(ks) / n
    my = sum(ys) / n
    sxx = sum((k - mk) ** 2 for k in ks)
    return (sum((k - mk) * (y - my) for k, y in zip(ks, ys)) / sxx) if sxx else 0.0


# --------------------------------------------------------------------------- nucleo
def perfiles_core(H, J0, degJ, ua0, ub0, R, a, b):
    """Perfiles admisibles de F = J0 ++ R (Lema Pi), con la parte J0 precomputada.

    Devuelve [(pis, pa, pb, alpha), ...] con pis en el ORDEN J0 primero: el caracter
    sobre J0 es la paridad de pis[:w]. Equivale a perfiles_local(H, J0+R, a, b) -> G0.
    """
    w = len(J0)
    nr = len(R)
    kk = w + nr
    deg = list(degJ) + [0] * nr
    for i in range(nr):
        Ri = R[i]
        for j in range(i + 1, nr):
            if H.adj(Ri, R[j]):
                deg[w + i] += 1
                deg[w + j] += 1
    for i in range(w):
        Ji = J0[i]
        for j in range(nr):
            if H.adj(Ji, R[j]):
                deg[i] += 1
                deg[w + j] += 1
    ua = ua0 + [H.adj(u, a) for u in R]
    ub = ub0 + [H.adj(u, b) for u in R]
    alpha = sum(ua)
    beta = sum(ub)
    out = []
    for pa in (0, 1):
        for pb in (0, 1):
            q = alpha + pa
            if beta + pb != q:
                continue
            pis = []
            ok = True
            for i in range(kk):
                t = q + 1 - (deg[i] + ua[i] + ub[i])
                if t not in (0, 1):
                    ok = False
                    break
                pis.append(t)
            if not ok or sum(pis) + pa + pb != q + 1:
                continue
            out.append((pis, pa, pb, alpha))
    return out


def estima_x(H, a, b, c, rng, n=4000):
    """x = |D'|/|U0| con D' = N(a) xor N(c). Muestreo: |U0| ~ 2^20 no se enumera."""
    d = 0
    tot = 0
    for _ in range(n):
        u = rng.randrange(H.m)
        if u in (a, b, c):
            continue
        tot += 1
        if H.adj(a, u) != H.adj(c, u):
            d += 1
    return (d / tot) if tot else 0.0


def muestrea_J0(H, a, b, c, k, z, J0, rng, n_comp, max_draws, chk):
    """Muestra cores F = J0 ++ R UNIFORMES DENTRO DEL ESTRATO z (|F n D'| = z).

    Acumula, para los 4 tau y en dos mitades alternadas A/B:
      S[tau] = sum s_tau(F) ,  T[tau] = sum |s_tau(F)| ,  Q[tau] = sum s_tau(F)^2
      Tp     = sum |Pi(F)|                       (denominador variante CURVA)
    Devuelve None si no alcanza a juntar cores.
    """
    w = len(J0)
    degJ = [0] * w
    for i in range(w):
        for j in range(i + 1, w):
            if H.adj(J0[i], J0[j]):
                degJ[i] += 1
                degJ[j] += 1
    ua0 = [H.adj(u, a) for u in J0]
    ub0 = [H.adj(u, b) for u in J0]
    w_in = sum(1 for u in J0 if H.adj(a, u) != H.adj(c, u))
    need_in = z - w_in
    need_out = (k - z) - (w - w_in)
    if need_in < 0 or need_out < 0:
        return None                      # n(J0) = 0 en este estrato: aporta 0 y 0
    prohib = set(J0) | {a, b, c}
    m = H.m

    SA = [0] * 4
    SB = [0] * 4
    T = [0] * 4
    Q = [0] * 4
    TpA = TpB = 0
    nA = nB = 0
    ncomp = 0
    ndraw = 0
    s_alpha = s_pb = s_npi = 0
    while ncomp < n_comp and ndraw < max_draws:
        ndraw += 1
        R = []
        ok = True
        for lado, need in ((1, need_in), (0, need_out)):
            t = 0
            tries = 0
            while t < need:
                tries += 1
                if tries > 500:
                    ok = False
                    break
                v = rng.randrange(m)
                if v in prohib or v in R:
                    continue
                if (1 if H.adj(a, v) != H.adj(c, v) else 0) == lado:
                    R.append(v)
                    t += 1
            if not ok:
                break
        if not ok:
            continue
        Pi = perfiles_core(H, J0, degJ, ua0, ub0, R, a, b)
        if chk is not None and chk[0] < chk[1]:
            _control_G0_G2(H, J0, R, a, b, k, Pi, chk)
        if not Pi:
            continue
        ncomp += 1
        s = [0, 0, 0, 0]
        for (pis, pa, pb, alpha) in Pi:
            par = 0
            for i in range(w):
                par ^= pis[i]
            s_alpha += alpha
            s_pb += pb
            s_npi += 1
            for tau in range(4):
                bit = par ^ ((tau & 1) & pa) ^ (((tau >> 1) & 1) & pb)
                s[tau] += -1 if bit else 1
        npi = len(Pi)
        if ncomp & 1:
            nA += 1
            TpA += npi
            for tau in range(4):
                SA[tau] += s[tau]
        else:
            nB += 1
            TpB += npi
            for tau in range(4):
                SB[tau] += s[tau]
        for tau in range(4):
            T[tau] += abs(s[tau])
            Q[tau] += s[tau] * s[tau]
    if nA < 2 or nB < 2:
        return None
    return {"SA": SA, "SB": SB, "T": T, "Q": Q, "TpA": TpA, "TpB": TpB,
            "nA": nA, "nB": nB, "ncomp": ncomp, "ndraw": ndraw, "w_in": w_in,
            "s_alpha": s_alpha, "s_pb": s_pb, "s_npi": s_npi}


def _control_G0_G2(H, J0, R, a, b, k, Pi, chk):
    """G0 (nucleo equivalente) y G2 (identidad de Krawtchouk), tolerancia CERO."""
    chk[0] += 1
    F = list(J0) + list(R)
    Pl = perfiles_local(H, F, a, b)
    A = sorted((tuple(p[0]), p[1], p[2]) for p in Pi)
    B = sorted((tuple(p[0]), p[1], p[2]) for p in Pl)
    if A != B:
        chk[2] += 1                                  # falla G0
    for (pis, pa, pb, alpha) in Pi:
        L = sum(pis)
        acc = [0] * (k + 1)
        for sub in range(1 << k):
            par = 0
            ww = 0
            for i in range(k):
                if (sub >> i) & 1:
                    ww += 1
                    par ^= pis[i]
            acc[ww] += -1 if par else 1
        for ww in range(k + 1):
            if acc[ww] != kraw(ww, L, k):
                chk[3] += 1                          # falla G2 (identidad)
        if k >= 2 * L:
            if sum(abs(kraw(ww, L, k)) for ww in range(k + 1)) > 2 ** (k - L):
                chk[4] += 1                          # falla G2 (cota 2^{k-L})
        chk[5] += 1


# --------------------------------------------------------------------------- plantilla
def analiza_plantilla(H, a, b, c, k, rng, cfg, chk):
    """Lambda_w para w = 0..k, SIGMA (3 variantes), L, y el cociente limpio RMS/media."""
    m = H.m
    x = estima_x(H, a, b, c, rng, cfg["nx"])
    if x < 0.05 or x > 0.95:
        return None                     # D' degenerado: el muestreo por rechazo no corre
    z = min(max(int(round(x * k)), 0), k)
    U0 = m - 3.0
    D = x * U0
    Ecomp = U0 - D

    # TOPE DE DRAWS POR J0, escalado en k. La fraccion compatible cae ~4.8x por unidad
    # de k (0.163 medida a k=3), asi que un tope CONSTANTE es 8000x el costo esperado a
    # k=3 y una sola J0 de estrato estructuralmente incompatible cuelga la celda (visto
    # en twin). Con mult x el costo esperado, el peor caso queda acotado y una J0 que no
    # llega a ncomp devuelve igual sus cores (el estimador cruzado es insesgado con
    # cualquier n); si quedan < 4, se descarta y se cuenta en 'topes'.
    maxdraw = int(cfg["mult"] * cfg["ncomp"] * (4.8 ** (k - 3)) / 0.163)
    out_w = {}
    tot_alpha = tot_pb = tot_npi = 0
    tot_draw = tot_comp = topes = 0
    for w in range(0, k):
        nj = cfg["nJ0"] if w > 0 else min(8, cfg["nJ0"])
        nc = cfg["ncomp"] if w > 0 else cfg["ncomp"]
        xs_c, ys_c = [], []             # cruzado (sin piso), estricto
        xs_p, ys_p = [], []             # con piso restado, estricto
        xs_cur, ys_cur = [], []         # variante CURVA (tau=0, denominador sum_F n_F)
        xs_med = []                     # numerador de la media FIRMADA
        pisos, senales = [], []
        logs, packs = [], []
        intentos = 0
        while len(packs) < nj and intentos < nj * 6:
            intentos += 1
            J0 = tuple(rng.sample(range(m), w)) if w else ()
            if any(u in (a, b, c) for u in J0) or len(set(J0)) != w:
                continue
            pk = muestrea_J0(H, a, b, c, k, z, J0, rng, nc, maxdraw, chk)
            if pk is None:
                continue
            if pk["ncomp"] < nc:
                topes += 1
            l1 = lcomb(D - pk["w_in"], z - pk["w_in"])
            l2 = lcomb(Ecomp - (w - pk["w_in"]), (k - z) - (w - pk["w_in"]))
            if l1 is None or l2 is None:
                continue
            logs.append(l1 + l2)
            packs.append(pk)
        if len(packs) < 3:
            out_w[w] = None
            continue
        lmax = max(logs)
        for pk, lg in zip(packs, logs):
            W = math.exp(min(2.0 * (lg - lmax), 0.0))          # n(J0)^2 normalizado
            nA, nB, nT = pk["nA"], pk["nB"], pk["nA"] + pk["nB"]
            tot_draw += pk["ndraw"]
            tot_comp += pk["ncomp"]
            tot_alpha += pk["s_alpha"]
            tot_pb += pk["s_pb"]
            tot_npi += pk["s_npi"]
            num_c = num_p = den_e = med = 0.0
            piso_t = sen_t = 0.0
            for tau in range(4):
                muA = pk["SA"][tau] / nA
                muB = pk["SB"][tau] / nB
                mu = (pk["SA"][tau] + pk["SB"][tau]) / nT
                nu = pk["T"][tau] / nT               # ESTRICTO: E[|s_tau|]
                var = max(pk["Q"][tau] / nT - mu * mu, 0.0)
                piso = var / nT
                num_c += muA * muB
                num_p += mu * mu - piso
                den_e += nu * nu
                med += nu * mu
                piso_t += piso
                sen_t += mu * mu
            # variante CURVA (protocolo de verificar_TD_curva.py): tau = 0 y
            # denominador sum_F n_F -- se aisla asi para que G3 compare peras con peras
            nu_cur = (pk["TpA"] + pk["TpB"]) / nT
            num_cur = (pk["SA"][0] / nA) * (pk["SB"][0] / nB)
            den_cur = nu_cur * nu_cur
            xs_c.append(W * num_c)
            ys_c.append(W * den_e)
            xs_p.append(W * num_p)
            ys_p.append(W * den_e)
            xs_cur.append(W * num_cur)
            ys_cur.append(W * den_cur)
            xs_med.append(W * med)
            pisos.append(piso_t)
            senales.append(sen_t)
        lam_c, se_c = jack_ratio(xs_c, ys_c)
        lam_p, _ = jack_ratio(xs_p, ys_p)
        lam_cur, _ = jack_ratio(xs_cur, ys_cur)
        den_tot = sum(ys_c)
        med_w = (sum(xs_med) / den_tot) if den_tot > 0 else None
        p_med, s_med = mediana(pisos), mediana(senales)
        ok_piso = (p_med is not None and s_med is not None and s_med >= 3.0 * p_med)
        out_w[w] = {"lam_c": lam_c, "se": se_c, "lam_p": lam_p, "lam_cur": lam_cur,
                    "med": med_w, "nJ0": len(packs), "piso_ok": ok_piso,
                    "piso_med": mediana(pisos), "sen_med": mediana(senales)}
    out_w[k] = {"lam_c": 1.0, "se": 0.0, "lam_p": 1.0, "lam_cur": 1.0, "med": 1.0,
                "nJ0": 1, "piso_ok": True, "piso_med": 0.0, "sen_med": 1.0,
                "analitico": True}

    # ---- SIGMA en sus tres lecturas + S7 (celda no resuelta -> trivial)
    SIG = SIG_hi = SIG_lo = SIG_cur = SIG_opt = 0.0
    SIG_med = 0.0
    noresu = []
    for w in range(k + 1):
        d = out_w[w]
        cw = comb(k, w)
        if d is None or d["lam_c"] is None:
            noresu.append(w)
            SIG += cw
            SIG_hi += cw
            SIG_cur += cw
            SIG_opt += cw
            continue
        if d["med"] is not None:
            SIG_med += cw * abs(d["med"])
        # SIG_opt: estimador puntual en TODO w (sin el reemplazo conservador). Separa
        # "no resuelto" de "falla": si SIG conservador supera la vara pero SIG_opt no,
        # el veredicto es falta de presupuesto, no violacion de (TD).
        SIG_opt += cw * math.sqrt(min(max(d["lam_c"], 0.0), 1.0))
        lc = min(max(d["lam_c"], 0.0), 1.0)
        lp = min(max(d["lam_p"] if d["lam_p"] is not None else lc, 0.0), 1.0)
        se = d["se"] if d["se"] is not None else 0.0
        coher = (d["lam_p"] is not None and
                 abs(d["lam_p"] - d["lam_c"]) <= max(0.5 * max(d["lam_c"], 1e-12),
                                                     3.0 * se))
        if not (d["piso_ok"] and coher) and w not in (0, k):
            noresu.append(w)
            SIG += cw
            SIG_hi += cw
            SIG_lo += cw * max(math.sqrt(lc) - 2 * se / (2 * math.sqrt(max(lc, 1e-12))),
                               0.0)
            SIG_cur += cw
            continue
        rms = math.sqrt(lp)
        rms_c = math.sqrt(lc)
        dse = se / (2 * math.sqrt(max(lc, 1e-12)))
        SIG += cw * rms
        SIG_hi += cw * min(1.0, rms_c + 2 * dse)
        SIG_lo += cw * max(0.0, rms_c - 2 * dse)
        SIG_cur += cw * math.sqrt(min(max(d["lam_cur"] if d["lam_cur"] is not None
                                          else lc, 0.0), 1.0))

    Ealpha = tot_alpha / max(tot_npi, 1)
    Epb = tot_pb / max(tot_npi, 1)
    L = Ealpha + 1.0 - Epb
    return {"k": k, "m": m, "x": x, "z": z, "L": L, "E_alpha": Ealpha, "E_pb": Epb,
            "SIG_1k": SIG ** (1.0 / k), "SIG_opt_1k": SIG_opt ** (1.0 / k),
            "SIG_hi_1k": SIG_hi ** (1.0 / k),
            "SIG_lo_1k": SIG_lo ** (1.0 / k) if SIG_lo > 0 else 0.0,
            "SIG_cur_1k": SIG_cur ** (1.0 / k),
            "SIG_med": SIG_med, "SIG_med_1k": SIG_med ** (1.0 / k) if SIG_med > 0 else 0,
            "escala_firmada": 2.0 ** (1.0 - L / k),
            "Q_limpio": (SIG / SIG_med) if SIG_med > 0 else None,
            "lam": {w: (out_w[w]["lam_c"] if out_w[w] else None) for w in range(k + 1)},
            "lam_p": {w: (out_w[w]["lam_p"] if out_w[w] else None) for w in range(k + 1)},
            "lam_cur": {w: (out_w[w]["lam_cur"] if out_w[w] else None)
                        for w in range(k + 1)},
            "se": {w: (out_w[w]["se"] if out_w[w] else None) for w in range(k + 1)},
            "med": {w: (out_w[w]["med"] if out_w[w] else None) for w in range(k + 1)},
            "no_resueltos": noresu, "draws": tot_draw, "comp": tot_comp,
            "topes": topes, "maxdraw": maxdraw}


# --------------------------------------------------------------------------- celda
def celda(tipo, lg, k, cfg, chk, seed):
    H = Host(1 << lg, 4000 + lg, tipo)
    rng = random.Random(seed * 7919 + k)
    res = []
    t0 = time.time()
    intentos = 0
    while len(res) < cfg["npl"][k] and intentos < cfg["npl"][k] * 8:
        intentos += 1
        pl = plantilla(H, rng)
        if pl is None:
            continue
        r = analiza_plantilla(H, pl[0], pl[1], pl[2], k, rng, cfg, chk)
        if r:
            res.append(r)
    dt = time.time() - t0
    if not res:
        print(f"  m=2^{lg:<2d} k={k} SIN PLANTILLAS UTILES", flush=True)
        return None
    ag = {"m_log": lg, "k": k, "npl": len(res), "seg": dt,
          "draws": sum(r["draws"] for r in res), "comp": sum(r["comp"] for r in res),
          "topes": sum(r["topes"] for r in res), "maxdraw": res[0]["maxdraw"]}
    for campo in ("SIG_1k", "SIG_opt_1k", "SIG_hi_1k", "SIG_lo_1k", "SIG_cur_1k",
                  "escala_firmada", "Q_limpio", "L", "x"):
        ag[campo] = mediana([r[campo] for r in res])
    lam1 = mediana([r["lam"].get(1) for r in res])
    lam1c = mediana([r["lam_cur"].get(1) for r in res])
    ag["lam1"] = lam1
    ag["lam1_cur"] = lam1c
    ag["rho_typ"] = (lam1c ** (1.0 / (2 * (k - 1)))) if lam1c and lam1c > 0 else None
    ag["lam_perfil"] = [mediana([r["lam"].get(w) for r in res]) for w in range(k + 1)]
    # no resueltos: w -> en cuantas plantillas de las npl (la union sola enganaria)
    cnt = {}
    for r in res:
        for w in r["no_resueltos"]:
            cnt[w] = cnt.get(w, 0) + 1
    ag["noresu"] = {w: [cnt[w], len(res)] for w in sorted(cnt)}
    ag["S4"] = (ag["SIG_1k"] / ag["escala_firmada"]) if ag["escala_firmada"] else None
    # S5c CONTAMINACION. Mismo numerador en las dos lecturas; lo que cambia es DONDE
    # entra el |.|:  limpio = |.| dentro de cada plantilla (mean_t sum_w C |med_w(t)|),
    # contaminado = |.| DESPUES de promediar sobre plantillas (el defecto de TD_leyk 4).
    # Por desigualdad triangular  |mean_t med_w| <= mean_t |med_w|  =>  factor >= 1
    # SIEMPRE: es un control aritmetico, no una medicion (tolerancia 0).
    num_ag = sum(r["SIG_1k"] ** k for r in res) / len(res)
    den_limpio = sum(r["SIG_med"] for r in res) / len(res)
    den_cont = 0.0
    for w in range(k + 1):
        v = [r["med"].get(w) for r in res if r["med"].get(w) is not None]
        if v:
            den_cont += comb(k, w) * abs(sum(v) / len(v))
    ag["Q_limpio_ag"] = (num_ag / den_limpio) if den_limpio > 0 else None
    ag["Q_contaminado"] = (num_ag / den_cont) if den_cont > 0 else None
    ag["factor_contam"] = ((ag["Q_contaminado"] / ag["Q_limpio_ag"])
                           if (ag["Q_contaminado"] and ag["Q_limpio_ag"]) else None)
    perf = " ".join(f"{(v if v is not None else float('nan')):.2f}"
                    for v in ag["lam_perfil"])
    print(f"  m=2^{lg:<2d} k={k} npl={len(res):2d} x={ag['x']:.3f} z={res[0]['z']} "
          f"| Lam_w: {perf}", flush=True)
    print(f"          SIG^1/k={ag['SIG_1k']:.4f} (pt {ag['SIG_opt_1k']:.3f}) "
          f"[lo {ag['SIG_lo_1k']:.3f}, "
          f"hi {ag['SIG_hi_1k']:.3f}] curva={ag['SIG_cur_1k']:.4f} | "
          f"2^(1-L/k)={ag['escala_firmada']:.3f} | S4={ag['S4']:.3f} "
          f"| Q_limpio^1/k={(ag['Q_limpio'] ** (1.0/k)) if ag['Q_limpio'] else 0:.3f} "
          f"| Lam1={lam1:.4f} (curva {lam1c:.4f}) | noresu(w:pl/npl)="
          f"{ {w: '%d/%d' % tuple(v) for w, v in ag['noresu'].items()} } "
          f"| {dt:.0f}s {ag['draws']/1000:.0f}k draws topes={ag['topes']}", flush=True)
    return ag


# --------------------------------------------------------------------------- costo
def unidad(k):
    """Costo relativo de UN draw: rechazo (2k/x consultas, x~1/2) + pares k(k-1)/2 +
    ua/ub (2k). k=3 -> 21, k=7 -> 63: el draw a k=7 vale 3x el de k=3."""
    return 4.0 * k + k * (k - 1) / 2.0 + 2.0 * k


def costo(cfg, rate, frac_k, k0):
    """Proyeccion de costo por celda a partir de la tasa y la fraccion compatible
    medidas en la prueba de humo. La fraccion compatible cae ~4.8x por unidad de k
    (medido: 0.0242 a k=5, 0.0050 a k=6 -- comentario de verificar_TD_curva.py)."""
    print("\n  COSTO PROYECTADO (tasa medida %.0f draws/s a k=%d, frac_comp=%.4f, "
          "decaimiento 4.8x/k, costo por draw ~ 6k+k(k-1)/2)" % (rate, k0, frac_k),
          flush=True)
    tot = 0.0
    for lg in (12, 14, 16, 18, 20):
        k = int(round(C_PAR * lg - 3))
        fr = frac_k / (4.8 ** (k - k0))
        cores = cfg["npl"][k] * (min(8, cfg["nJ0"]) * cfg["ncomp"] +
                                 (k - 1) * cfg["nJ0"] * cfg["ncomp"])
        draws = cores / max(fr, 1e-12)
        seg = draws / max(rate, 1.0) * unidad(k) / unidad(k0)
        tot += seg
        print("    m=2^%-2d k=%d  frac=%.5f  cores=%d  draws=%.2e  ~%s"
              % (lg, k, fr, cores, draws, _hm(seg)), flush=True)
    print("    TOTAL por host: ~%s   (3 hosts: ~%s)" % (_hm(tot), _hm(3 * tot)),
          flush=True)
    return tot


def _hm(s):
    if s < 90:
        return "%.0f s" % s
    if s < 5400:
        return "%.1f min" % (s / 60)
    return "%.1f h" % (s / 3600)


# --------------------------------------------------------------------------- main
CFG = {
    "humo":   {"nJ0": 6,  "ncomp": 30,  "mult": 8,  "nx": 1500,
               "npl": {3: 2, 4: 2, 5: 2, 6: 2, 7: 2}},
    "rapido": {"nJ0": 12, "ncomp": 80,  "mult": 12, "nx": 4000,
               "npl": {3: 12, 4: 10, 5: 8, 6: 8, 7: 6}},
    "normal": {"nJ0": 20, "ncomp": 150, "mult": 12, "nx": 4000,
               "npl": {3: 16, 4: 12, 5: 10, 6: 8, 7: 8}},
    "vm":     {"nJ0": 40, "ncomp": 300, "mult": 16, "nx": 8000,
               "npl": {3: 24, 4: 20, 5: 16, 6: 12, 7: 12}},
}

if __name__ == "__main__":
    tipo = "gnp"
    modo = "normal"
    solo = None
    for arg in sys.argv[1:]:
        if arg.startswith("--celda="):
            solo = int(arg.split("=")[1])          # log2(m): 12,14,16,18,20
        elif arg.startswith("--"):
            modo = arg[2:]
        else:
            tipo = arg
    if modo not in CFG:
        modo = "normal"
    cfg = CFG[modo]
    # chk = [tests, tope, fallas_G0, fallas_G2_id, fallas_G2_cota, cores_G2]
    chk = [0, 2000 if modo != "humo" else 300, 0, 0, 0, 0]

    print(f"host={tipo} modo={modo} | SIGMA^(1/k) COMPLETA sobre la curva "
          f"k = {C_PAR}*log2(m) - 3", flush=True)
    print(f"vara S1/S2 = {VARA:.5f} | vara S4/S5b = {VARA_Q:.5f} "
          f"(= vara/sqrt2, TD_leyk 4)", flush=True)
    print("G0 nucleo - G1 Lambda<=1 - G2 Krawtchouk - G3 vs TD_curva2 | "
          "S1 SIGMA - S2 resolucion - S3 tendencia - S4 ventana 2.7% - "
          "S5 RMS/media limpio - S6 CONTROL - S7 piso\n", flush=True)

    lgs = (12, 14) if modo == "humo" else (12, 14, 16, 18, 20)
    if solo is not None:
        lgs = (solo,)
    filas = []
    for lg in lgs:
        k = int(round(C_PAR * lg - 3))
        if k < 3:
            continue
        r = celda(tipo, lg, k, cfg, chk, 4000 + lg)
        if r:
            filas.append(r)
        if modo == "humo":
            break

    print("\n=== IDENTIDADES (tolerancia 0) ===", flush=True)
    print(f"  G0 nucleo perfiles_core == perfiles_local : {chk[2]} fallas / {chk[0]} "
          f"cores   {'OK' if chk[2] == 0 else 'FALLA'}")
    print(f"  G2 identidad de Krawtchouk (fuerza bruta) : {chk[3]} fallas / {chk[5]} "
          f"perfiles   {'OK' if chk[3] == 0 else 'FALLA'}")
    print(f"  G2 cota sum_w|K_w| <= 2^(k-L)             : {chk[4]} fallas "
          f"  {'OK' if chk[4] == 0 else 'FALLA'}")

    if filas:
        g1 = sum(1 for f in filas for w, v in enumerate(f["lam_perfil"])
                 if v is not None and v > 1.0 + 1e-9)
        print(f"  G1 Lambda_w <= 1 (mediana por celda)      : {g1} celdas por encima "
              f"  {'OK' if g1 == 0 else 'revisar contra 3*SE'}")
        if tipo == "gnp":
            malas = [f["k"] for f in filas
                     if f["lam1_cur"] and REF_S2_GNP.get(f["k"]) and
                     not (0.5 <= f["lam1_cur"] / REF_S2_GNP[f["k"]] <= 2.0)]
            print(f"  G3 Lambda_1(curva) vs TD_curva2_gnp       : " +
                  " ".join("k=%d:%.3f/%.3f" % (f["k"], f["lam1_cur"],
                                               REF_S2_GNP.get(f["k"], float('nan')))
                           for f in filas) +
                  ("   OK" if not malas else "   FALLA en k=%s" % malas))

        print("\n=== MEDICION ===", flush=True)
        ks = [f["k"] for f in filas]
        s1 = [f["SIG_1k"] for f in filas]
        shi = [f["SIG_hi_1k"] for f in filas]
        sop = [f["SIG_opt_1k"] for f in filas]
        okS1 = sum(1 for v in s1 if v <= VARA)
        okOpt = sum(1 for v in sop if v <= VARA)
        okS2 = sum(1 for v in shi if v <= VARA)
        ver1 = ("CUMPLE" if okS1 == len(s1)
                else ("NO RESUELTO (falta presupuesto: el puntual cumple)"
                      if okOpt == len(sop) else "FALLA"))
        print("  S1 SIGMA^(1/k) <= %.5f : %s  -> %d/%d  %s"
              % (VARA, " ".join("k=%d:%.3f" % (k, v) for k, v in zip(ks, s1)),
                 okS1, len(s1), ver1))
        print("     (puntual, sin reemplazo conservador): %s"
              % " ".join("k=%d:%.3f" % (k, v) for k, v in zip(ks, sop)))
        print("  S2 cota superior (hi)   : %s  -> %d/%d  %s"
              % (" ".join("k=%d:%.3f" % (k, v) for k, v in zip(ks, shi)),
                 okS2, len(shi), "RESUELTO" if okS2 == len(shi) else "NO RESUELTO"))
        rt = [(1.0 + f["rho_typ"]) for f in filas if f["rho_typ"]]
        if len(ks) >= 3 and len(rt) == len(ks):
            p1, p2 = pend(ks, s1), pend(ks, rt)
            print("  S3 tendencia            : pend(SIGMA^1/k)=%+.4f  pend(1+rho_typ)="
                  "%+.4f  dif=%+.4f  %s"
                  % (p1, p2, p1 - p2, "CUMPLE" if p1 - p2 <= 0.015 else "FALLA"))
        s4 = [f["S4"] for f in filas if f["S4"]]
        print("  S4 ventana 2.7%%         : SIGMA^1/k / 2^(1-L/k) = %s  (vara %.3f)  %s"
              % (" ".join("k=%d:%.3f" % (f["k"], f["S4"]) for f in filas if f["S4"]),
                 VARA_Q, "CUMPLE" if s4 and max(s4) <= VARA_Q else "FALLA"))
        q5 = [(f["k"], f["Q_limpio"] ** (1.0 / f["k"]))
              for f in filas if f["Q_limpio"]]
        print("  S5 RMS/media limpio^1/k : %s  (vara %.3f)  %s"
              % (" ".join("k=%d:%.3f" % z for z in q5), VARA_Q,
                 "CUMPLE" if q5 and max(v for _, v in q5) <= VARA_Q else "FALLA"))
        fc = [f["factor_contam"] for f in filas if f["factor_contam"]]
        print("     S5c factor de contaminacion (|.| afuera / limpio): %s   %s"
              % (" ".join("k=%d:%.2f" % (f["k"], f["factor_contam"])
                          for f in filas if f["factor_contam"]),
                 "OK (>=1, triangular)" if fc and min(fc) >= 1.0 - 1e-9
                 else "FALLA (debe ser >=1)"))
        print("  S6 CONTROL              : correr con 'twin' y comparar contra 'gnp' "
              "(margen >= 0.10 en >= 4 de 5 celdas). SIN S6 LA MEDICION NO VALE.")
        nr = ["k=%d:%s" % (f["k"], {w: "%d/%d" % tuple(v)
                                    for w, v in f["noresu"].items()})
              for f in filas if f["noresu"]]
        print("  S7 piso                 : (w: plantillas no resueltas / npl) -> entran"
              " con el trivial: %s" % (" ".join(nr) if nr else "ninguna"))

    if modo == "humo" and filas:
        f = filas[0]
        rate = f["draws"] / max(f["seg"], 1e-9)
        frac = f["comp"] / max(f["draws"], 1)
        print("\n=== PRUEBA DE HUMO: no crashea. Tasa %.0f draws/s, frac_comp=%.4f "
              "a k=%d ===" % (rate, frac, f["k"]))
        for nm in ("rapido", "normal", "vm"):
            print("\n  --%s (nJ0=%d, ncomp=%d, npl=%s)"
                  % (nm, CFG[nm]["nJ0"], CFG[nm]["ncomp"], CFG[nm]["npl"]))
            costo(CFG[nm], rate, frac, f["k"])

    suf = ("" if modo == "normal" else "_" + modo) + \
          ("" if solo is None else "_m%d" % solo)
    sal = os.path.join(BASE, "resultados_funsearch",
                       f"TD_sigma_curva_{tipo}{suf}.json")
    with open(sal, "w", encoding="utf-8") as fh:
        json.dump({"host": tipo, "modo": modo, "cfg": cfg, "VARA": VARA,
                   "VARA_Q": VARA_Q, "G": {"tests": chk[0], "G0": chk[2],
                                           "G2_id": chk[3], "G2_cota": chk[4],
                                           "perfiles": chk[5]},
                   "celdas": filas}, fh, ensure_ascii=False, indent=1)
    print(f"\n-> {sal}", flush=True)
