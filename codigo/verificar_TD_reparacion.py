# -*- coding: utf-8 -*-
"""
verificar_TD_reparacion.py — (TD): reparacion del hueco de la cadena troncal.

CONTEXTO. molienda_TD_constantes_2026-08-09.md deja (TD) probada solo para c < 1/2:
la cadena de C-S por peso da eps <= 1.36(2y-1) m^{c-1/2}/x, y falla en la ventana
(RAM) (c = 1/2+delta) por un factor m^delta * y^2. La perdida esta localizada en un
solo paso: |C_J| <= sum_F |c_J(F)| (triangular SOBRE CORES).

CONVENCION DEL PATRON (la de medir_Q.py / M2min): W(a,b) = ventana-1 deficiente en
(a,b): a !~ b, S = E u {a,b} con |E| = y-2, deg_S(a) = deg_S(b) = q y deg_S(u) = q+1
para todo u en E. Switching de R1: E = F + v, |F| = y-3 =: k, perfil pi de v sobre
P := F u {a,b} (y-1 = k+2 coordenadas). Con el par deficiente FIJO en (a,b) resulta
|Pi(F)| <= 2 (no 2y-1): (pi_a,pi_b) queda restringido por alpha+pi_a = beta+pi_b y
los pi_u quedan FORZADOS.

OBJETOS.
  U0 = V\{a,b,c};  D' = (N(a) xor N(c)) \ {a,b,c};  x = |D'|/|U0|;  xi_v = 1_{D'}(v) - x
  F_j = cores compatibles (Pi(F) != 0) con |F n D'| = j-1
  n_j(v) = #{F en F_j : v compatible con F, v no en F}
  Dev_j = sum_{F,pi} (|T_pi n D'| - x|T_pi|) = sum_v xi_v n_j(v);  M_j = x |U0| nbar
  c_J(F) = 2^{-(k+2)} sum_{pi en Pi(F)} (-1)^{<J,pi>};  C_J = sum_{F en F_j, J0 subset F} c_J(F)
  B_J = sum_{v en U0} xi_v chi_J(v);  chi_J(v) = (-1)^{|N(v) n J|}
  Bcal_w = sum_{|J0|=w, tau} B_J^2 ;  Ccal_w = sum_{|J0|=w, tau} C_J^2
  Ccal_w^tri = sum_{|J0|=w, tau} (sum_{F} |c_J(F)|)^2   (la cota de molienda)

CRITERIOS PREFIJADOS (fijados ANTES de correr; no se tocan despues).

 C-TD1  (descarte (i): espectro PLANO).  Para todo core compatible F:
        max_J |c_J(F)| = 2^{-(k+2)}|Pi(F)|  y  sum_J c_J(F)^2 = 2^{-(k+2)}|Pi(F)|.
        Tolerancia 0 (1e-12). Esperado: 0 fallas => la triangular POR J es ajustada
        y Parseval-por-core no puede ganar mas que polylog.

 C-TD2  (identidad I1, la ruta de molienda 4.3).  |Dev_j - sum_v xi_v (n_j(v)-nbar)|
        <= 1e-9 * escala.  Esperado 0 fallas.

 C-TD3  (identidad I2, pares de cores).  sum_J C_J^2 = sum_{F,F'} 2^{-(k+2)-r} M(F,F')
        con r = k - |F n F'|, M = #{(pi,pi') que coinciden en (F n F') u {a,b}}.
        Error relativo <= 1e-9. Esperado 0 fallas.

 C-TD4  (identidad I3, forma Krawtchouk por peso).
        Ccal_w = 4 * 2^{-2(k+2)} sum_{F,F'} sum_{(pi,pi') que coinciden en {a,b}} K_w(d;s),
        s = |F n F'|, d = #{u en F n F' : pi_u != pi'_u}. Error rel <= 1e-9. 0 fallas.

 C-TD5  (identidad I4, FACTORIZACION DEL SIGNO sobre los vertices del core).
        (-1)^{<J,pi>} = rho(J0) * (-1)^{w(q+1)} * (-1)^{<tau,pi>} * prod_{u en F\J0} chi_{J0}(u),
        con rho(J0) = prod_{u en J0} (-1)^{A_ua + A_ub}. Tolerancia 0. 0 fallas.

 C-TD6  (LA MEDICION DECISIVA: donde esta la perdida).  En hosts G(m,1/2):
        (a) cadena con Ccal_w EXACTO:      y * sum_w sqrt(Bcal_w Ccal_w) / M_j  <= 0.5
        (b) cadena con Ccal_w TRIANGULAR:  y * sum_w sqrt(Bcal_w Ccal_w^tri)/M_j >= 2
        Prediccion discriminante: (a) cierra y (b) no => el unico paso lossy es la
        triangular sobre cores, y la reparacion tiene que atacar ese paso y solo ese.

 C-TD7  (la ruta CV de molienda 4.3, y su limite).
        (a) G(m,1/2):        y * sqrt((1-x)/x) * CV(n_j) <= 0.5   (la ruta CV cierra)
        (b) host con SPREAD de grados: y * sqrt((1-x)/x) * CV(n_j) >= 2 (la ruta CV
            MUERE en la direccion grado: n_j(v)/nbar ~ exp(-y (p_v-pbar)^2/(2p(1-p))))
        (c) fraccion de Var(n_j) explicada por d_v (R^2 de la regresion cuadratica en
            d_v) >= 0.5 en el host con spread.
        Prediccion: la ruta CV solo puede cerrar despues de PROYECTAR fuera la
        direccion grado.

 C-TD9  (ESCALAMIENTO: la unica pregunta que las escalas alcanzables SI contestan).
        Los valores ABSOLUTOS de las cadenas no pueden cerrar a m <= 28 (el regimen
        asintotico pide nbar = m^{Theta(y)}); lo que si se mide es como CRECEN las
        perdidas con y. Prefijado, en G(m,1/2) y k = 2,3,4:
        (a) ratio_tri_exacta := cadena_triangular / cadena_exacta  CRECE con k
            (la perdida de la triangular sobre cores es exponencial en y);
        (b) ratio_exacta_restr := cadena_exacta / cadena_restringida CRECE con k
            (restringir la energia al soporte de C_J tambien vale un factor creciente).
        Ambas monotonas: k=2 < k=3 < k=4.

 C-TD10 (la DIRECCION GRADO, aislada del piso de Poisson).  Prediccion teorica:
        n_j(v)/nbar ~ exp(-y (p_v - p*)^2 / (2 p(1-p))) (el core pide ~r vecinos de v
        en F u {a,b}), o sea n_j depende de d_v EXPONENCIALMENTE en y. Promediando
        sobre muchas plantillas se separa del piso sqrt(nbar).
        Host spreadC (p_u = 0.3 + 0.4 u/(m-1), grados en ~[0.4m, 0.6m]):
        cociente max/min de la curva media n_j(v)/nbar vs d_v (bins) >= 1.3 a k=4,
        y CRECIENTE en k = 2,3,4.  Si vale, CV(n_j) = Omega(y Var(p_v)) = no o(1/y)
        para hosts con spread constante => la ruta CV NO puede cerrar sin proyectar
        fuera la direccion grado.

 C-TD8  (no-alineacion multilineal, el eslabon que queda).  Con la factorizacion I4,
        C_J = +-2^{-(k+2)} sum_{F sup J0} eta_F prod_{u en F\J0} chi_{J'}(u).
        Definimos R_align(J0) = |sum_F eta_F prod chi| / sum_F |eta_F|.
        (sz = |J0| = 1..k-1; para sz = 0 es trivialmente 1 y no se usa.)
        Criterio: mediana de R_align (sz=1) sobre los J0 con >= 6 cores <= 0.5 en G(m,1/2)
        (o sea: hay cancelacion real, no solo la trivial).

Salida: resultados_funsearch/verificar_TD_reparacion.json
"""
import json, math, random, itertools, time, os
from math import comb

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'resultados_funsearch', 'verificar_TD_reparacion.json')

