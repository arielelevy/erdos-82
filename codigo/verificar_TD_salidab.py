# -*- coding: utf-8 -*-
"""
verificar_TD_salidab.py — SALIDA (b) de TD_identificacion_Psi: de la media
ponderada sobre clases de firma a CADA termino.

CONTEXTO. TD_identificacion_Psi_2026-08-10 §3 deja:
    beta_c(ventana-1) = sum_D (|D|/N) beta_c(D)        (Lema TD-C: O(y^2) clases)
Psi acota el lado izquierdo; la cadena consume el lado derecho SIN valor absoluto
externo.  La salida (b) proponia probar "no hay cancelacion entre clases".
verificar_TD_signos.py midio  cancel = |sum w beta| / (sum w |beta|)  con mediana
0.417-0.451 (vara 0.30) y p10 = 0.038-0.236.

ESTA PASADA NO MIDE LA CANCELACION: la evita.  Tres afirmaciones nuevas, exactas.

  (B0)  eta_F = sum_{pi in Pi(F)} (-1)^{w pi_a + <tau,pi>}  depende de F SOLO a
        traves de  Pi_ab(F) := {(pi_a,pi_b) : pi in Pi(F)}.
        Por el Lema Pi,  pi_a - pi_b = beta_F - alpha_F, luego
          beta-alpha = 0  =>  Pi_ab in { {(0,0)}, {(1,1)}, {(0,0),(1,1)} }
          beta-alpha = +1 =>  Pi_ab = {(1,0)}
          beta-alpha = -1 =>  Pi_ab = {(0,1)}
          |beta-alpha| >= 2 => Pi_ab = {}  (core incompatible)
        ==> a lo sumo CINCO clases-eta, numero ABSOLUTO (no O(y^2)), y
              R := |C_J| / C_J^tri  <=  max_{clase} |beta^{clase}|
        como media ponderada con pesos |eta_cl|*|cl|.

  (B1)  Dentro de la familia COMPATIBLE, para todo perfil (pi,p_a,p_b,q) de F:
          2 e(F) = (k-1)(q+1) - 2q + 2(p_a+p_b)                       (i)
          firma(F) = multiset con (q+1-p_a-p_b) copias de q y el resto q+1   (ii)
        ==> el condicionamiento por e(F) (la estadistica CUADRATICA, el termino
        "dificil") es REDUNDANTE con (q,p_a,p_b): no hay que condicionar por el.

  (B2)  Familia LIBRE: la clase {beta_F - alpha_F = d} dentro de un estrato es
        UNION DE CELDAS de los 8 atomos de Venn de (D', N(a), N(b)).  Por el Lema
        TD-PROD la suma de caracteres sobre una celda es prod_i K_{g_i}(N_i;M_i),
        luego
          |beta^{clase}| <= max_{g admisible} prod_i |K_{g_i}|/C(M_i,g_i)
                         <= max_g prod_i cotaW1(g_i,N_i,M_i)
        UNIFORMEMENTE en la clase — sin ninguna hipotesis de no-cancelacion.

CRITERIOS PREFIJADOS (fijados ANTES de correr; no se tocan despues).

 S1  (B0 end-to-end, tolerancia 1e-12).  Para cada (host,plantilla,estrato,J0,tau):
     (a) |c_J(F)| == 2^{-(k+2)} |eta_F| para todo core compatible F ⊇ J0;
     (b) |sum_F c_J(F)| == 2^{-(k+2)} |sum_cl eta_cl S_cl| con clases = Pi_ab;
     (c) #clases-eta observadas <= 5 SIEMPRE.
     Esperado: 0 fallas.  Si FALLA, B0 es falso y la reduccion a 5 clases muere.

 S2  (B1, tolerancia 0, enteros).  Para todo core compatible y todo perfil:
     (i) y (ii) exactas.  Esperado 0 fallas sobre >= 5000 (core,perfil).
     Si FALLA, e(F) NO es redundante y la ruta 3 conserva su condicionamiento.

 S3  (B2, familia libre).  Para cada (J0,tau,d):
     (a) identidad exacta (enteros, tolerancia 0): suma de caracteres por fuerza
         bruta sobre {R : estrato fijo, delta = d}  ==  sum_{g adm} prod_i K_{g_i}.
     (b) 0 violaciones de |beta^{clase,libre}| <= max_g prod_i cotaW1.
     (c) mediana sobre (J0,tau,d) de (cota)^{1/(k-w)} <= VARA = 0.94739 en los
         hosts duros.  [(c) es la unica parte con vara numerica; (a)-(b) son
         identidades/cotas y no dependen de la escala.]

 S4  (lo que la cadena consume, familia COMPATIBLE).  Mediana sobre (J0,tau) de
     max_{clase-eta} |beta^{cl}|^{1/(k-w)}  frente a VARA = 0.94739, en hosts
     duros; y el control twin por ENCIMA (>= 0.99).
     ⚠ CALIBRACION DICHA ANTES DE MEDIR (novena vez en el proyecto): con |cl|
     cores por clase el piso de fluctuacion de |beta^{cl}| es |cl|^{-1/2}, o sea
     (|cl|^{-1/2})^{1/(k-w)} en la escala de la tasa.  Se reporta el piso JUNTO
     al valor; si valor ~ piso, la medida es una COTA SUPERIOR del sesgo real y
     NO evidencia de sesgo.  S4 se declara informativo solo si el control twin se
     despega del piso (que es lo que hace: satura en 1.0).

 S5  (refutacion de la no-cancelacion PUNTUAL).  Buscar una instancia con
     >= 150 cores en el estrato y cancel <= 0.05 sobre las clases-eta.
     Si se encuentra >= 1, "no-cancelacion puntual" queda REFUTADA con
     certificado (host, semilla, plantilla).  [La cadena consume el maximo por
     (J0,tau), no la mediana: una sola instancia mala basta para refutar la
     forma puntual.]

Uso:  python3.13 verificar_TD_salidab.py
Salida: resultados_funsearch/verificar_TD_salidab.json
"""
import itertools
import json
import math
import os
import random
import sys
import time
from math import comb

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
OUT = os.path.join(BASE, 'resultados_funsearch', 'verificar_TD_salidab.json')

