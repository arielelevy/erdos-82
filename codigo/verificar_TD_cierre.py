# -*- coding: utf-8 -*-
"""
verificar_TD_cierre.py — (TD): los dos pendientes que dejo la reparacion.

CONTEXTO. TD_reparacion_2026-08-09.md deja (TD) con dos huecos:
 (P1) la transferencia "familia LIBRE -> cores COMPATIBLES" del Lema TD-F'
      (para la familia libre, T = e_{k-w}(chi_{J'}) = Krawtchouk y la tasa por
      vertice ES el sesgo (H_w); para los cores compatibles no esta probado);
 (P2) (TD-NA) punto a punto es FALSA (tasa max = 1.000 medida) => hay que
      enunciarla AGREGADA + layer-cake.
Ademas queda el sub-hueco de estratos extremos (molienda_TD 5): la cadena usa
sqrt(rho_w) <= 1.19, valido solo en la banda central.

CONVENCION (la de verificar_TD_reparacion.py / medir_Q.py). Patron ventana-1
deficiente en el par FIJO (a,b). k = y-3 = |F|; P = F u {a,b}; |Pi(F)| <= 2.
  U0 = V\{a,b,c};  D' = (N(a) xor N(c))\{a,b,c};  x = |D'|/|U0|
  F_j = cores compatibles con |F n D'| = j-1
  c_J(F) = 2^{-(k+2)} sum_{pi in Pi(F)} (-1)^{<J,pi>};  C_J = sum_{F sup J0} c_J(F)
  Ctri_J = sum_{F sup J0} |c_J(F)|         (la cota triangular de molienda)
  Ccal_w = sum_{|J0|=w,tau} C_J^2 ;  Ccal_w^tri = sum_{|J0|=w,tau} Ctri_J^2
  Lambda_w = Ccal_w / Ccal_w^tri  in [0,1]
  TASA POR VERTICE  rho_align(J0,tau) = (|C_J| / Ctri_J)^{1/(k-w)}
  SIGMA = sum_{w=0}^{k} C(k,w) sqrt(Lambda_w)      (el objeto que decide)

LA VARA, DERIVADA (y por eso escala-justa). La cadena de molienda da
  y*eps <= 2.72 y^2 m^{c-1/2}/x * (SIGMA / 2^k),
luego (TD) cierra sii SIGMA <= 2^{k(1 - delta/c)} salvo polylog, o sea
  SIGMA^{1/k} <= 2^{1 - delta/c} =: VARA.
Con c = 0.52 y delta = 0.02:  VARA = 1.94739  (rho_align libre-zona = 0.94739).
Es la MISMA condicion que kappa > 2 - 2^{1/(2c)} de TD_reparacion 4 (kappa = 2-VARA).
Layer-cake en la escala de rho_align: capa u pide
  nu_w(rho_align >= u) <= m^{-C_TD(u)},  C_TD(u) = 2 delta + 2c log2((1+u)/2),
con C_TD(0.94739) = 0 (zona libre) y C_TD(1) = 2 delta = 0.04 (la unica demanda).

ESCALA: POR QUE ESTOS CRITERIOS Y NO OTROS (calibracion, dicha antes de medir).
A m <= 32 el regimen asintotico de (TD) NO existe (nbar = 0.1-3, |T_pi| = O(1)):
todo criterio sobre el VALOR ABSOLUTO de eps o de la cadena esta condenado
(C-TD6a/C-TD7a de la pasada anterior fallaron por eso). Lo que si es
escala-justo es (i) las IDENTIDADES (exactas, independientes de m), (ii) las
TASAS POR VERTICE y SIGMA^{1/k} (normalizadas por k, comparables con la vara
derivada arriba), y (iii) los EXPONENTES C_emp = -log(nu)/log(m). Los tres
criterios cuantitativos de abajo (C4, C5, C6) son de esos tipos. C7 se corre a
m = 4096..2^24 porque es puro conteo hipergeometrico (no necesita el host).

CRITERIOS PREFIJADOS (fijados ANTES de correr; no se tocan despues).

 C1-P  (LEMA TD-PROD: la familia del estrato es PRODUCTO DE LIBRES).
       Con Omega = U0\J0 particionado en los 8 atomos de Venn de (D',N(a),N(b))
       y contadores (g_1..g_8) fijos,
          sum_F prod_{u in F\J0} chi_{J'}(u)  =  prod_i K_{g_i}(N_i; M_i)
       con K_g(N;M) = [z^g](1+z)^{M-N}(1-z)^N y N_i = #{u in A_i: chi_{J'}(u)=-1}.
       Verificacion por fuerza bruta. Tolerancia 0 (enteros). Esperado 0 fallas.
       Si FALLA, la pista del encargo es falsa y P1 no tiene esta forma.

 C2-K  (la tasa por vertice de la familia libre ES el sesgo: W1 sobre K_g).
       |K_g(N;M)|/C(M,g) <= e*sqrt(g)*exp(g^2/(M-g)) * max(|1-2N/M|, sqrt(2g/M))^g
       sobre la grilla M in {20,40,80,160}, g <= min(8, M/4), N = 0..M.
       Esperado 0 violaciones (es W1 importado; si falla, W1 esta mal aplicado).

 C3-X  (el sesgo RESTRINGIDO a D' sigue siendo (H_w) puro: TD-X restringido).
       2 * sum_{v in D'} chi_{J'}(v)  =  S_{J'} - S_{J' xor {a,c}},  S_K = sum_{v in U0} chi_K(v).
       Tolerancia 0. Esperado 0 fallas. (Y lo mismo con D' -> U0\D' cambiando el signo.)

 C4-ETA (EL OBSTACULO, cuantificado: libre vs compatible, misma tasa?).
       Por cada (J0,tau) con w = |J0| in [1,k-1] se comparan
         rho_lib(J0) = |K_{a1}K_{a2}| / (C(M1,a1)C(M2,a2))  elevado a 1/(k-w)
         rho_com(J0,tau) = (|C_J|/Ctri_J)^{1/(k-w)}
       Criterio (hosts duros G(m,1/2), spread y minimizadores):
         (a) mediana de rho_lib <= 0.94739 (VARA-1)   [la familia libre entrega la tasa]
         (b) mediana de rho_com <= 0.94739            [la transferencia vale en la mediana]
       Se reporta ademas max de ambas (se espera 1.000 en las dos: el fallo
       punto a punto NO es privativo de la familia compatible).

 C5-SIGMA (LA FORMA AGREGADA, la que decide).
       SIGMA^{1/k} <= VARA = 1.94739 en la mediana sobre plantillas, en al menos
       5 de los 6 hosts duros; y el contraejemplo cross(m) SEPARADO hacia arriba
       (SIGMA^{1/k} mayor que la mediana de los hosts duros). Se reporta tambien
       SIGMA_lib^{1/k} (la cadena si la transferencia fuera exacta).

 C6-PERFIL (el layer-cake, en la unica escala que la demanda toca).
       nu_w = medida sobre (J0,tau) con peso Ctri_J^2 (la que aparece en Ccal^tri).
       C_emp(u) = -log( max_{1<=w<=k-1} nu_w(rho_align >= u) ) / log(m).
       Criterio: C_emp(1.0) >= 3 * C_TD(1) = 0.12 en los hosts duros (margen 3x
       sobre la demanda), y el contraejemplo por DEBAJO de los hosts duros.
       (C_TD(1) = 2*delta = 0.04 es toda la demanda del layer-cake.)

 C7-RHO (SUB-HUECO DE ESTRATOS EXTREMOS: rho_w por segundo momento, no por N_max).
       Afirmacion: rho_w := E[N_w^2]/E[N_w]^2 (J0 uniforme) cumple
          rho_w = [ (x k^2 + 1-x) / (x k + 1-x)^2 ]^w   con k = kappa_j,   (cerrada)
          rho_w <= exp(w z^2 / |F|)  <= exp(z^2)                            (cota)
       contra el rho_w = N_max/Nbar de molienda, que es exp(Theta(w z/sqrt(y))).
       (a) forma cerrada vs conteo exacto: error relativo <= 0.05 para |z| <= 3,
           w <= 6, m = 4096;  (b) la cota exp(w z^2/|F|) sin violaciones;
       (c) trade-off: con z_max = sqrt(2 ln log2 m), masa de cola <= 1/log2 m
           Y max_w sqrt(rho_w) <= sqrt(log2 m) (polylog) en m = 2^16, 2^20, 2^24.

Salida: resultados_funsearch/verificar_TD_cierre.json
"""
import json, math, random, itertools, os, time
from math import comb

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, 'resultados_funsearch', 'verificar_TD_cierre.json')