# ---------------------------------------------------------------- hosts
def gnp(m, seed, p=0.5):
    rng = random.Random(seed)
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < p:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def spread_host(m, seed, lo=0.30, hi=0.70):
    """Grados con spread CONSTANTE: p_u en {lo,hi}, P(u~v) = (p_u+p_v)/2."""
    rng = random.Random(seed)
    pu = [lo if u < m // 2 else hi for u in range(m)]
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < (pu[u] + pu[v]) / 2:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def spreadC_host(m, seed, lo=0.30, hi=0.70):
    """Spread CONTINUO de grados: p_u = lo + (hi-lo) u/(m-1)."""
    rng = random.Random(seed)
    pu = [lo + (hi - lo) * u / (m - 1) for u in range(m)]
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < (pu[u] + pu[v]) / 2:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def cross_host(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for u in range(m // 2):
        for v in range(m // 2, 3 * m // 4):
            adj[u] |= 1 << v; adj[v] |= 1 << u
    for clase in (range(m // 2), range(m // 2, m)):
        for u, v in itertools.combinations(clase, 2):
            if rng.random() < 0.5:
                adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def from_hex(m, h):
    cod = int(h, 16)
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                adj[i] |= 1 << j; adj[j] |= 1 << i
            k += 1
    return adj

def minimizador(m):
    p = os.path.join(BASE, 'resultados_funsearch', 'transicion_heterogeneidad.json')
    d = json.load(open(p))
    sub = [x for x in d if x['m'] == m]
    if not sub:
        return None
    b = min(sub, key=lambda x: (x['F'], x['spread_grados']))
    return from_hex(m, b['grafo_hex']), b['F'], b['spread_grados']

# ---------------------------------------------------------------- nucleo
def pc(z):
    return bin(z).count('1')

def perfiles(adj, F, Fmask, a, b):
    """Pi(F): lista de tuplas (pi_u for u in F) + (pi_a, pi_b)."""
    alpha = pc(adj[a] & Fmask); beta = pc(adj[b] & Fmask)
    degF = [pc(adj[u] & Fmask) for u in F]
    ua = [(adj[u] >> a) & 1 for u in F]
    ub = [(adj[u] >> b) & 1 for u in F]
    out = []
    for pa in (0, 1):
        for pb in (0, 1):
            q = alpha + pa
            if beta + pb != q:
                continue
            pis = []
            ok = True
            for i in range(len(F)):
                t = q + 1 - (degF[i] + ua[i] + ub[i])
                if t not in (0, 1):
                    ok = False; break
                pis.append(t)
            if not ok:
                continue
            if sum(pis) + pa + pb != q + 1:
                continue
            out.append((tuple(pis), pa, pb, q))
    return out

def plantilla(adj, m, rng):
    """(a,b,c) valida: a!~b, c~b, c!=a,b, b en N(c)\\N(a)."""
    for _ in range(400):
        a, c = rng.sample(range(m), 2)
        if (adj[a] >> c) & 1:
            pass
        cand = adj[c] & ~adj[a] & ~((1 << a) | (1 << c))
        bs = [b for b in range(m) if (cand >> b) & 1]
        if not bs:
            continue
        b = rng.choice(bs)
        return a, b, c
    return None

def analiza(adj, m, k, a, b, c, con_energia=True, con_pares=True, min_nF=10):
    """Todo el aparato para una plantilla. k = y-3 = |F|."""
    y = k + 3
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dmask = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    nD = pc(Dmask)
    if nD == 0 or nD == len(U0):
        return None
    x = nD / len(U0)
    xi = {v: ((Dmask >> v) & 1) - x for v in U0}

    # --- cores compatibles, por estrato
    estr = {}                       # j -> lista de (F, Fmask, Pi, jD)
    for F in itertools.combinations(U0, k):
        Fmask = 0
        for u in F:
            Fmask |= 1 << u
        Pi = perfiles(adj, F, Fmask, a, b)
        if not Pi:
            continue
        j = pc(Fmask & Dmask) + 1
        estr.setdefault(j, []).append((F, Fmask, Pi))
    if not estr:
        return None
    j0 = max(estr, key=lambda j: len(estr[j]))
    cores = estr[j0]
    nF = len(cores)
    if nF < min_nF:
        return None

    esc = 2.0 ** (-(k + 2))

    # --- n_j(v), Dev_j, M_j  (n_j real: v no en F)   +   ntil (v libre, para Fourier)
    n = {v: 0 for v in U0}
    ntil = {v: 0 for v in U0}
    for (F, Fmask, Pi) in cores:
        P = list(F) + [a, b]
        for (pis, pa, pb, q) in Pi:
            tgt = 0
            msk = 0
            for i, u in enumerate(P):
                msk |= 1 << u
                if (list(pis) + [pa, pb])[i]:
                    tgt |= 1 << u
            for v in U0:
                if (adj[v] & msk) == tgt:
                    ntil[v] += 1
                    if not (Fmask >> v) & 1:
                        n[v] += 1
    nbar = sum(n.values()) / len(U0)
    ntilbar = sum(ntil.values()) / len(U0)
    Dev = sum(xi[v] * n[v] for v in U0)
    Devtil = sum(xi[v] * ntil[v] for v in U0)
    Mj = x * len(U0) * nbar
    if Mj <= 0:
        return None
    idI1 = abs(Dev - sum(xi[v] * (n[v] - nbar) for v in U0))
    var = sum((n[v] - nbar) ** 2 for v in U0) / len(U0)
    CV = math.sqrt(var) / nbar if nbar > 0 else float('nan')

    # --- R^2 de n_j(v) contra d_v (cuadratica)
    dv = [pc(adj[v]) for v in U0]
    nv = [n[v] for v in U0]
    R2 = regresion_R2(dv, nv)

    res = {'m': m, 'k': k, 'y': y, 'a': a, 'b': b, 'c': c, 'x': round(x, 4),
           'j': j0, 'nF': nF, 'nbar': nbar, 'Mj': Mj,
           'eps_real': abs(Dev) / Mj if Mj > 0 else None,
           'eps_real_til': abs(Devtil) / Mj if Mj > 0 else None,
           'CV': CV, 'cota_CV': math.sqrt((1 - x) / x) * CV,
           'R2_grado': R2, 'idI1': idI1, '_n': n}

    # --- coeficientes c_J(F), C_J, y espectro plano (C-TD1)
    fallas1 = 0
    Chat = {}          # (J0 frozenset, tau) -> C_J
    Ctri = {}          # triangular
    for (F, Fmask, Pi) in cores:
        P = list(F) + [a, b]
        vecs = [tuple(list(pis) + [pa, pb]) for (pis, pa, pb, q) in Pi]
        mx = 0.0; sq = 0.0
        for sub in range(1 << (k + 2)):
            s = 0
            for pv in vecs:
                par = 0
                for i in range(k + 2):
                    if (sub >> i) & 1:
                        par ^= pv[i]
                s += -1 if par else 1
            cJ = esc * s
            mx = max(mx, abs(cJ)); sq += cJ * cJ
            if cJ == 0.0:
                continue
            J0 = frozenset(P[i] for i in range(k) if (sub >> i) & 1)
            tau = ((sub >> k) & 1) | (((sub >> (k + 1)) & 1) << 1)
            key = (J0, tau)
            Chat[key] = Chat.get(key, 0.0) + cJ
            Ctri[key] = Ctri.get(key, 0.0) + abs(cJ)
        if abs(mx - esc * len(vecs)) > 1e-12 or abs(sq - esc * len(vecs)) > 1e-12:
            fallas1 += 1
    res['C_TD1_fallas'] = fallas1

    # --- I2 / I3 : pares de cores
    if con_pares and nF <= 1200:
        sumC2 = sum(v * v for v in Chat.values())
        tot = 0.0
        Cw_par = [0.0] * (k + 1)
        for i1 in range(nF):
            F1, m1, P1 = cores[i1]
            s1 = set(F1)
            for i2 in range(nF):
                F2, m2, P2 = cores[i2]
                inter = s1 & set(F2)
                s = len(inter); r = k - s
                M = 0
                for (p1, pa1, pb1, q1) in P1:
                    d1 = dict(zip(F1, p1))
                    for (p2, pa2, pb2, q2) in P2:
                        if pa1 != pa2 or pb1 != pb2:
                            continue
                        d2 = dict(zip(F2, p2))
                        dd = sum(1 for u in inter if d1[u] != d2[u])
                        if dd == 0:
                            M += 1
                        for w in range(0, s + 1):
                            Cw_par[w] += 4 * esc * esc * kraw(w, dd, s)
                tot += (2.0 ** (-(k + 2) - r)) * M
        res['I2_lhs'] = sumC2; res['I2_rhs'] = tot
        res['I2_err'] = abs(sumC2 - tot) / max(abs(sumC2), 1e-30)
        Cw = [0.0] * (k + 1)
        for (J0, tau), v in Chat.items():
            Cw[len(J0)] += v * v
        res['I3_err'] = max(abs(Cw[w] - Cw_par[w]) / max(abs(Cw[w]), 1e-30)
                            for w in range(k + 1))
        res['Ccal_w'] = Cw
    else:
        Cw = [0.0] * (k + 1)
        for (J0, tau), v in Chat.items():
            Cw[len(J0)] += v * v
        res['Ccal_w'] = Cw
        res['I2_err'] = None; res['I3_err'] = None

    Cwtri = [0.0] * (k + 1)
    for (J0, tau), v in Ctri.items():
        Cwtri[len(J0)] += v * v
    res['Ccal_w_tri'] = Cwtri

    # --- I4 : factorizacion del signo (C-TD5)
    f5 = 0; t5 = 0
    for (F, Fmask, Pi) in cores[:60]:
        for (pis, pa, pb, q) in Pi:
            dpi = dict(zip(F, pis))
            for sz in range(0, k + 1):
                for J0 in itertools.combinations(F, sz):
                    J0m = 0
                    for u in J0:
                        J0m |= 1 << u
                    lhs = (-1) ** (sum(dpi[u] for u in J0))
                    rho = 1
                    for u in J0:
                        rho *= (-1) ** (((adj[u] >> a) & 1) + ((adj[u] >> b) & 1))
                    prod = 1
                    for u in F:
                        if u in J0:
                            continue
                        prod *= (-1) ** pc(adj[u] & J0m)
                    rhs = rho * ((-1) ** (sz * (q + 1))) * prod
                    t5 += 1
                    if lhs != rhs:
                        f5 += 1
    res['C_TD5_fallas'] = f5; res['C_TD5_tests'] = t5

    # --- energia Bcal_w y las tres cadenas (C-TD6 + lecturas)
    if con_energia:
        sop = set()                      # J0 que aparecen (soporte de C_J)
        for (J0, tau) in Chat:
            sop.add(J0)
        Bw0 = [0.0] * (k + 1)            # energia COMPLETA, excluye J = vacio
        Bwr = [0.0] * (k + 1)            # energia RESTRINGIDA al soporte de C
        for w in range(0, k + 1):
            acc0 = 0.0; accr = 0.0
            for J0 in itertools.combinations(U0, w):
                J0m = 0
                for u in J0:
                    J0m |= 1 << u
                enSop = frozenset(J0) in sop
                for tau in range(4):
                    Jm = J0m
                    if tau & 1: Jm |= 1 << a
                    if tau & 2: Jm |= 1 << b
                    B = 0.0
                    for v in U0:
                        B += xi[v] * (-1 if pc(adj[v] & Jm) & 1 else 1)
                    if w > 0 or tau > 0:
                        acc0 += B * B
                        if enSop:
                            accr += B * B
            Bw0[w] = acc0; Bwr[w] = accr
        res['Bcal_w'] = Bw0; res['Bcal_w_restr'] = Bwr
        ch_true = sum(math.sqrt(Bw0[w] * Cw[w]) for w in range(k + 1))
        ch_tri = sum(math.sqrt(Bw0[w] * Cwtri[w]) for w in range(k + 1))
        ch_res = sum(math.sqrt(Bwr[w] * Cw[w]) for w in range(k + 1))
        res['cadena_exacta'] = ch_true / Mj
        res['cadena_triangular'] = ch_tri / Mj
        res['cadena_restringida'] = ch_res / Mj
        res['ratio_tri_exacta'] = ch_tri / ch_true if ch_true > 0 else None
        res['ratio_exacta_restr'] = ch_true / ch_res if ch_res > 0 else None
        res['ratio_CS'] = (ch_res / abs(Devtil)) if Devtil != 0 else None

    # --- C-TD8 : no-alineacion multilineal (sz = 1 .. k-1)
    res['R_align'] = {}
    for sz in range(1, k):
        porJ0 = {}
        for (F, Fmask, Pi) in cores:
            for J0 in itertools.combinations(F, sz):
                J0m = 0
                for u in J0:
                    J0m |= 1 << u
                Jp = J0m if sz % 2 == 0 else (J0m | (1 << a))
                prod = 1
                for u in F:
                    if u in J0:
                        continue
                    prod *= (-1 if pc(adj[u] & Jp) & 1 else 1)
                eta = 0
                for (pis, pa, pb, q) in Pi:
                    eta += (-1) ** (sz * pa)
                porJ0.setdefault(J0, [0.0, 0.0])
                porJ0[J0][0] += eta * prod
                porJ0[J0][1] += abs(eta)
        al = sorted(abs(s) / t for (s, t) in porJ0.values() if t >= 6)
        res['R_align'][sz] = {'n': len(al),
                              'mediana': al[len(al) // 2] if al else None,
                              'max': al[-1] if al else None}
    r1 = res['R_align'].get(1, {}).get('mediana')
    res['R_align_mediana'] = r1
    return res

def kraw(w, d, s):
    return sum((-1) ** i * comb(d, i) * comb(s - d, w - i) for i in range(0, w + 1))

def regresion_R2(xs, ys):
    n = len(xs)
    if n < 5:
        return None
    mx = sum(xs) / n
    X = [[1.0, xi - mx, (xi - mx) ** 2] for xi in xs]
    # minimos cuadrados 3x3
    A = [[sum(X[i][r] * X[i][cc] for i in range(n)) for cc in range(3)] for r in range(3)]
    bb = [sum(X[i][r] * ys[i] for i in range(n)) for r in range(3)]
    try:
        co = solve3(A, bb)
    except Exception:
        return None
    my = sum(ys) / n
    sst = sum((yy - my) ** 2 for yy in ys)
    sse = sum((ys[i] - sum(co[r] * X[i][r] for r in range(3))) ** 2 for i in range(n))
    return 1 - sse / sst if sst > 0 else None

def solve3(A, b):
    import copy
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for i in range(3):
        p = max(range(i, 3), key=lambda r: abs(M[r][i]))
        if abs(M[p][i]) < 1e-12:
            raise ValueError
        M[i], M[p] = M[p], M[i]
        for r in range(3):
            if r == i:
                continue
            f = M[r][i] / M[i][i]
            for cc in range(i, 4):
                M[r][cc] -= f * M[i][cc]
    return [M[i][3] / M[i][i] for i in range(3)]

# ---------------------------------------------------------------- main
def corrida(nombre, adj, m, k, npl, seed, con_energia=True, con_pares=True):
    rng = random.Random(seed)
    out = []
    vistos = set()
    intentos = 0
    while len(out) < npl and intentos < 60 * npl:
        intentos += 1
        t = plantilla(adj, m, rng)
        if t is None or t in vistos:
            continue
        vistos.add(t)
        r = analiza(adj, m, k, *t, con_energia=con_energia, con_pares=con_pares)
        if r is None:
            continue
        r['host'] = nombre
        r.pop('_n', None)
        out.append(r)
    return out

def med(xs):
    xs = sorted(v for v in xs if v is not None)
    return xs[len(xs) // 2] if xs else None

if __name__ == '__main__':
    t0 = time.time()
    todo = []
    print("=== FASE 1: identidades exactas (C-TD1..C-TD5), m chico, pares completos ===",
          flush=True)
    for (nom, adj, m, k) in [('G(18,1/2)', gnp(18, 11), 18, 2),
                             ('G(20,1/2)', gnp(20, 12), 20, 2),
                             ('G(22,1/2)', gnp(22, 13), 22, 3),
                             ('spread(20)', spread_host(20, 14), 20, 2),
                             ('cross(20)', cross_host(20, 15), 20, 2)]:
        rs = corrida(nom, adj, m, k, 6, 100 + m, con_energia=True, con_pares=True)
        for r in rs:
            todo.append(r)
        if rs:
            print(f"  {nom:12s} k={k} pl={len(rs):2d} "
                  f"C-TD1 fallas={sum(r['C_TD1_fallas'] for r in rs)} "
                  f"C-TD5 fallas={sum(r['C_TD5_fallas'] for r in rs)}/"
                  f"{sum(r['C_TD5_tests'] for r in rs)} "
                  f"I1={max(r['idI1'] for r in rs):.2e} "
                  f"I2={max(r['I2_err'] for r in rs if r['I2_err'] is not None):.2e} "
                  f"I3={max(r['I3_err'] for r in rs if r['I3_err'] is not None):.2e}",
                  flush=True)

    print("\n=== FASE 2: cadena exacta vs triangular, y la ruta CV (C-TD6..C-TD8) ===",
          flush=True)
    hosts2 = [('G(24,1/2)', gnp(24, 21), 24, 3),
              ('G(28,1/2)', gnp(28, 22), 28, 3),
              ('spread(24)', spread_host(24, 23), 24, 3),
              ('spread(28)', spread_host(28, 24), 28, 3),
              ('cross(28)', cross_host(28, 25), 28, 3)]
    mm = minimizador(28)
    if mm:
        hosts2.append(('minimizador(28) F=%d' % mm[1], mm[0], 28, 3))
    fase2 = []
    for (nom, adj, m, k) in hosts2:
        rs = corrida(nom, adj, m, k, 8, 200 + m, con_energia=True, con_pares=False)
        for r in rs:
            todo.append(r); fase2.append(r)
        if rs:
            y = k + 3
            print(f"  {nom:22s} pl={len(rs)} "
                  f"y*cadena_exacta={y*med([r['cadena_exacta'] for r in rs]):.3f}  "
                  f"y*cadena_tri={y*med([r['cadena_triangular'] for r in rs]):.3f}  "
                  f"y*cotaCV={y*med([r['cota_CV'] for r in rs]):.3f}  "
                  f"CV={med([r['CV'] for r in rs]):.4f}  "
                  f"R2grado={med([r['R2_grado'] for r in rs]):.3f}  "
                  f"eps_real={med([r['eps_real'] for r in rs]):.4f}  "
                  f"Ralign={med([r['R_align_mediana'] for r in rs])}", flush=True)

    print("\n=== FASE 3: escalamiento en y (k = 2,3,4) — C-TD9 ===", flush=True)
    esc3 = {}
    for (nom, mk) in [('G(24,1/2)', 24), ('spread(24)', 24)]:
        adj = gnp(24, 31) if nom.startswith('G') else spread_host(24, 32)
        for k in (2, 3, 4):
            rs = corrida(nom, adj, mk, k, 5, 300 + k, con_energia=True, con_pares=False)
            for r in rs:
                todo.append(r)
            if rs:
                y = k + 3
                esc3[(nom, k)] = (med([r['ratio_tri_exacta'] for r in rs]),
                                  med([r['ratio_exacta_restr'] for r in rs]))
                print(f"  {nom:12s} k={k} y={y} CV={med([r['CV'] for r in rs]):.4f} "
                      f"y*cotaCV={y*med([r['cota_CV'] for r in rs]):.3f} "
                      f"R2grado={med([r['R2_grado'] for r in rs]):.3f} "
                      f"eps_real={med([r['eps_real'] for r in rs]):.5f} "
                      f"tri/exacta={esc3[(nom,k)][0]:.3f} "
                      f"exacta/restr={esc3[(nom,k)][1]:.3f} "
                      f"CS_loss={med([r['ratio_CS'] for r in rs]):.1f}", flush=True)

    print("\n=== FASE 4: la direccion grado, aislada (C-TD10) ===", flush=True)
    curvas = {}
    for (nom, adj, m) in [('spreadC(28)', spreadC_host(28, 41), 28),
                          ('G(28,1/2)', gnp(28, 42), 28),
                          ('spreadC(32)[.1,.9]', spreadC_host(32, 43, 0.10, 0.90), 32),
                          ('spreadC(32)[.3,.7]', spreadC_host(32, 43, 0.30, 0.70), 32)]:
        deg = [pc(adj[v]) for v in range(m)]
        for k in (2, 3, 4):
            rng = random.Random(500 + k)
            acc = [0.0] * m; cnt = [0] * m; npl = 0
            for _ in range(80):
                t = plantilla(adj, m, rng)
                if t is None:
                    continue
                r = analiza(adj, m, k, *t, con_energia=False, con_pares=False)
                if r is None:
                    continue
                npl += 1
                a, b, c = t
                U0 = [v for v in range(m) if v not in (a, b, c)]
                # recomputar n_j(v) barato: guardado no esta, recorremos de nuevo
                nn = r.get('_n')
                if nn is None:
                    continue
                nb = r['nbar']
                for v in U0:
                    acc[v] += nn[v] / nb; cnt[v] += 1
                if npl >= 30:
                    break
            if npl < 5:
                continue
            pares = [(deg[v], acc[v] / cnt[v]) for v in range(m) if cnt[v] > 0]
            pares.sort()
            nb_bins = 5
            L = len(pares); bins = []
            for i in range(nb_bins):
                seg = pares[i * L // nb_bins:(i + 1) * L // nb_bins]
                if seg:
                    bins.append(sum(z[1] for z in seg) / len(seg))
            if len(bins) < nb_bins or min(bins) <= 0:
                continue
            rat = max(bins) / min(bins)
            curvas[(nom, k)] = rat
            print(f"  {nom:12s} k={k} pl={npl} bins(grado creciente)="
                  f"{['%.3f' % z for z in bins]}  max/min={rat:.3f}", flush=True)
    for nom in ('spreadC(28)', 'G(28,1/2)', 'spreadC(32)[.1,.9]', 'spreadC(32)[.3,.7]'):
        vs = [curvas.get((nom, k)) for k in (2, 3, 4)]
        if all(v is not None for v in vs):
            ok = (vs[2] >= 1.3) and (vs[0] < vs[1] < vs[2])
            print(f"C-TD10 ({nom}) max/min {['%.2f' % z for z in vs]} "
                  f"(>=1.3 a k=4 y creciente)  {'CUMPLE' if ok else 'FALLA'}")

    json.dump(todo, open(OUT, 'w'), indent=1, default=str)

    # ------- veredicto
    print("\n=== VEREDICTO (criterios prefijados) ===", flush=True)
    f1 = sum(r['C_TD1_fallas'] for r in todo)
    f5 = sum(r['C_TD5_fallas'] for r in todo)
    i1 = max(r['idI1'] for r in todo)
    i2 = [r['I2_err'] for r in todo if r.get('I2_err') is not None]
    i3 = [r['I3_err'] for r in todo if r.get('I3_err') is not None]
    print(f"C-TD1 (espectro plano)     fallas={f1}          {'CUMPLE' if f1==0 else 'FALLA'}")
    print(f"C-TD2 (identidad I1)       max err={i1:.2e}    {'CUMPLE' if i1<1e-6 else 'FALLA'}")
    print(f"C-TD3 (identidad I2 pares) max err={max(i2):.2e}    {'CUMPLE' if max(i2)<1e-9 else 'FALLA'}")
    print(f"C-TD4 (identidad I3 Kraw)  max err={max(i3):.2e}    {'CUMPLE' if max(i3)<1e-9 else 'FALLA'}")
    print(f"C-TD5 (factorizacion I4)   fallas={f5}          {'CUMPLE' if f5==0 else 'FALLA'}")
    g = [r for r in fase2 if r['host'].startswith('G(')]
    s = [r for r in fase2 if r['host'].startswith('spread')]
    if g:
        ya = (g[0]['k'] + 3)
        a6 = ya * med([r['cadena_exacta'] for r in g])
        b6 = ya * med([r['cadena_triangular'] for r in g])
        print(f"C-TD6a (cadena exacta)     {a6:.3f} <= 0.5?   {'CUMPLE' if a6<=0.5 else 'FALLA'}")
        print(f"C-TD6b (cadena triangular) {b6:.3f} >= 2?     {'CUMPLE' if b6>=2 else 'FALLA'}")
        a7 = ya * med([r['cota_CV'] for r in g])
        print(f"C-TD7a (CV en G(m,1/2))    {a7:.3f} <= 0.5?   {'CUMPLE' if a7<=0.5 else 'FALLA'}")
        r8 = med([r['R_align_mediana'] for r in g])
        print(f"C-TD8 (R_align mediana)    {r8} <= 0.5?  {'CUMPLE' if (r8 is not None and r8<=0.5) else 'FALLA'}")
        print(f"  lectura: ratio tri/exacta={med([r['ratio_tri_exacta'] for r in g]):.3f}  "
              f"exacta/restr={med([r['ratio_exacta_restr'] for r in g]):.3f}  "
              f"perdida C-S={med([r['ratio_CS'] for r in g]):.1f}")
    for nom in ('G(24,1/2)', 'spread(24)'):
        vs = [esc3.get((nom, k)) for k in (2, 3, 4)]
        if all(v is not None for v in vs):
            a = [v[0] for v in vs]; b = [v[1] for v in vs]
            oka = a[0] < a[1] < a[2]; okb = b[0] < b[1] < b[2]
            print(f"C-TD9a ({nom}) tri/exacta {['%.2f'%z for z in a]} creciente? "
                  f"{'CUMPLE' if oka else 'FALLA'}")
            print(f"C-TD9b ({nom}) exacta/restr {['%.2f'%z for z in b]} creciente? "
                  f"{'CUMPLE' if okb else 'FALLA'}")
    if s:
        ys = (s[0]['k'] + 3)
        b7 = ys * med([r['cota_CV'] for r in s])
        c7 = med([r['R2_grado'] for r in s])
        print(f"C-TD7b (CV en spread)      {b7:.3f} >= 2?     {'CUMPLE' if b7>=2 else 'FALLA'}")
        print(f"C-TD7c (R2 grado spread)   {c7:.3f} >= 0.5?   {'CUMPLE' if c7>=0.5 else 'FALLA'}")
    # ------- tasa de cancelacion POR VERTICE = (1-kappa) empirico
    print("\n=== TASA POR VERTICE  R_align^{1/(k-w)}  (= 1-kappa empirico) ===")
    print("    umbral: kappa_min(c) = 2 - 2^{(1/2-theta)/c};  c=0.52 -> 1-kappa = 0.922")
    H = {}
    for r in todo:
        ra = r.get('R_align')
        if not ra or r['k'] != 3:
            continue
        for sz, v in ra.items():
            sz = int(sz)
            if v['mediana'] is None or v['n'] < 3:
                continue
            kw = r['k'] - sz
            H.setdefault((r['host'], sz), []).append((v['mediana'] ** (1.0 / kw),
                                                      v['max'] ** (1.0 / kw)))
    for (h, sz), vs in sorted(H.items()):
        mm = sorted(z[0] for z in vs)
        print(f"  {h:24s} sz={sz}  tasa mediana={mm[len(mm)//2]:.3f}  "
              f"tasa max={max(z[1] for z in vs):.3f}  (n plantillas={len(vs)})")
    print("  [tasa max = 1.000 => (TD-NA) NO vale punto a punto: hace falta la forma"
          " agregada + layer-cake]")
    for c in (0.50, 0.52, 0.53, 0.55, 0.60, 0.631):
        k0 = 2 - 2 ** (1 / (2 * c)); k1 = 2 - 2 ** ((0.5 - 0.01) / c)
        print(f"  c={c:.3f}  kappa_min(theta=0)={k0:.4f}  kappa_min(theta=.01)={k1:.4f}"
              f"  sesgo t de la negacion={1-k1:.3f}  t/t_boost={(1-k1)/0.134:.1f}")
    print(f"\n({time.time()-t0:.0f}s)  -> {OUT}")