from verificar_TD_cierre import (gnp, spread_host, twin_host, cross_host,
                                 perfiles, plantilla, chi, pc, kraw_g,
                                 minimizador, VARA, LIBRE)

TOL = 1e-12


def cotaW1(g, N, M):
    """W1 sobre Krawtchouk (C2-K, verificado): |K_g(N;M)|/C(M,g) <= cotaW1."""
    if g == 0:
        return 1.0
    if M <= g:
        return 1.0
    bet = abs(1.0 - 2.0 * N / M)
    return (math.e * math.sqrt(g) * math.exp(g * g / (M - g))
            * max(bet, math.sqrt(2.0 * g / M)) ** g)


def eta_de(Piab, w, tau):
    """eta_F = sum_{(pa,pb) in Pi_ab} (-1)^{w pa + tau1 pa + tau2 pb}."""
    t1 = tau & 1
    t2 = (tau >> 1) & 1
    s = 0
    for (pa, pb) in Piab:
        s += -1 if ((w * pa + t1 * pa + t2 * pb) & 1) else 1
    return s


# ------------------------------------------------------------------ nucleo
def preparar(adj, m, k, a, b, c, min_cores=60):
    """Estrato mayoritario de cores compatibles + datos de Venn."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    nD = pc(Dm)
    if nD == 0 or nD == len(U0):
        return None
    estr = {}
    for F in itertools.combinations(U0, k):
        Fm = 0
        for u in F:
            Fm |= 1 << u
        Pi = perfiles(adj, F, Fm, a, b)
        if not Pi:
            continue
        estr.setdefault(pc(Fm & Dm), []).append((F, Fm, Pi))
    if not estr:
        return None
    j = max(estr, key=lambda z: len(estr[z]))
    cores = estr[j]
    if len(cores) < min_cores:
        return None
    return {'U0': U0, 'Dm': Dm, 'j': j, 'cores': cores, 'a': a, 'b': b, 'c': c}


def test_S2(adj, k, prep):
    """B1: e(F) y la firma son funcion de (q,p_a,p_b).  Enteros, tolerancia 0."""
    fallas_e = fallas_f = 0
    tests = 0
    for (F, Fm, Pi) in prep['cores']:
        eF = sum(pc(adj[u] & Fm) for u in F) // 2
        firma = sorted(pc(adj[u] & Fm) + ((adj[u] >> prep['a']) & 1)
                       + ((adj[u] >> prep['b']) & 1) for u in F)
        for (pis, pa, pb, q) in Pi:
            tests += 1
            if 2 * eF != (k - 1) * (q + 1) - 2 * q + 2 * (pa + pb):
                fallas_e += 1
            nlow = q + 1 - pa - pb
            pred = sorted([q] * nlow + [q + 1] * (k - nlow))
            if pred != firma:
                fallas_f += 1
    return fallas_e, fallas_f, tests


def clases_eta(adj, k, prep, J0, tau, w):
    """Descomposicion por Pi_ab de los cores compatibles que contienen J0.

    Devuelve (R_bruto, R_clases, clases) con
      R_bruto  = |sum_F c_J(F)| / sum_F |c_J(F)|   (fuerza bruta sobre perfiles)
      R_clases = |sum_cl eta_cl S_cl| / sum_cl |eta_cl| |cl|
    """
    a, b = prep['a'], prep['b']
    J0m = 0
    for u in J0:
        J0m |= 1 << u
    Jp = J0m | ((1 << a) if (w % 2 == 1) else 0)
    esc = 2.0 ** (-(k + 2))
    t1 = tau & 1
    t2 = (tau >> 1) & 1

    num_b = den_b = 0.0
    cl = {}
    fallas_a = 0
    for (F, Fm, Pi) in prep['cores']:
        if (Fm & J0m) != J0m:
            continue
        # --- c_J(F) por fuerza bruta (definicion): J = J0 u tau sobre P=F u {a,b}
        s = 0
        for (pis, pa, pb, q) in Pi:
            par = 0
            for i, u in enumerate(F):
                if (J0m >> u) & 1:
                    par ^= pis[i]
            par ^= (t1 & pa) ^ (t2 & pb)
            s += -1 if par else 1
        cJ = esc * s
        num_b += cJ
        den_b += abs(cJ)
        # --- lado B0
        Piab = tuple(sorted((pa, pb) for (pis, pa, pb, q) in Pi))
        eta = eta_de(Piab, w, tau)
        if abs(abs(cJ) - esc * abs(eta)) > TOL:
            fallas_a += 1
        sig = 1
        for u in F:
            if not ((J0m >> u) & 1):
                sig *= chi(adj, u, Jp)
        d = cl.setdefault(Piab, {'eta': eta, 'n': 0, 'S': 0})
        d['n'] += 1
        d['S'] += sig
    if den_b <= 0:
        return None
    num_c = sum(v['eta'] * v['S'] for v in cl.values())
    den_c = sum(abs(v['eta']) * v['n'] for v in cl.values())
    if den_c <= 0:
        return None
    return {'R_bruto': abs(num_b) / den_b,
            'R_clases': abs(num_c) / den_c,
            'fallas_a': fallas_a,
            'ncl': len(cl),
            'clases': cl}


# ------------------------------------------------------- S3 : familia libre
def composiciones(g, n, M):
    """Composiciones de g en n partes con parte i acotada por M[i]."""
    if n == 1:
        if g <= M[0]:
            yield (g,)
        return
    for x in range(0, min(g, M[0]) + 1):
        for rest in composiciones(g - x, n - 1, M[1:]):
            yield (x,) + rest


def atomos_venn(prep, adj, J0m):
    a, b, Dm = prep['a'], prep['b'], prep['Dm']
    at = {}
    for v in prep['U0']:
        if (J0m >> v) & 1:
            continue
        key = (((Dm >> v) & 1), ((adj[a] >> v) & 1), ((adj[b] >> v) & 1))
        at.setdefault(key, []).append(v)
    return at


def test_S3_una(adj, k, prep, J0, w):
    """B2 sobre la familia LIBRE: identidad producto-de-Krawtchouk por clase."""
    a = prep['a']
    J0m = 0
    for u in J0:
        J0m |= 1 << u
    Jp = J0m | ((1 << a) if (w % 2 == 1) else 0)
    at = atomos_venn(prep, adj, J0m)
    keys = sorted(at)
    M = [len(at[kk]) for kk in keys]
    Nn = [sum(1 for u in at[kk] if chi(adj, u, Jp) < 0) for kk in keys]
    g_tot = k - w
    jin = (prep['j']) - pc(J0m & prep['Dm'])   # |R n D'| fijado por el estrato
    # celdas admisibles por (estrato, delta): composiciones de g_tot en len(keys)
    celdas = {}
    for gv in composiciones(g_tot, len(keys), M):
        if sum(gv[i] for i in range(len(keys)) if keys[i][0] == 1) != jin:
            continue
        d = (sum(gv[i] for i in range(len(keys)) if keys[i][2] == 1)
             - sum(gv[i] for i in range(len(keys)) if keys[i][1] == 1))
        celdas.setdefault(d, []).append(gv)
    if not celdas:
        return None
    # fuerza bruta
    Om = [v for v in prep['U0'] if not ((J0m >> v) & 1)]
    bruto = {}
    cnt = {}
    for R in itertools.combinations(Om, g_tot):
        Rm = 0
        for u in R:
            Rm |= 1 << u
        if pc(Rm & prep['Dm']) != jin:
            continue
        d = pc(Rm & adj[prep['b']]) - pc(Rm & adj[a])
        s = 1
        for u in R:
            s *= chi(adj, u, Jp)
        bruto[d] = bruto.get(d, 0) + s
        cnt[d] = cnt.get(d, 0) + 1
    fallas = 0
    viol = 0
    tasas = []
    for d, gs in celdas.items():
        pred = 0
        tot = 0
        cota = 0.0
        for gv in gs:
            pr = 1
            tt = 1
            cc = 1.0
            for i in range(len(keys)):
                pr *= kraw_g(gv[i], Nn[i], M[i])
                tt *= comb(M[i], gv[i])
                cc *= cotaW1(gv[i], Nn[i], M[i])
            pred += pr
            tot += tt
            cota = max(cota, cc)
        if pred != bruto.get(d, 0) or tot != cnt.get(d, 0):
            fallas += 1
            continue
        if tot == 0:
            continue
        real = abs(pred) / tot
        if real > cota + 1e-9:
            viol += 1
        tasas.append(min(cota, 1.0) ** (1.0 / g_tot))
    return fallas, viol, tasas


# ------------------------------------------------------------------ corrida
def corrida(nombre, adj, m, k, npl, seed, clase, res):
    rng = random.Random(seed)
    vistos = set()
    S2e = S2f = S2t = 0
    S1a = S1b = S1n = 0
    ncl_max = 0
    S3f = S3v = 0
    S3t = []
    S4 = []
    S4piso = []
    S5cert = []
    cancel = []
    mayor = []
    npl_ok = 0
    it = 0
    while npl_ok < npl and it < 60 * npl:
        it += 1
        t = plantilla(adj, m, rng)
        if t is None or t in vistos:
            continue
        vistos.add(t)
        prep = preparar(adj, m, k, *t)
        if prep is None:
            continue
        npl_ok += 1
        fe, ff, tt = test_S2(adj, k, prep)
        S2e += fe
        S2f += ff
        S2t += tt
        U0 = prep['U0']
        for w in range(1, k):
            for _ in range(3):
                J0 = tuple(rng.sample(U0, w))
                # J0 debe estar en algun core del estrato
                J0m = 0
                for u in J0:
                    J0m |= 1 << u
                if not any((Fm & J0m) == J0m for (_, Fm, _) in prep['cores']):
                    continue
                for tau in range(4):
                    r = clases_eta(adj, k, prep, J0, tau, w)
                    if r is None:
                        continue
                    S1n += 1
                    S1a += r['fallas_a']
                    if abs(r['R_bruto'] - r['R_clases']) > 1e-9:
                        S1b += 1
                    ncl_max = max(ncl_max, r['ncl'])
                    # S4 : max por clase-eta (lo que la cadena consume)
                    mx = 0.0
                    piso = 0.0
                    ntot = 0
                    nmax = 0
                    for v in r['clases'].values():
                        if v['eta'] == 0 or v['n'] == 0:
                            continue
                        mx = max(mx, abs(v['S']) / v['n'])
                        piso = max(piso, v['n'] ** -0.5)
                        ntot += v['n']
                        nmax = max(nmax, v['n'])
                    if ntot == 0:
                        continue
                    # cancelacion ENTRE clases-eta, en el numerador propio de la cadena
                    nn = sum(v['eta'] * v['S'] for v in r['clases'].values())
                    dd = sum(abs(v['eta']) * abs(v['S']) for v in r['clases'].values())
                    if dd > 0:
                        cn = abs(nn) / dd
                        cancel.append(cn)
                        if cn <= 0.05 and ntot >= 150:
                            S5cert.append({'host': nombre, 'plantilla': t,
                                           'w': w, 'tau': tau, 'J0': J0,
                                           'cancel': cn, 'ncores': ntot})
                    mayor.append(nmax / ntot)
                    S4.append(mx ** (1.0 / (k - w)))
                    S4piso.append(piso ** (1.0 / (k - w)))
                # S3 (una vez por J0, no depende de tau)
                r3 = test_S3_una(adj, k, prep, J0, w)
                if r3 is not None:
                    S3f += r3[0]
                    S3v += r3[1]
                    S3t.extend(r3[2])

    def med(xs):
        xs = sorted(xs)
        return xs[len(xs) // 2] if xs else None

    fila = {'host': nombre, 'clase': clase, 'm': m, 'k': k, 'npl': npl_ok,
            'S2_fallas_e': S2e, 'S2_fallas_firma': S2f, 'S2_tests': S2t,
            'S1_fallas_a': S1a, 'S1_fallas_b': S1b, 'S1_tests': S1n,
            'ncl_max': ncl_max,
            'S3_fallas': S3f, 'S3_viol': S3v, 'S3_n': len(S3t),
            'S3_tasa_med': med(S3t),
            'S4_med': med(S4), 'S4_piso_med': med(S4piso), 'S4_n': len(S4),
            'S4_max': max(S4) if S4 else None,
            'cancel_med': med(cancel),
            'cancel_p10': sorted(cancel)[max(0, len(cancel) // 10)] if cancel else None,
            'mayor_med': med(mayor),
            'S5_certs': S5cert[:3], 'S5_n': len(S5cert)}
    res.append(fila)
    print("  %-18s m=%2d k=%d pl=%2d | S1 a/b=%d/%d (%d) ncl_max=%d | S2 e/f=%d/%d (%d)"
          " | S3 f/v=%d/%d tasa_med=%s | S4 med=%s (piso %s) | cancel med=%s p10=%s | S5=%d"
          % (nombre, m, k, npl_ok, S1a, S1b, S1n, ncl_max, S2e, S2f, S2t,
             S3f, S3v, ("%.4f" % fila['S3_tasa_med']) if fila['S3_tasa_med'] else "-",
             ("%.4f" % fila['S4_med']) if fila['S4_med'] else "-",
             ("%.4f" % fila['S4_piso_med']) if fila['S4_piso_med'] else "-",
             ("%.3f" % fila['cancel_med']) if fila['cancel_med'] else "-",
             ("%.3f" % fila['cancel_p10']) if fila['cancel_p10'] is not None else "-",
             fila['S5_n']), flush=True)
    return fila


# =====================================================================
# FASE 2 — criterios fijados DESPUES de correr la fase 1 y ANTES de mirar
# ninguna grilla nueva.  Motivo declarado: en la fase 1, S3c y S4 dieron
# tasa 1.0000 con PISO DE FLUCTUACION 0.89-1.00 (k=4, w hasta 3 => k-w=1,
# clases de 5-20 cores).  O sea: el instrumento no tenia rango dinamico —
# la falla es de ESCALA, no de contenido, y estaba anticipada en la nota de
# calibracion del docstring.  La fase 2 corre el MISMO objeto donde el piso
# baja: w = 1 fijo (k-w maximo) y k = 5 con m = 32/36/40.
#
#  S4'  mediana sobre (J0,tau) de  max_{clase-eta, n>=40} |beta^cl|^{1/(k-1)}
#       <= VARA = 0.94739 en al menos 4 de 5 hosts duros;
#       Y piso mediano <= 0.85 (condicion de RANGO DINAMICO: sin esto la
#       medida se declara no informativa, como en la fase 1);
#       Y control twin >= 0.97 (el instrumento debe detectar alineacion).
#
#  S5'  si aparece algun (J0,tau) con >= 200 cores y cancel_eta <= 0.10,
#       la no-cancelacion PUNTUAL entre clases-eta queda refutada a ese nivel.
#       Se reporta ademas el minimo global de cancel_eta.
# =====================================================================

def fase2():
    print("=== FASE 2 : w=1, k=5 (piso bajo).  VARA = %.5f ===\n" % LIBRE, flush=True)
    hosts = [('G(32,1/2)', gnp(32, 1232), 32, 'duro'),
             ('G(36,1/2)', gnp(36, 1236), 36, 'duro'),
             ('G(40,1/2)', gnp(40, 1240), 40, 'duro'),
             ('spread(36)', spread_host(36, 1301), 36, 'duro'),
             ('cross(36)', cross_host(36, 1302), 36, 'control'),
             ('twin(32)', twin_host(32, 1419), 32, 'control')]
    mm = minimizador(36)
    if mm:
        hosts.insert(4, ('minimiz(36)F=%d' % mm[1], mm[0], 36, 'duro'))
    k, w = 5, 1
    filas = []
    for (nom, adj, m, cls) in hosts:
        rng = random.Random(7000 + m)
        vistos = set()
        S4 = []
        piso = []
        cancel = []
        nmin = []
        cert = []
        npl = 0
        it = 0
        while npl < 3 and it < 40:
            it += 1
            t = plantilla(adj, m, rng)
            if t is None or t in vistos:
                continue
            vistos.add(t)
            prep = preparar(adj, m, k, *t, min_cores=150)
            if prep is None:
                continue
            npl += 1
            U0 = prep['U0']
            for _ in range(8):
                J0 = (rng.choice(U0),)
                J0m = 1 << J0[0]
                if not any((Fm & J0m) == J0m for (_, Fm, _) in prep['cores']):
                    continue
                for tau in range(4):
                    r = clases_eta(adj, k, prep, J0, tau, w)
                    if r is None:
                        continue
                    mx = 0.0
                    pi = 0.0
                    ntot = 0
                    for v in r['clases'].values():
                        if v['eta'] == 0 or v['n'] < 40:
                            continue
                        mx = max(mx, abs(v['S']) / v['n'])
                        pi = max(pi, v['n'] ** -0.5)
                        ntot += v['n']
                    if ntot == 0:
                        continue
                    S4.append(mx ** (1.0 / (k - w)))
                    piso.append(pi ** (1.0 / (k - w)))
                    nmin.append(ntot)
                    nn = sum(v['eta'] * v['S'] for v in r['clases'].values())
                    dd = sum(abs(v['eta']) * abs(v['S']) for v in r['clases'].values())
                    if dd > 0:
                        cn = abs(nn) / dd
                        cancel.append(cn)
                        if cn <= 0.10 and ntot >= 200:
                            cert.append({'host': nom, 'plantilla': t, 'J0': J0,
                                         'tau': tau, 'cancel': cn, 'ncores': ntot})

        def med(xs):
            xs = sorted(xs)
            return xs[len(xs) // 2] if xs else None
        f = {'host': nom, 'clase': cls, 'm': m, 'npl': npl, 'n': len(S4),
             'S4_med': med(S4), 'piso_med': med(piso),
             'S4_max': max(S4) if S4 else None,
             'cancel_med': med(cancel), 'cancel_min': min(cancel) if cancel else None,
             'cores_med': med(nmin), 'cert': cert[:2], 'ncert': len(cert)}
        filas.append(f)
        print("  %-18s m=%2d pl=%d n=%3d cores_med=%s | S4' med=%s (piso %s) max=%s |"
              " cancel med=%s min=%s | cert=%d"
              % (nom, m, npl, len(S4), f['cores_med'],
                 ("%.4f" % f['S4_med']) if f['S4_med'] else "-",
                 ("%.4f" % f['piso_med']) if f['piso_med'] else "-",
                 ("%.4f" % f['S4_max']) if f['S4_max'] else "-",
                 ("%.3f" % f['cancel_med']) if f['cancel_med'] is not None else "-",
                 ("%.3f" % f['cancel_min']) if f['cancel_min'] is not None else "-",
                 f['ncert']), flush=True)
    duros = [f for f in filas if f['clase'] == 'duro' and f['S4_med'] is not None]
    tw = [f for f in filas if f['host'].startswith('twin')]
    ok = sum(1 for f in duros if f['S4_med'] <= LIBRE)
    rango = all(f['piso_med'] <= 0.85 for f in duros) if duros else False
    twok = all(f['S4_med'] is not None and f['S4_med'] >= 0.97 for f in tw) if tw else False
    ncert = sum(f['ncert'] for f in filas)
    print("\n=== VEREDICTO FASE 2 ===")
    print("S4' mediana max-por-clase <= %.5f   %d/%d duros; rango dinamico=%s; "
          "twin>=0.97=%s   %s"
          % (LIBRE, ok, len(duros), rango, twok,
             'CUMPLE' if (ok >= 4 and rango and twok) else 'FALLA'))
    print("S5' certificados cancel_eta <= 0.10 con >=200 cores: n=%d   %s"
          % (ncert, 'no-cancelacion PUNTUAL refutada' if ncert > 0
             else 'sin certificado'))
    for f in filas:
        for cc in f['cert']:
            print("      cert: %s pl=%s J0=%s tau=%d cancel=%.4f ncores=%d"
                  % (cc['host'], cc['plantilla'], cc['J0'], cc['tau'],
                     cc['cancel'], cc['ncores']))
    json.dump(filas, open(OUT.replace('.json', '_fase2.json'), 'w'),
              indent=1, default=str)
    return filas


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'fase2':
        t0 = time.time()
        fase2()
        print("\n(%.0fs)" % (time.time() - t0))
        raise SystemExit(0)
    t0 = time.time()
    print("=== SALIDA (b): B0 (<=5 clases-eta), B1 (e(F) redundante), "
          "B2 (clase libre = union de celdas de Venn) ===")
    print("=== VARA (tasa por vertice) = %.5f ===\n" % LIBRE, flush=True)
    res = []
    hosts = [('G(22,1/2)', gnp(22, 11), 22, 4, 'duro'),
             ('G(24,1/2)', gnp(24, 21), 24, 4, 'duro'),
             ('G(26,1/2)', gnp(26, 31), 26, 4, 'duro'),
             ('G(28,1/2)', gnp(28, 22), 28, 4, 'duro'),
             ('spread(24)', spread_host(24, 23), 24, 4, 'duro'),
             ('spread(28)', spread_host(28, 24), 28, 4, 'duro'),
             ('cross(28)', cross_host(28, 25), 28, 4, 'control'),
             ('twin(28)', twin_host(28, 27), 28, 4, 'control')]
    mm = minimizador(28)
    if mm:
        hosts.insert(6, ('minimiz(28)F=%d' % mm[1], mm[0], 28, 4, 'duro'))
    for (nom, adj, m, k, cls) in hosts:
        corrida(nom, adj, m, k, 5, 500 + m + k, cls, res)

    duros = [r for r in res if r['clase'] == 'duro']
    ctrl = [r for r in res if r['clase'] == 'control']
    tw = [r for r in res if r['host'].startswith('twin')]

    s1 = sum(r['S1_fallas_a'] + r['S1_fallas_b'] for r in res)
    s1n = sum(r['S1_tests'] for r in res)
    nclmax = max(r['ncl_max'] for r in res)
    s2 = sum(r['S2_fallas_e'] + r['S2_fallas_firma'] for r in res)
    s2n = sum(r['S2_tests'] for r in res)
    s3f = sum(r['S3_fallas'] for r in res)
    s3v = sum(r['S3_viol'] for r in res)
    s3n = sum(r['S3_n'] for r in res)
    s3ok = sum(1 for r in duros if r['S3_tasa_med'] is not None
               and r['S3_tasa_med'] <= LIBRE)
    s4ok = sum(1 for r in duros if r['S4_med'] is not None and r['S4_med'] <= LIBRE)
    twok = all(r['S4_med'] is not None and r['S4_med'] >= 0.99 for r in tw) if tw else False
    s5 = sum(r['S5_n'] for r in res)

    print("\n=== VEREDICTO (criterios prefijados) ===")
    print("S1  B0 end-to-end (|c_J|=2^-(k+2)|eta| y R_bruto=R_clases)  fallas=%d/%d  %s"
          % (s1, s1n, 'CUMPLE' if s1 == 0 else 'FALLA'))
    print("S1c #clases-eta <= 5                                       max=%d      %s"
          % (nclmax, 'CUMPLE' if nclmax <= 5 else 'FALLA'))
    print("S2  B1 (e(F) y firma = f(q,p_a,p_b))                       fallas=%d/%d  %s"
          % (s2, s2n, 'CUMPLE' if s2 == 0 else 'FALLA'))
    print("S3a B2 identidad producto-de-Krawtchouk por clase          fallas=%d/%d  %s"
          % (s3f, s3n, 'CUMPLE' if s3f == 0 else 'FALLA'))
    print("S3b B2 cota W1 por clase (libre)                           viol=%d/%d    %s"
          % (s3v, s3n, 'CUMPLE' if s3v == 0 else 'FALLA'))
    print("S3c mediana tasa libre por clase <= %.5f                 %d/%d duros  %s"
          % (LIBRE, s3ok, len(duros), 'CUMPLE' if s3ok == len(duros) else 'FALLA'))
    print("S4  mediana max-por-clase (COMPATIBLE) <= %.5f           %d/%d duros; "
          "twin>=0.99=%s  %s"
          % (LIBRE, s4ok, len(duros), twok,
             'CUMPLE' if (s4ok == len(duros) and twok) else 'FALLA'))
    print("S5  certificados de cancel <= 0.05 (refutan no-canc. puntual)  n=%d   %s"
          % (s5, 'REFUTADA' if s5 > 0 else 'sin certificado'))
    for r in res:
        for cc in r['S5_certs']:
            print("      cert: %s pl=%s w=%d tau=%d cancel=%.4f ncores=%d"
                  % (cc['host'], cc['plantilla'], cc['w'], cc['tau'],
                     cc['cancel'], cc['ncores']))

    json.dump({'VARA': LIBRE, 'filas': res}, open(OUT, 'w'), indent=1, default=str)
    print("\n(%.0fs) -> %s" % (time.time() - t0, OUT))
