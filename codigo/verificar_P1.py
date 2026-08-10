# -*- coding: utf-8 -*-
"""
verificar_P1.py — P1 (familia LIBRE -> familia COMPATIBLE) por descomposicion L^2.

IDEA (unica que se ejecuta).  Con  C_J = sum_{R en LIBRE} w_R sigma_R(J),
 w_R = eta_{J0 u R} extendido por CERO fuera de la familia compatible y
 sigma_R = prod_{u in R} chi_{J'}(u) = +-1, se parte  w = wbar + (w - wbar):
   termino MEDIA        wbar * sum_{R en LIBRE} sigma_R   -> Teorema B (Krawtchouk exacto)
   termino FLUCTUACION  |sum_R (w_R-wbar) sigma_R| <= ||w-wbar||_2 * ||sigma||_2
y  ||sigma||_2^2 = |LIBRE|  EXACTO (sigma = +-1: no hay margen debajo del trivial).

CRITERIOS PREFIJADOS (antes de correr).  Vara = 0.94739 por vertice (TD_reparacion §4).
 P1-a  pbar := |COMPAT|/|LIBRE| esta a factor <= 2 de (2y-1)2^{-(y-1)}, y = k+3.
 P1-b  Q := ||w-wbar||_2 sqrt(|LIBRE|) / sum_R|w_R|  cumple  Q = sqrt(c2/(c1^2 pbar))
       a 1e-9 (identidad) y Q >> 1 (C-S cruda PEOR que el trivial).
 P1-c  el exponente empirico de Q en m (ajuste log-log sobre G(m,1/2)) es ~ c/2.
 P1-d  cota L^2 agregada:  (sum_J bound_J^2 / Ccal^tri)^{1/(2g)} <= 0.94739 ?
       [prediccion: FALLA por el factor Q]
 P1-e  lo que la cadena consume, medido exacto: (Ccal_w/Ccal^tri)^{1/(2g)} vs vara,
       con PISO DE FLUCTUACION 1/sqrt(L_c(J0)) reportado al lado.
 P1-f  ganancia de la agregacion sobre J0 (En-K restringido a F n F'):
       Gam := sum_{F!=F'}|g g'||K_w(t;nu)| / sum_{F!=F'}|g g'| C(nu,w)   vs
       Gam* := vara^{2g} C(k,w)/C(n,w)   (lo que haria falta).  ratio Gam/Gam*.
Salida: resultados_funsearch/verificar_P1.json
"""
import os, sys, json, math, random, itertools
from math import comb

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
from verificar_TD_cierre import (gnp, spread_host, twin_host, minimizador,
                                 pc, perfiles, plantilla, chi, kraw_g)

VARA = 0.94739
K = 5


def eta_de(Piab, w, tau):
    t1, t2 = tau & 1, (tau >> 1) & 1
    return sum(-1 if ((w * pa + t1 * pa + t2 * pb) & 1) else 1 for (pa, pb) in Piab)