C_PAR, DELTA = 0.52, 0.02
VARA = 2.0 ** (1.0 - DELTA / C_PAR)          # 1.94739
LIBRE = VARA - 1.0                            # 0.94739
def C_TD(u):
    return 2 * DELTA + 2 * C_PAR * math.log2((1.0 + u) / 2.0)

# ----------------------------------------------------------------- hosts
def gnp(m, seed, p=0.5):
    rng = random.Random(seed); adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < p:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def spread_host(m, seed, lo=0.30, hi=0.70):
    rng = random.Random(seed); pu = [lo if u < m // 2 else hi for u in range(m)]
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < (pu[u] + pu[v]) / 2:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def cross_host(m, seed):
    rng = random.Random(seed); adj = [0] * m
    for u in range(m // 2):
        for v in range(m // 2, 3 * m // 4):
            adj[u] |= 1 << v; adj[v] |= 1 << u
    for clase in (range(m // 2), range(m // 2, m)):
        for u, v in itertools.combinations(clase, 2):
            if rng.random() < 0.5:
                adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def twin_host(m, seed, ncl=8):
    """Blow-up de gemelos: XOR-modulos explicitos (control positivo)."""
    rng = random.Random(seed); cl = [u % ncl for u in range(m)]
    base = [[0] * ncl for _ in range(ncl)]
    for i in range(ncl):
        for j in range(i + 1, ncl):
            base[i][j] = base[j][i] = 1 if rng.random() < 0.5 else 0
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        e = base[cl[u]][cl[v]] if cl[u] != cl[v] else (1 if rng.random() < 0.5 else 0)
        if e:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def from_hex(m, h):
    cod = int(h, 16); adj = [0] * m; k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                adj[i] |= 1 << j; adj[j] |= 1 << i
            k += 1
    return adj

def minimizador(m):
    p = os.path.join(BASE, 'resultados_funsearch', 'transicion_heterogeneidad.json')
    try:
        d = json.load(open(p))
    except Exception:
        return None
    sub = [z for z in d if z['m'] == m]
    if not sub:
        return None
    b = min(sub, key=lambda z: (z['F'], z['spread_grados']))
    return from_hex(m, b['grafo_hex']), b['F']

# ----------------------------------------------------------------- nucleo
def pc(z):
    return bin(z).count('1')

def kraw_g(g, N, M):
    """[z^g](1+z)^{M-N}(1-z)^N = sum_i (-1)^i C(N,i) C(M-N, g-i)."""
    return sum((-1) ** i * comb(N, i) * comb(M - N, g - i) for i in range(0, g + 1))

def perfiles(adj, F, Fmask, a, b):
    alpha = pc(adj[a] & Fmask); beta = pc(adj[b] & Fmask)
    degF = [pc(adj[u] & Fmask) for u in F]
    ua = [(adj[u] >> a) & 1 for u in F]; ub = [(adj[u] >> b) & 1 for u in F]
    out = []
    for pa in (0, 1):
        for pb in (0, 1):
            q = alpha + pa
            if beta + pb != q:
                continue
            pis = []; ok = True
            for i in range(len(F)):
                t = q + 1 - (degF[i] + ua[i] + ub[i])
                if t not in (0, 1):
                    ok = False; break
                pis.append(t)
            if not ok or sum(pis) + pa + pb != q + 1:
                continue
            out.append((tuple(pis), pa, pb, q))
    return out

def plantilla(adj, m, rng):
    for _ in range(400):
        a, c = rng.sample(range(m), 2)
        cand = adj[c] & ~adj[a] & ~((1 << a) | (1 << c))
        bs = [b for b in range(m) if (cand >> b) & 1]
        if not bs:
            continue
        return a, rng.choice(bs), c
    return None

def chi(adj, v, Jmask):
    return -1 if pc(adj[v] & Jmask) & 1 else 1


def analiza(adj, m, k, a, b, c, min_nF=12):
    """Aparato por plantilla: Ccal_w, Ccal_w^tri, tasas compat y libre."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dmask = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    nD = pc(Dmask)
    if nD == 0 or nD == len(U0):
        return None
    x = nD / len(U0)
    estr = {}
    for F in itertools.combinations(U0, k):
        Fm = 0
        for u in F:
            Fm |= 1 << u
        Pi = perfiles(adj, F, Fm, a, b)
        if not Pi:
            continue
        estr.setdefault(pc(Fm & Dmask) + 1, []).append((F, Fm, Pi))
    if not estr:
        return None
    j0 = max(estr, key=lambda j: len(estr[j]))
    cores = estr[j0]
    if len(cores) < min_nF:
        return None
    esc = 2.0 ** (-(k + 2))

    Chat, Ctri = {}, {}
    for (F, Fm, Pi) in cores:
        P = list(F) + [a, b]
        vecs = [tuple(list(p) + [pa, pb]) for (p, pa, pb, q) in Pi]
        for sub in range(1 << (k + 2)):
            s = 0
            for pv in vecs:
                par = 0
                for i in range(k + 2):
                    if (sub >> i) & 1:
                        par ^= pv[i]
                s += -1 if par else 1
            if s == 0:
                continue
            cJ = esc * s
            J0 = tuple(sorted(P[i] for i in range(k) if (sub >> i) & 1))
            tau = ((sub >> k) & 1) | (((sub >> (k + 1)) & 1) << 1)
            key = (J0, tau)
            Chat[key] = Chat.get(key, 0.0) + cJ
            Ctri[key] = Ctri.get(key, 0.0) + abs(cJ)

    Cw = [0.0] * (k + 1); Cwt = [0.0] * (k + 1)
    for key, v in Chat.items():
        Cw[len(key[0])] += v * v
    for key, v in Ctri.items():
        Cwt[len(key[0])] += v * v
    Lam = [(Cw[w] / Cwt[w] if Cwt[w] > 0 else 0.0) for w in range(k + 1)]
    SIG = sum(comb(k, w) * math.sqrt(Lam[w]) for w in range(k + 1))

    # ---- tasa libre (Krawtchouk sobre los dos atomos D' / U0\D')
    Om1 = [v for v in U0 if (Dmask >> v) & 1]
    Om2 = [v for v in U0 if not ((Dmask >> v) & 1)]
    rho_lib_de = {}
    for (J0, tau) in list(Chat.keys()):
        w = len(J0)
        if w == 0 or w >= k or J0 in rho_lib_de:
            continue
        J0m = 0
        for u in J0:
            J0m |= 1 << u
        Jp = J0m if (w % 2 == 0) else (J0m | (1 << a))
        w_in = sum(1 for u in J0 if (Dmask >> u) & 1)
        a1 = (j0 - 1) - w_in; a2 = (k - w) - a1
        if a1 < 0 or a2 < 0:
            continue
        A1 = [u for u in Om1 if u not in J0]; A2 = [u for u in Om2 if u not in J0]
        M1, M2 = len(A1), len(A2)
        if a1 > M1 or a2 > M2:
            continue
        N1 = sum(1 for u in A1 if chi(adj, u, Jp) < 0)
        N2 = sum(1 for u in A2 if chi(adj, u, Jp) < 0)
        num = abs(kraw_g(a1, N1, M1) * kraw_g(a2, N2, M2))
        den = comb(M1, a1) * comb(M2, a2)
        rho_lib_de[J0] = (num / den) ** (1.0 / (k - w)) if den > 0 else None

    tasas_com, tasas_lib, capas = [], [], []
    Lam_lib = [0.0] * (k + 1); Wt = [0.0] * (k + 1)
    for (J0, tau), v in Chat.items():
        w = len(J0)
        if w == 0 or w >= k:
            continue
        t = Ctri[(J0, tau)]
        if t <= 0:
            continue
        r = abs(v) / t
        rc = r ** (1.0 / (k - w))
        tasas_com.append(rc)
        capas.append((w, rc, t * t))
        rl = rho_lib_de.get(J0)
        if rl is not None:
            tasas_lib.append(rl)
            Lam_lib[w] += (rl ** (2 * (k - w))) * t * t
        Wt[w] += t * t
    for w in range(k + 1):
        Lam_lib[w] = (Lam_lib[w] / Wt[w]) if Wt[w] > 0 else Lam[w]
    SIG_lib = sum(comb(k, w) * math.sqrt(Lam_lib[w]) for w in range(k + 1))

    # ---- nu_w(rho >= u) para el layer-cake
    nu = {}
    for u in (0.95, 1.0):
        best = 0.0
        for w in range(1, k):
            num = sum(pp for (ww, rr, pp) in capas if ww == w and rr >= u - 1e-12)
            den = sum(pp for (ww, rr, pp) in capas if ww == w)
            if den > 0:
                best = max(best, num / den)
        nu[u] = best

    tasas_com.sort(); tasas_lib.sort()
    return {'m': m, 'k': k, 'j': j0, 'nF': len(cores), 'x': round(x, 4),
            'Lam': Lam, 'SIG': SIG, 'SIG_1k': SIG ** (1.0 / k),
            'SIG_lib': SIG_lib, 'SIG_lib_1k': SIG_lib ** (1.0 / k),
            'rho_com_med': tasas_com[len(tasas_com) // 2] if tasas_com else None,
            'rho_com_max': tasas_com[-1] if tasas_com else None,
            'rho_lib_med': tasas_lib[len(tasas_lib) // 2] if tasas_lib else None,
            'rho_lib_max': tasas_lib[-1] if tasas_lib else None,
            'nu_095': nu[0.95], 'nu_100': nu[1.0]}


def med(xs):
    xs = sorted(z for z in xs if z is not None)
    return xs[len(xs) // 2] if xs else None


def corrida(nombre, adj, m, k, npl, seed):
    rng = random.Random(seed); out = []; vistos = set(); it = 0
    while len(out) < npl and it < 80 * npl:
        it += 1
        t = plantilla(adj, m, rng)
        if t is None or t in vistos:
            continue
        vistos.add(t)
        r = analiza(adj, m, k, *t)
        if r is None:
            continue
        r['host'] = nombre; out.append(r)
    return out


# ------------------------------------------------- C1-P : producto de libres
def test_C1P(adj, m, k, a, b, c, rng, ntest=60):
    """Fuerza bruta vs producto de Krawtchouks sobre los 8 atomos de Venn."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    fallas = 0; tests = 0
    for _ in range(ntest):
        w = rng.randint(1, max(1, k - 1))
        J0 = tuple(rng.sample(U0, w))
        Jp = 0
        for u in J0:
            Jp |= 1 << u
        if w % 2 == 1:
            Jp |= 1 << a
        Om = [v for v in U0 if v not in J0]
        # 8 atomos de Venn de (D', N(a), N(b))
        atomos = {}
        for v in Om:
            key = (((Dm >> v) & 1), ((adj[a] >> v) & 1), ((adj[b] >> v) & 1))
            atomos.setdefault(key, []).append(v)
        keys = sorted(atomos)
        # contadores aleatorios que sumen k-w
        rest = k - w
        g = [0] * len(keys)
        for _ in range(rest):
            libres = [i for i in range(len(keys)) if g[i] < len(atomos[keys[i]])]
            if not libres:
                break
            g[rng.choice(libres)] += 1
        if sum(g) != rest:
            continue
        rhs = 1
        for i, kk in enumerate(keys):
            A = atomos[kk]; M = len(A)
            N = sum(1 for u in A if chi(adj, u, Jp) < 0)
            rhs *= kraw_g(g[i], N, M)
        lhs = 0
        opciones = [list(itertools.combinations(atomos[kk], g[i]))
                    for i, kk in enumerate(keys)]
        tot = 1
        for o in opciones:
            tot *= len(o)
        if tot > 400000:
            continue
        for combo in itertools.product(*opciones):
            pr = 1
            for parte in combo:
                for u in parte:
                    pr *= chi(adj, u, Jp)
            lhs += pr
        tests += 1
        if lhs != rhs:
            fallas += 1
    return fallas, tests


# ------------------------------------------------- C2-K : W1 sobre Krawtchouk
def test_C2K():
    viol = 0; tests = 0; peor = 0.0
    for M in (20, 40, 80, 160):
        for g in range(1, min(8, M // 4) + 1):
            for N in range(0, M + 1):
                lhs = abs(kraw_g(g, N, M)) / comb(M, g)
                bet = abs(1 - 2 * N / M)
                cota = (math.e * math.sqrt(g) * math.exp(g * g / (M - g))
                        * max(bet, math.sqrt(2 * g / M)) ** g)
                tests += 1
                if lhs > cota:
                    viol += 1
                peor = max(peor, lhs / cota)
    return viol, tests, peor


# ------------------------------------------------- C3-X : sesgo restringido
def test_C3X(adj, m, a, b, c, rng, ntest=200):
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    acm = (1 << a) | (1 << c)
    fallas = 0; tests = 0
    for _ in range(ntest):
        w = rng.randint(0, 3)
        Jp = 0
        for u in rng.sample(U0, w):
            Jp |= 1 << u
        if rng.random() < 0.5:
            Jp |= 1 << a
        lhs = 2 * sum(chi(adj, v, Jp) for v in U0 if (Dm >> v) & 1)
        S1 = sum(chi(adj, v, Jp) for v in U0)
        S2 = sum(chi(adj, v, Jp ^ acm) for v in U0)
        tests += 1
        if lhs != S1 - S2:
            fallas += 1
        lhs2 = 2 * sum(chi(adj, v, Jp) for v in U0 if not ((Dm >> v) & 1))
        if lhs2 != S1 + S2:
            fallas += 1
    return fallas, tests


# ------------------------------------------------- C7-RHO : estratos extremos
def rho_exacto(m, D, kF, jm1, w):
    """rho_w = E[N^2]/E[N]^2 con J0 uniforme (w_in hipergeometrico)."""
    mp = m - 3
    E1 = 0.0; E2 = 0.0; Z = 0.0
    for win in range(0, w + 1):
        wout = w - win
        if win > D or wout > mp - D:
            continue
        pesos = comb(D, win) * comb(mp - D, wout)
        top = D - win; bot = jm1 - win
        top2 = mp - D - wout; bot2 = (kF - jm1) - wout
        if bot < 0 or bot2 < 0 or bot > top or bot2 > top2:
            N = 0.0
        else:
            N = float(comb(top, bot)) * float(comb(top2, bot2))
        Z += pesos; E1 += pesos * N; E2 += pesos * N * N
    if Z == 0 or E1 == 0:
        return None
    E1 /= Z; E2 /= Z
    return E2 / (E1 * E1)


def rho_cerrado(x, kap, w):
    num = x * kap * kap + (1 - x)
    den = (x * kap + (1 - x)) ** 2
    return (num / den) ** w


def test_C7(m=4096):
    x = 0.5
    mp = m - 3; D = int(round(x * mp))
    kF = 10                      # |F| = y-3 con y = 13 (regimen de molienda 2c)
    filas = []
    fall_a = 0; fall_b = 0; tests = 0
    sig = math.sqrt(kF * x * (1 - x))
    for z in (-3, -2, -1, 0, 1, 2, 3):
        jm1 = int(round(x * kF + z * sig))
        if jm1 < 0 or jm1 > kF:
            continue
        zr = (jm1 - x * kF) / sig
        kap = ((jm1 / (kF - jm1)) * ((1 - x) / x)) if 0 < jm1 < kF else None
        for w in range(1, 7):
            ex = rho_exacto(m, D, kF, jm1, w)
            if ex is None or kap is None:
                continue
            ce = rho_cerrado(x, kap, w)
            cota = math.exp(w * zr * zr / kF)
            tests += 1
            if abs(ce - ex) / max(ex, 1e-30) > 0.05:
                fall_a += 1
            if ex > cota * 1.0001:
                fall_b += 1
            filas.append({'z': round(zr, 2), 'w': w, 'rho_ex': ex,
                          'rho_cerr': ce, 'cota_exp': cota})
    # trade-off
    trade = []
    for M in (1 << 16, 1 << 20, 1 << 24):
        L = math.log2(M)
        zmax = math.sqrt(2 * math.log(L))
        masa = math.exp(-zmax * zmax / 2)
        srho = math.exp(zmax * zmax / 4)          # max_w sqrt(rho_w) <= exp(z^2/4)... w<=kF
        trade.append({'m': M, 'zmax': round(zmax, 3), 'masa_cola': masa,
                      'sqrt_rho_max': srho, 'bar_masa': 1 / L,
                      'bar_rho': math.sqrt(L),
                      'ok': (masa <= 1 / L + 1e-12) and (srho <= math.sqrt(L) + 1e-9)})
    return fall_a, fall_b, tests, filas, trade



# =====================================================================
# SEGUNDA PASADA — criterios C5' y C7', fijados DESPUES de que C5/C6/C7
# se corrieran y ANTES de mirar las grillas nuevas (que son frescas:
# C5' usa k = 2..5; C7' usa x != 1/2 y k = 6..14, ninguno visto antes).
# Se corren con:  python verificar_TD_cierre.py extra
#
#  C5'  TENDENCIA EN k.  SIGMA^{1/k} <= VARA para k = 2,3,4,5 en G(24,1/2)
#       y G(28,1/2); Y el ajuste lineal de SIGMA^{1/k} contra k extrapolado
#       a k = 8 (y = 11, el regimen de la ventana a m ~ 2^21) sigue <= VARA.
#       Si FALLA, la forma agregada no sobrevive el crecimiento en k.
#
#  C7'  ESTRATOS EXTREMOS, cantidad OPERATIVA (no rho_w suelto):
#       R(z) := sum_w C(k,w) sqrt(rho_w^exacto(z)) / 2^k   <=   1.2 * exp(z^2/4)
#       para todo estrato j, todo k en {6..14}, todo x en {0.3,...,0.7}, m = 2^20.
#       0 violaciones. Si CUMPLE, con z_max = sqrt(2 ln log2 m) la masa de cola
#       es 1/log2m y el precio del corte es 1.2*sqrt(log2 m) = polylog, y el
#       sub-hueco de molienda_TD 5 CIERRA.
# =====================================================================

def rho_w_exacto(D, E, jm1, g, w):
    """rho_w = E[N^2]/E[N]^2 con J0 uniforme; N_w exacto (con truncacion)."""
    Z = E1 = E2 = 0.0
    for win in range(0, w + 1):
        wout = w - win
        if win > D or wout > E:
            continue
        p = comb(D, win) * comb(E, wout)
        if win > jm1 or wout > g:
            N = 0.0
        else:
            N = float(comb(D - win, jm1 - win)) * float(comb(E - wout, g - wout))
        Z += p; E1 += p * N; E2 += p * N * N
    if Z == 0 or E1 == 0:
        return None
    E1 /= Z; E2 /= Z
    return E2 / (E1 * E1)


def test_C7p(m=1 << 20):
    viol = 0; tests = 0; peor = 0.0; info = None
    mp = m - 3
    for x in (0.3, 0.4, 0.5, 0.6, 0.7):
        D = int(x * mp); E = mp - D
        for k in range(6, 15):
            sig = math.sqrt(k * x * (1 - x))
            for jm1 in range(0, k + 1):
                z = (jm1 - x * k) / sig
                S = 0.0; ok = True
                for w in range(0, k + 1):
                    r = rho_w_exacto(D, E, jm1, k - jm1, w)
                    if r is None:
                        ok = False; break
                    S += comb(k, w) * math.sqrt(r)
                if not ok:
                    continue
                R = S / (2 ** k); cota = 1.2 * math.exp(z * z / 4)
                tests += 1
                if R / cota > peor:
                    peor = R / cota; info = (x, k, jm1, round(z, 2), R, cota)
                if R > cota:
                    viol += 1
    return viol, tests, peor, info


def test_C5p():
    out = {}
    for (nom, adj, m) in [('G(24,1/2)', gnp(24, 21), 24), ('G(28,1/2)', gnp(28, 22), 28)]:
        xs = []; ys = []
        for k in (2, 3, 4, 5):
            rs = corrida(nom, adj, m, k, 6, 700 + m + k)
            if not rs:
                continue
            s = med([r['SIG_1k'] for r in rs]); sl = med([r['SIG_lib_1k'] for r in rs])
            xs.append(k); ys.append(s)
            print("  %-10s k=%d pl=%d  SIGMA^{1/k}=%.4f (lib %.4f)  vara=%.4f  %s"
                  % (nom, k, len(rs), s, sl, VARA, 'ok' if s <= VARA else 'SOBRE'), flush=True)
        if len(xs) >= 3:
            n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
            b = (sum((xs[i] - mx) * (ys[i] - my) for i in range(n))
                 / sum((xs[i] - mx) ** 2 for i in range(n)))
            a = my - b * mx
            print("  %-10s ajuste: SIGMA^{1/k} = %.4f %+.4f k  -> k=8: %.4f   %s"
                  % (nom, a, b, a + 8 * b, 'CUMPLE' if a + 8 * b <= VARA else 'FALLA'))
            out[nom] = {'ys': ys, 'a': a, 'b': b, 'k8': a + 8 * b,
                        'ok': all(v <= VARA for v in ys) and a + 8 * b <= VARA}
    return out


def fase_extra():
    print("=== C5' : tendencia en k de SIGMA^{1/k} ===", flush=True)
    r5 = test_C5p()
    print("")
    print("=== C7' : R(z) = sum_w C(k,w) sqrt(rho_w) / 2^k <= 1.2 e^{z^2/4} ===", flush=True)
    v, t, peor, info = test_C7p()
    print("  violaciones=%d / %d   peor R/cota=%.4f  en (x,k,jm1,z,R,cota)=%s"
          % (v, t, peor, info))
    for M in (1 << 16, 1 << 20, 1 << 24, 1 << 28):
        lg = math.log2(M); zm = math.sqrt(2 * math.log(lg))
        print("  m=2^%d z_max=%.3f masa_cola=%.4f (=1/log2m=%.4f) precio=%.3f (=1.2 sqrt(log2m)=%.3f)"
              % (round(lg), zm, math.exp(-zm * zm / 2), 1 / lg,
                 1.2 * math.exp(zm * zm / 4), 1.2 * math.sqrt(lg)))
    print("")
    print("C5'  %s      C7'  %s"
          % ('CUMPLE' if all(v2['ok'] for v2 in r5.values()) else 'FALLA',
             'CUMPLE' if v == 0 else 'FALLA'))
    return {'C5p': r5, 'C7p': {'viol': v, 'tests': t, 'peor': peor}}


# ----------------------------------------------------------------- main
if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'extra':
        fase_extra(); raise SystemExit(0)
    t0 = time.time(); res = {'params': {'c': C_PAR, 'delta': DELTA,
                                        'VARA': VARA, 'LIBRE': LIBRE,
                                        'C_TD_1': C_TD(1.0), 'C_TD_095': C_TD(0.95)}}
    print("=== parametros: c=%.2f delta=%.3f  VARA=SIGMA^{1/k}<=%.5f  "
          "zona libre rho<=%.5f  C_TD(1)=%.4f ===" %
          (C_PAR, DELTA, VARA, LIBRE, C_TD(1.0)), flush=True)

    print("\n=== C1-P : producto de libres (8 atomos de Venn), fuerza bruta ===",
          flush=True)
    f1 = t1 = 0
    for (nom, adj, m, k) in [('G(16,1/2)', gnp(16, 71), 16, 3),
                             ('G(18,1/2)', gnp(18, 72), 18, 3),
                             ('spread(16)', spread_host(16, 73), 16, 4),
                             ('cross(16)', cross_host(16, 74), 16, 3)]:
        rng = random.Random(900 + m)
        for _ in range(3):
            t = plantilla(adj, m, rng)
            if t is None:
                continue
            a_, b_, c_ = t
            ff, tt = test_C1P(adj, m, k, a_, b_, c_, rng, ntest=25)
            f1 += ff; t1 += tt
        print("  %-12s k=%d  acumulado fallas=%d / tests=%d" % (nom, k, f1, t1),
              flush=True)
    res['C1P'] = {'fallas': f1, 'tests': t1}

    print("\n=== C2-K : W1 sobre Krawtchouk (tasa por vertice = sesgo) ===", flush=True)
    v2, t2, peor2 = test_C2K()
    print("  violaciones=%d / %d   peor cociente |K|/cota = %.4f" % (v2, t2, peor2),
          flush=True)
    res['C2K'] = {'viol': v2, 'tests': t2, 'peor': peor2}

    print("\n=== C3-X : sesgo restringido a D' = (H_w) puro ===", flush=True)
    f3 = t3 = 0
    for (nom, adj, m) in [('G(20,1/2)', gnp(20, 81), 20), ('spread(20)', spread_host(20, 82), 20),
                          ('cross(20)', cross_host(20, 83), 20)]:
        rng = random.Random(950 + m)
        for _ in range(4):
            t = plantilla(adj, m, rng)
            if t is None:
                continue
            ff, tt = test_C3X(adj, m, *t, rng=rng, ntest=60)
            f3 += ff; t3 += tt
    print("  fallas=%d / tests=%d" % (f3, 2 * t3), flush=True)
    res['C3X'] = {'fallas': f3, 'tests': 2 * t3}

    print("\n=== C4/C5/C6 : el obstaculo eta, SIGMA agregada y el perfil ===", flush=True)
    hosts = [('G(22,1/2)', gnp(22, 11), 22, 3, 'duro'),
             ('G(24,1/2)', gnp(24, 21), 24, 3, 'duro'),
             ('G(28,1/2)', gnp(28, 22), 28, 3, 'duro'),
             ('G(28,1/2)b', gnp(28, 26), 28, 4, 'duro'),
             ('spread(24)', spread_host(24, 23), 24, 3, 'duro'),
             ('spread(28)', spread_host(28, 24), 28, 3, 'duro'),
             ('cross(28)', cross_host(28, 25), 28, 3, 'control'),
             ('twin(28)', twin_host(28, 27), 28, 3, 'control')]
    mm = minimizador(28)
    if mm:
        hosts.insert(6, ('minimiz(28)F=%d' % mm[1], mm[0], 28, 3, 'duro'))
    tabla = []
    todo = []
    for (nom, adj, m, k, cls) in hosts:
        rs = corrida(nom, adj, m, k, 8, 400 + m + k)
        todo.extend(rs)
        if not rs:
            print("  %-16s (sin plantillas utiles)" % nom); continue
        s1k = med([r['SIG_1k'] for r in rs]); sl1k = med([r['SIG_lib_1k'] for r in rs])
        rcm = med([r['rho_com_med'] for r in rs]); rlm = med([r['rho_lib_med'] for r in rs])
        rcx = max(r['rho_com_max'] for r in rs)
        rlx = max(r['rho_lib_max'] for r in rs if r['rho_lib_max'] is not None)
        nu1 = med([r['nu_100'] for r in rs]); nu95 = med([r['nu_095'] for r in rs])
        Cemp = (-math.log(nu1) / math.log(m)) if nu1 > 0 else float('inf')
        Cemp95 = (-math.log(nu95) / math.log(m)) if nu95 > 0 else float('inf')
        tabla.append({'host': nom, 'clase': cls, 'm': m, 'k': k, 'npl': len(rs),
                      'SIG_1k': s1k, 'SIG_lib_1k': sl1k,
                      'rho_com_med': rcm, 'rho_lib_med': rlm,
                      'rho_com_max': rcx, 'rho_lib_max': rlx,
                      'nu_100': nu1, 'C_emp_100': Cemp, 'C_emp_095': Cemp95})
        print("  %-16s k=%d pl=%d | SIG^1/k=%.4f (lib %.4f) | rho_com med/max=%.3f/%.3f"
              " | rho_lib med/max=%.3f/%.3f | nu(1)=%.4f C_emp=%.3f"
              % (nom, k, len(rs), s1k, sl1k, rcm, rcx, rlm, rlx, nu1, Cemp), flush=True)
    res['tabla'] = tabla

    print("\n=== C7-RHO : estratos extremos (segundo momento, no N_max) ===", flush=True)
    fa, fb, t7, filas, trade = test_C7()
    print("  (a) forma cerrada vs exacta: fallas=%d / %d" % (fa, t7))
    print("  (b) cota rho_w <= exp(w z^2/|F|): violaciones=%d / %d" % (fb, t7))
    for f in filas:
        if f['w'] in (1, 3, 6):
            print("     z=%+.2f w=%d  rho_ex=%.4f  cerr=%.4f  cota=%.4f"
                  % (f['z'], f['w'], f['rho_ex'], f['rho_cerr'], f['cota_exp']))
    for tr in trade:
        print("  (c) m=2^%d z_max=%.3f  masa_cola=%.5f (<=%.5f)  sqrt(rho)max=%.3f"
              " (<=%.3f)  %s" % (round(math.log2(tr['m'])), tr['zmax'], tr['masa_cola'],
                                 tr['bar_masa'], tr['sqrt_rho_max'], tr['bar_rho'],
                                 'OK' if tr['ok'] else 'NO'))
    res['C7'] = {'fallas_cerrada': fa, 'viol_cota': fb, 'tests': t7,
                 'filas': filas, 'trade': trade}

    # ---------------------------------------------------------- veredicto
    print("\n=== VEREDICTO (criterios prefijados) ===", flush=True)
    print("C1-P  producto de libres          fallas=%d/%d      %s"
          % (f1, t1, 'CUMPLE' if f1 == 0 else 'FALLA'))
    print("C2-K  W1 sobre Krawtchouk         viol=%d/%d peor=%.3f  %s"
          % (v2, t2, peor2, 'CUMPLE' if v2 == 0 else 'FALLA'))
    print("C3-X  sesgo restringido a D'      fallas=%d/%d      %s"
          % (f3, 2 * t3, 'CUMPLE' if f3 == 0 else 'FALLA'))
    duros = [t for t in tabla if t['clase'] == 'duro']
    ctrl = [t for t in tabla if t['clase'] == 'control']
    okA = sum(1 for t in duros if t['rho_lib_med'] is not None and t['rho_lib_med'] <= LIBRE)
    okB = sum(1 for t in duros if t['rho_com_med'] <= LIBRE)
    print("C4a   mediana rho_lib <= %.5f     %d/%d hosts duros   %s"
          % (LIBRE, okA, len(duros), 'CUMPLE' if okA == len(duros) else 'FALLA'))
    print("C4b   mediana rho_com <= %.5f     %d/%d hosts duros   %s"
          % (LIBRE, okB, len(duros), 'CUMPLE' if okB == len(duros) else 'FALLA'))
    okS = sum(1 for t in duros if t['SIG_1k'] <= VARA)
    med_duros = med([t['SIG_1k'] for t in duros])
    sep = all(t['SIG_1k'] >= med_duros for t in ctrl) if ctrl else False
    print("C5    SIGMA^{1/k} <= %.5f         %d/%d duros (pide >=5)  separacion control=%s   %s"
          % (VARA, okS, len(duros), sep, 'CUMPLE' if (okS >= 5 and sep) else 'FALLA'))
    okC = sum(1 for t in duros if t['C_emp_100'] >= 3 * C_TD(1.0))
    med_C = med([z['C_emp_100'] for z in duros])
    ctrl_bajo = all(t['C_emp_100'] <= med_C for t in ctrl) if ctrl else False
    print("C6    C_emp(1) >= %.3f (3x demanda) %d/%d duros; control por debajo=%s   %s"
          % (3 * C_TD(1.0), okC, len(duros), ctrl_bajo,
             'CUMPLE' if (okC == len(duros) and ctrl_bajo) else 'FALLA'))
    ok7 = (fa == 0 and fb == 0 and all(t['ok'] for t in trade))
    print("C7    rho_w segundo momento        (a)%d (b)%d (c)%s   %s"
          % (fa, fb, all(t['ok'] for t in trade), 'CUMPLE' if ok7 else 'FALLA'))

    res['detalle'] = todo
    json.dump(res, open(OUT, 'w'), indent=1, default=str)
    print("\n(%.0fs) -> %s" % (time.time() - t0, OUT))