def analiza(adj, m, k, a, b, c, w, tau):
    """Devuelve el aparato exacto para un (plantilla, w, tau)."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) == 0 or pc(Dm) == len(U0):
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
    if len(cores) < 40:
        return None
    n = len(U0)
    g = k - w
    Ltot = comb(n, k)
    Lib_j = comb(pc(Dm), j) * comb(n - pc(Dm), k - j)   # familia libre del estrato
    pbar = len(cores) / float(Lib_j)

    # eta por core (B0)
    gF = []
    for (F, Fm, Pi) in cores:
        Piab = tuple(sorted((pa, pb) for (pis, pa, pb, q) in Pi))
        gF.append(eta_de(Piab, w, tau))
    c1 = sum(abs(x) for x in gF) / float(len(gF))
    c2 = sum(x * x for x in gF) / float(len(gF))
    c0 = abs(sum(gF)) / float(len(gF))
    if c1 == 0:
        return None

    # ---- por J0 (|J0| = w) : Ccal_w exacto, y la cota L^2
    Ccal = Ccal_tri = 0.0
    cotaL2 = 0.0
    ratios, pisos, Qs = [], [], []
    for J0 in itertools.combinations(U0, w):
        J0m = 0
        for u in J0:
            J0m |= 1 << u
        Jp = J0m | ((1 << a) if (w % 2 == 1) else 0)
        idx = [i for i, (F, Fm, Pi) in enumerate(cores) if (Fm & J0m) == J0m]
        if not idx:
            continue
        T = 0.0
        sw = swa = sw2 = 0.0
        for i in idx:
            F, Fm, Pi = cores[i]
            s = 1
            for u in F:
                if not ((J0m >> u) & 1):
                    s *= chi(adj, u, Jp)
            T += gF[i] * s
            sw += gF[i]; swa += abs(gF[i]); sw2 += gF[i] * gF[i]
        if swa == 0:
            continue
        # familia LIBRE con este J0 y este estrato
        jr = j - pc(J0m & Dm)
        nD = pc(Dm & ~J0m); nE = n - w - nD
        if jr < 0 or jr > nD or (g - jr) > nE or (g - jr) < 0:
            continue
        L = comb(nD, jr) * comb(nE, g - jr)
        # sum_{R en LIBRE} sigma_R  (Krawtchouk exacto sobre los dos bloques)
        ND = sum(1 for u in U0 if ((Dm >> u) & 1) and not ((J0m >> u) & 1)
                 and chi(adj, u, Jp) < 0)
        NE = sum(1 for u in U0 if not ((Dm >> u) & 1) and not ((J0m >> u) & 1)
                 and chi(adj, u, Jp) < 0)
        Tlib = kraw_g(jr, ND, nD) * kraw_g(g - jr, NE, nE)
        wbar = sw / L
        nf2 = sw2 - L * wbar * wbar          # ||w - wbar||_2^2 sobre la familia libre
        nf2 = max(nf2, 0.0)
        Q = math.sqrt(nf2 * L) / swa
        bound = abs(wbar) * abs(Tlib) + math.sqrt(nf2 * L)
        Ccal += T * T
        Ccal_tri += swa * swa
        cotaL2 += bound * bound
        ratios.append(abs(T) / swa)
        pisos.append(len(idx) ** -0.5)
        Qs.append(Q)
    if not ratios or Ccal_tri <= 0:
        return None

    # ---- P1-f : ganancia de la agregacion sobre J0 (Krawtchouk sobre F n F')
    rng = random.Random(11)
    sel = rng.sample(range(len(cores)), min(len(cores), 90))
    num = den = 0.0
    for ii in range(len(sel)):
        for jj in range(ii + 1, len(sel)):
            i1, i2 = sel[ii], sel[jj]
            F1, Fm1, _ = cores[i1]; F2, Fm2, _ = cores[i2]
            inter = Fm1 & Fm2
            nu = pc(inter)
            if nu < w:
                continue
            z = 0
            for u in F1:
                if not ((Fm2 >> u) & 1):
                    z ^= adj[u]
            for u in F2:
                if not ((Fm1 >> u) & 1):
                    z ^= adj[u]
            t = pc(z & inter)
            peso = abs(gF[i1] * gF[i2])
            num += peso * abs(kraw_g(w, t, nu))
            den += peso * comb(nu, w)
    Gam = (num / den) if den > 0 else None
    Gam_est = (VARA ** (2 * g)) * comb(k, w) / comb(n, w)

    def med(xs):
        xs = sorted(xs); return xs[len(xs) // 2]

    return {'m': m, 'w': w, 'tau': tau, 'g': g, 'n': n, 'j': j,
            'ncores': len(cores), 'Lib_j': Lib_j, 'pbar': pbar,
            'pbar_pred': (2 * (k + 3) - 1) * 2.0 ** (-(k + 3 - 1)),
            'c0': c0, 'c1': c1, 'c2': c2,
            'Q_med': med(Qs), 'Q_pred': math.sqrt(c2 / (c1 * c1 * pbar)),
            'tasa_exacta': (Ccal / Ccal_tri) ** (0.5 / g),
            'tasa_cotaL2': (cotaL2 / Ccal_tri) ** (0.5 / g),
            'piso_med': med(pisos), 'ratio_med': med(ratios), 'nJ0': len(ratios),
            'Gam': Gam, 'Gam_est': Gam_est,
            'Gam_ratio': (Gam / Gam_est) if Gam else None}


def corrida(nombre, adj, m, npl=2, seed=101):
    rng = random.Random(seed)
    out = []
    vistos = set()
    it = 0
    while len(out) < npl and it < 80:
        it += 1
        t = plantilla(adj, m, rng)
        if t is None or t in vistos:
            continue
        vistos.add(t)
        r = analiza(adj, m, K, t[0], t[1], t[2], 1, 1)
        if r is None:
            continue
        r['host'] = nombre; r['plantilla'] = t
        out.append(r)
        print("  %-16s m=%2d n=%2d j=%d cores=%4d pbar=%.4f (pred %.4f) "
              "c1=%.2f c2=%.2f | Q=%.1f (pred %.1f) | tasa exacta=%.4f piso=%.4f "
              "cotaL2=%.4f | Gam/Gam*=%.3g"
              % (nombre, m, r['n'], r['j'], r['ncores'], r['pbar'], r['pbar_pred'],
                 r['c1'], r['c2'], r['Q_med'], r['Q_pred'], r['tasa_exacta'],
                 r['piso_med'], r['tasa_cotaL2'], r['Gam_ratio']), flush=True)
    return out


def main():
    print("=== verificar_P1 : descomposicion L2 (media + fluctuacion).  "
          "VARA = %.5f, k = %d, w = 1 ===\n" % (VARA, K), flush=True)
    hosts = [('G(26,1/2)', gnp(26, 2026), 26),
             ('G(28,1/2)', gnp(28, 2028), 28),
             ('G(30,1/2)', gnp(30, 2030), 30),
             ('G(32,1/2)', gnp(32, 2032), 32),
             ('spread(30)', spread_host(30, 2130), 30),
             ('twin(28)', twin_host(28, 2228), 28)]
    mm = minimizador(32)
    if mm:
        hosts.append(('minimiz(32)F=%d' % mm[1], mm[0], 32))
    res = []
    for (nom, adj, m) in hosts:
        res.extend(corrida(nom, adj, m))
    # P1-c : exponente de Q en m sobre G(m,1/2)
    pts = [(math.log(r['m']), math.log(r['Q_med'])) for r in res
           if r['host'].startswith('G(')]
    theta = None
    if len(pts) >= 3:
        xb = sum(p[0] for p in pts) / len(pts); yb = sum(p[1] for p in pts) / len(pts)
        sxy = sum((p[0] - xb) * (p[1] - yb) for p in pts)
        sxx = sum((p[0] - xb) ** 2 for p in pts)
        theta = sxy / sxx if sxx > 0 else None
    print("\nP1-c  exponente empirico de Q en m:  theta = %s   (c/2 ~ 0.26)"
          % (("%.3f" % theta) if theta else "-"))
    dst = os.path.join(BASE, 'resultados_funsearch', 'verificar_P1.json')
    json.dump({'vara': VARA, 'k': K, 'theta_Q': theta, 'filas': res},
              open(dst, 'w'), indent=1)
    print("guardado: %s" % dst)


if __name__ == '__main__':
    main()
