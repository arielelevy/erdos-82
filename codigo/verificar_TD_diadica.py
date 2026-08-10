# -*- coding: utf-8 -*-
"""Teorema TD-DIAD: la recursion diadica de la capa mod-Q (Q = 2^j) a la capa mod-2.

CONTEXTO. TD_MOD_2026-08-10 probo la identidad exacta

    ghat1 = sum_{J subset c} (prod_{v in J} b_v)(prod_{v notin J} a_v) * S_J ,
    a_v = (1+w^{t_v})/2,  b_v = (1-w^{t_v})/2,  w = e^{2 pi i / Q},  S_J = sum_u chi_J(u)

y la acoto con |a_v| <= cos(pi/Q) y |b_v| <= 1, lo que da el rango "q < 9.5" y deja
FUERA el Q = 2^{ceil(log2 y)+1} ~ 2y que TD_DFT necesita. Esta verificacion testea la
version refinada, que usa los DOS modulos exactos

    |a_v| = |cos(theta_v)| ,  |b_v| = |sin(theta_v)| ,   theta_v = pi t_v / Q

y la observacion estructural de que las coordenadas de ORDEN 2 (t_v = Q/2) matan el
termino coherente (a_v = 0 exacto). Escribiendo c = c_2 (orden 2) u c_inf (resto),
rho = |c_inf|:

   (R1) cota refinada sin ancla:
        |ghat1|/M <= prod_v |cos th_v| + beta * prod_v (|cos th_v| + |sin th_v|)
                  <= prod_v |cos th_v| + beta * 2^{|c|/2}          (beta = max_{J != 0} |S_J|/M)

   (R2) TEOREMA TD-DIAD (ancla): si c_2 != vacio entonces
        |ghat1|/M <= prod_{v in c_inf} (|cos th_v|+|sin th_v|) * beta_ancla
                  <= 2^{rho/2} * beta_ancla ,
        beta_ancla = max_{K subset c_inf} |S_{c_2 u K}|/M     (familia (H_w) ANCLADA en c_2)
        -- sin termino coherente, sin restriccion de rango en Q.

   (R3) forma que aparece en (TD): c_2 = J' (el ancla del signo sigma_F, coeficiente
        Q/2), c_inf = {a,b} (las frecuencias l, n de alpha_F, beta_F) => rho = 2 =>
        perdida CONSTANTE 2.

CRITERIOS PREFIJADOS (fijados ANTES de correr, 2026-08-10):

  V1 IDENTIDAD + MODULOS EXACTOS.
     max |ghat1 - suma de la formula| <= 1e-9  y
     max ||a_v| - |cos th_v||, ||b_v| - |sin th_v|| <= 1e-12,  en TODAS las config.
     CUMPLE sii 0 fallas.

  V2 COTA REFINADA (R1), sin ancla.
     0 violaciones de |ghat1|/M <= prod|cos| + sum_{J!=0} prod_J|sin| prod_notJ|cos| |S_J|/M
     y 0 violaciones de la forma cerrada prod|cos| + beta*2^{|c|/2}.
     CUMPLE sii 0 violaciones sobre >= 600 configuraciones.
     (Se reporta, sin criterio: ganancia vieja/nueva y cuantas veces la cota VIEJA es
      vacua >= 1 mientras la nueva no.)

  V3 TEOREMA TD-DIAD (R2), con ancla.
     0 violaciones de |ghat1|/M <= 2^{rho/2} * beta_ancla, sobre >= 600 configuraciones,
     con Q en {8,16,32,64} (todo FUERA del rango q < 9.5 de TD_MOD).
     CUMPLE sii 0 violaciones.

  V4 FORMA TD (rho = 2).
     0 violaciones de |ghat1|/M <= 2 * beta_ancla sobre >= 400 configuraciones
     (t = Q/2 en J', dos coordenadas libres). CUMPLE sii 0 violaciones.

  V5 CONTROL NEGATIVO -- el obstaculo SIN ancla es real, con escalamiento.
     t = 1 (todas las coordenadas de orden maximo Q), Q >= 4|c|, host G(m,1/2):
       (a) mediana de |ghat1|/M >= 0.85     [prediccion: cos(pi/Q)^{|c|}]
       (b) razon R(m) := mediana(|ghat1|/M) / mediana(beta) crece por factor >= 1.7
           al pasar m: 256 -> 1024      [prediccion: sqrt(4) = 2.0]
     CUMPLE sii (a) y (b). Si CUMPLE, la respuesta a "se puede escribir el caracter de
     orden 2^s en terminos de los de orden menor con perdida polylog" es NO: la brecha
     es polinomial en m y ninguna perdida polylog la absorbe.

     JUSTIFICACION DE ESCALA (escrita ANTES de medir). El fenomeno que se testea es la
     separacion entre el sesgo coherente (independiente de m: cos(pi/Q)^{|c|}) y el piso
     mod-2 beta = Theta(m^{-1/2}). A m=256, beta ~ 0.15-0.20 (max sobre 2^{|c|}-1
     subconjuntos, ~2.5 sigma con sigma = m^{-1/2}); a m=1024, ~0.08-0.10. El sesgo
     coherente a Q=32,|c|=6 es cos(pi/32)^6 = 0.971. La razon esperada pasa de ~5 a ~10:
     la discriminante es la DEPENDENCIA EN m, no el valor absoluto -- por eso se mide en
     dos escalas y el criterio es sobre el cociente. m < 256 no sirve (beta ~ 0.3, la
     razon es ~3 y el ruido de la mediana la ensucia); m > 1024 no aporta.

  V7 LA TRAMPA DEL NIVEL 2 (ghat2) -- identificada y esquivada.
     W1-q tiene dos regimenes: el GRUESO usa solo ghat1; el FINO pide ademas
     |ghat2| <= (1-gamma)M. Al duplicar t -> 2t el ancla MUERE (2*(Q/2) = Q = 0), asi que
     el regimen fino NO esta disponible para los vectores de (TD).
       (a) DETERMINISTA: con t_a, t_b en {0, Q/2} el vector 2t es identicamente 0 =>
           |ghat2|/M = 1 EXACTO (gamma = 0, regimen fino inutilizable).
           CUMPLE sii se encuentra al menos un caso con |ghat2|/M > 1 - 1e-12.
       (b) mediana de |ghat1|/M en vectores forma-TD <= 5*m^{-1/2}
           [prediccion: <= 2*beta_ancla con beta_ancla ~ 2.2 m^{-1/2}]
           => el regimen GRUESO corre a plena potencia:
           |E| <= e sqrt(Y) exp(-Y(1-|ghat1|/M) + Y^2/(2M) + Y^2/(M-Y)),
           tasa por vertice -> e^{-1} = 0.3679.
     CUMPLE sii (a) y (b).

  V6 PERFIL DE ORDENES (reporte, sin criterio): costo de masa |cos|+|sin| por orden 2^s.
     Prediccion analitica: maximo en s = 2 (orden 4, theta = pi/4, costo sqrt(2)); orden 2
     cuesta 1 y no aporta coherencia perdida; orden alto cuesta 1 + O(2^{-s}) pero no da
     decaimiento coherente. Verifica el eco cuantitativo de "q=4 paga la sombra de la
     paridad" (R2_capas_q  2).

Uso:  python3.13 verificar_TD_diadica.py
"""
import cmath
import itertools
import math
import random
import sys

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


def twin_host(m, seed, ncl=8):
    """Blow-up de gemelos: XOR-modulos explicitos (control positivo/estructura)."""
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


def pc(z):
    return bin(z).count('1')


# ----------------------------------------------------------------- nucleo
def analizar(adj, m, c, t, Q):
    """Devuelve el dict con ghat1, todos los S_J, y las cotas vieja/nueva/ancla."""
    w = cmath.exp(2j * cmath.pi / Q)
    k = len(c)
    Om = [u for u in range(m) if u not in c]
    M = len(Om)
    # ghat1 directo
    gh = 0j
    for u in Om:
        e = 0
        for i, v in enumerate(c):
            if (adj[u] >> v) & 1:
                e += t[i]
        gh += w ** (e % Q)
    # a, b y sus modulos teoricos
    a = [(1 + w ** ti) / 2 for ti in t]
    b = [(1 - w ** ti) / 2 for ti in t]
    th = [math.pi * ti / Q for ti in t]
    ca = [abs(math.cos(x)) for x in th]
    sb = [abs(math.sin(x)) for x in th]
    err_mod = max(max(abs(abs(a[i]) - ca[i]) for i in range(k)),
                  max(abs(abs(b[i]) - sb[i]) for i in range(k)))
    # todos los S_J
    S = {}
    for r in range(k + 1):
        for J in itertools.combinations(range(k), r):
            Jm = 0
            for i in J:
                Jm |= 1 << c[i]
            S[J] = sum(1 if not (pc(adj[u] & Jm) & 1) else -1 for u in Om)
    # identidad
    tot = 0j
    for J, sj in S.items():
        coef = 1 + 0j
        for i in range(k):
            coef *= b[i] if i in J else a[i]
        tot += coef * sj
    err_id = abs(tot - gh)

    beta = max(abs(S[J]) / M for J in S if J)
    cosQ = math.cos(math.pi / Q)
    # cota VIEJA (TD_MOD): |a| <= cos(pi/Q), |b| <= 1
    vieja = cosQ ** k + sum(cosQ ** (k - len(J)) * abs(S[J]) / M for J in S if J)
    # cota NUEVA fina (R1)
    prodcos = 1.0
    for x in ca:
        prodcos *= x
    nueva = prodcos
    for J, sj in S.items():
        if not J:
            continue
        co = 1.0
        for i in range(k):
            co *= sb[i] if i in J else ca[i]
        nueva += co * abs(sj) / M
    # forma cerrada de R1
    prodsum = 1.0
    for i in range(k):
        prodsum *= (ca[i] + sb[i])
    cerrada = prodcos + beta * prodsum
    cerrada2 = prodcos + beta * (2.0 ** (k / 2.0))

    # ancla (R2)
    c2 = [i for i in range(k) if 2 * t[i] % Q == 0 and t[i] % Q != 0]  # t_i = Q/2
    anc = None
    if c2:
        cinf = [i for i in range(k) if i not in c2]
        rho = len(cinf)
        beta_anc = 0.0
        for r in range(rho + 1):
            for K in itertools.combinations(cinf, r):
                J = tuple(sorted(set(c2) | set(K)))
                beta_anc = max(beta_anc, abs(S[J]) / M)
        fac = 1.0
        for i in cinf:
            fac *= (ca[i] + sb[i])
        anc = dict(rho=rho, beta_anc=beta_anc, fino=fac * beta_anc,
                   grueso=(2.0 ** (rho / 2.0)) * beta_anc)
    return dict(gh=abs(gh) / M, err_id=err_id, err_mod=err_mod, beta=beta,
                vieja=vieja, nueva=nueva, cerrada=cerrada, cerrada2=cerrada2, anc=anc)


def med(xs):
    xs = sorted(xs)
    return xs[len(xs) // 2] if xs else float('nan')


# ----------------------------------------------------------------- V1 + V2
def bloque_V1V2(hosts, Qs, sizes, npl=15):
    err_id = err_mod = 0.0
    viol_f = viol_c = viol_c2 = 0
    n = 0
    gan = []
    vac_vieja_no_nueva = 0
    for nombre, adj, m in hosts:
        for Q in Qs:
            for k in sizes:
                rng = random.Random(hash((nombre, Q, k)) & 0xffff)
                for _ in range(npl):
                    c = rng.sample(range(m), k)
                    t = [rng.randrange(1, Q) for _ in range(k)]
                    r = analizar(adj, m, c, t, Q)
                    n += 1
                    err_id = max(err_id, r['err_id']); err_mod = max(err_mod, r['err_mod'])
                    if r['gh'] > r['nueva'] + 1e-9:
                        viol_f += 1
                    if r['gh'] > r['cerrada'] + 1e-9:
                        viol_c += 1
                    if r['gh'] > r['cerrada2'] + 1e-9:
                        viol_c2 += 1
                    gan.append(r['vieja'] / max(r['nueva'], 1e-15))
                    if r['vieja'] >= 1.0 > r['nueva']:
                        vac_vieja_no_nueva += 1
    return dict(n=n, err_id=err_id, err_mod=err_mod, viol_f=viol_f, viol_c=viol_c,
                viol_c2=viol_c2, gan_med=med(gan), gan_max=max(gan),
                rescate=vac_vieja_no_nueva)


# ----------------------------------------------------------------- V3 + V4
def bloque_ancla(hosts, Qs, sizes, npl=12, forma_td=False):
    viol_g = viol_f = 0
    n = 0
    rats = []
    rhos = []
    for nombre, adj, m in hosts:
        for Q in Qs:
            for k in sizes:
                rng = random.Random(hash((nombre, Q, k, forma_td)) & 0xffff)
                for _ in range(npl):
                    c = rng.sample(range(m), k)
                    if forma_td:
                        # c_2 = J' (todo menos las 2 ultimas), c_inf = {a,b}
                        t = [Q // 2] * (k - 2) + [rng.randrange(1, Q), rng.randrange(1, Q)]
                    else:
                        na = rng.randrange(1, k)          # tamano del ancla
                        t = [Q // 2] * na + [rng.randrange(1, Q) for _ in range(k - na)]
                        rng.shuffle(t)
                        if not any(2 * x % Q == 0 for x in t):
                            t[0] = Q // 2
                    r = analizar(adj, m, c, t, Q)
                    if r['anc'] is None:
                        continue
                    n += 1
                    rhos.append(r['anc']['rho'])
                    if r['gh'] > r['anc']['grueso'] + 1e-9:
                        viol_g += 1
                    if r['gh'] > r['anc']['fino'] + 1e-9:
                        viol_f += 1
                    rats.append(r['gh'] / max(r['anc']['grueso'], 1e-15))
    return dict(n=n, viol_g=viol_g, viol_f=viol_f, rat_med=med(rats),
                rat_max=max(rats) if rats else float('nan'), rho_max=max(rhos))


# ----------------------------------------------------------------- V5
def bloque_V5(k=6, Q=32, npl=60):
    print("--- V5 CONTROL NEGATIVO: t = 1 (orden Q en todas las coordenadas) ---")
    print(f"    |c|={k}  Q={Q}  prediccion |ghat1|/M ~ cos(pi/Q)^|c| = "
          f"{math.cos(math.pi/Q)**k:.4f}  (independiente de m)")
    res = {}
    for m in (256, 1024):
        adj = gnp(m, 900 + m)
        ghs, bts = [], []
        rng = random.Random(77 + m)
        for _ in range(npl):
            c = rng.sample(range(m), k)
            r = analizar(adj, m, c, [1] * k, Q)
            ghs.append(r['gh']); bts.append(r['beta'])
        res[m] = (med(ghs), med(bts))
        print(f"    m={m:5d}: mediana |ghat1|/M = {res[m][0]:.4f}   "
              f"mediana beta = {res[m][1]:.4f}   razon = {res[m][0]/res[m][1]:.2f}")
    R256 = res[256][0] / res[256][1]
    R1024 = res[1024][0] / res[1024][1]
    a_ok = res[256][0] >= 0.85 and res[1024][0] >= 0.85
    b_ok = R1024 / R256 >= 1.7
    print(f"    (a) mediana >= 0.85 en ambas escalas : {'CUMPLE' if a_ok else 'FALLA'}")
    print(f"    (b) crecimiento de la razon = {R1024/R256:.2f} (>= 1.7, pred 2.0): "
          f"{'CUMPLE' if b_ok else 'FALLA'}")
    return a_ok and b_ok


# ----------------------------------------------------------------- V7
def ghat_k(adj, m, c, t, Q, kk):
    w = cmath.exp(2j * cmath.pi / Q)
    Om = [u for u in range(m) if u not in c]
    g = 0j
    for u in Om:
        e = 0
        for i, v in enumerate(c):
            if (adj[u] >> v) & 1:
                e += kk * t[i]
        g += w ** (e % Q)
    return abs(g) / len(Om)


def bloque_V7(npl=40):
    print("--- V7 TRAMPA DEL NIVEL 2: al duplicar, el ancla muere ---")
    ok_a = False
    g2max = 0.0
    g1s = []
    for m, seed in ((256, 31), (512, 32)):
        adj = gnp(m, seed)
        rng = random.Random(500 + m)
        for Q in (16, 32, 64):
            for k in (4, 5, 6):
                for _ in range(npl // 3):
                    c = rng.sample(range(m), k)
                    # (a) caso determinista: t_a, t_b en {0, Q/2}
                    t0 = [Q // 2] * (k - 2) + [Q // 2, Q // 2]
                    g2 = ghat_k(adj, m, c, t0, Q, 2)
                    g2max = max(g2max, g2)
                    if g2 > 1 - 1e-12:
                        ok_a = True
                    # (b) forma TD generica
                    t = [Q // 2] * (k - 2) + [rng.randrange(1, Q), rng.randrange(1, Q)]
                    g1s.append((ghat_k(adj, m, c, t, Q, 1), m))
    for m in (256, 512):
        sub = [g for g, mm in g1s if mm == m]
        pred = 5.0 / math.sqrt(m)
        print(f"    m={m:4d}: mediana |ghat1|/M (forma TD) = {med(sub):.5f}   "
              f"vara 5/sqrt(m) = {pred:.5f}   {'OK' if med(sub) <= pred else 'FALLA'}")
    b_ok = all(med([g for g, mm in g1s if mm == m]) <= 5.0 / math.sqrt(m)
               for m in (256, 512))
    print(f"    (a) existe t forma-TD con |ghat2|/M = 1 exacto (max medido {g2max:.12f}): "
          f"{'CUMPLE' if ok_a else 'FALLA'}")
    print(f"    (b) mediana |ghat1|/M <= 5 m^(-1/2): {'CUMPLE' if b_ok else 'FALLA'}")
    print("    => el regimen FINO de W1-q no esta disponible (gamma = 0) y NO hace falta:")
    print("       el GRUESO con |ghat1|/M ~ 0 da tasa por vertice e^{-1} = 0.3679.")
    return ok_a and b_ok


# ----------------------------------------------------------------- V6
def bloque_V6(smax=8):
    print("--- V6 PERFIL DE ORDENES (reporte): costo de masa por coordenada ---")
    print("    orden 2^s   theta=pi/2^s   |cos|  |sin|   masa=|cos|+|sin|   coherencia=|cos|")
    for s in range(1, smax + 1):
        th = math.pi / (2 ** s)
        print(f"    2^{s:<2d}={2**s:<5d}   {th:.5f}       {math.cos(th):.4f} "
              f"{math.sin(th):.4f}   {math.cos(th)+math.sin(th):.4f}          "
              f"{math.cos(th):.4f}")
    print("    => masa maxima en s=2 (orden 4, sqrt(2)); orden 2 cuesta 1 exacto.")


# ----------------------------------------------------------------- main
if __name__ == "__main__":
    print(__doc__.split("CRITERIOS PREFIJADOS")[0].strip()[:0])
    print("=" * 78)
    print("verificar_TD_diadica.py -- Teorema TD-DIAD (recursion diadica capa mod-Q -> mod-2)")
    print("=" * 78)

    hosts = [("G(256,1/2)", gnp(256, 11), 256),
             ("spread(256)", spread_host(256, 12), 256),
             ("twin(256)", twin_host(256, 13), 256),
             ("G(512,1/2)", gnp(512, 14), 512)]
    Qs_fuera = (8, 16, 32, 64)      # TODO fuera del rango q < 9.5 salvo Q=8 (limite)

    print("\n--- V1 + V2: identidad, modulos exactos y cota refinada (sin ancla) ---")
    r = bloque_V1V2(hosts, Qs_fuera, (3, 4, 5), npl=13)
    print(f"    configuraciones: {r['n']}")
    print(f"    V1 err_identidad_max = {r['err_id']:.2e}   err_modulos_max = {r['err_mod']:.2e}"
          f"   -> {'CUMPLE' if r['err_id'] < 1e-9 and r['err_mod'] < 1e-12 else 'FALLA'}")
    print(f"    V2 violaciones: fina={r['viol_f']}  cerrada={r['viol_c']}  "
          f"cerrada-2^(k/2)={r['viol_c2']}  -> "
          f"{'CUMPLE' if r['viol_f']==r['viol_c']==r['viol_c2']==0 and r['n']>=600 else 'FALLA'}")
    print(f"    ganancia vieja/nueva: mediana {r['gan_med']:.2f}x  max {r['gan_max']:.2f}x")
    print(f"    configuraciones donde la cota VIEJA es vacua (>=1) y la nueva NO: {r['rescate']}")

    print("\n--- V3: TEOREMA TD-DIAD con ancla (c_2 != vacio), Q en {8,16,32,64} ---")
    r3 = bloque_ancla(hosts, Qs_fuera, (3, 4, 5, 6), npl=13, forma_td=False)
    print(f"    configuraciones: {r3['n']}   rho_max = {r3['rho_max']}")
    print(f"    violaciones: grueso(2^(rho/2))={r3['viol_g']}  fino=prod(|cos|+|sin|)={r3['viol_f']}"
          f"  -> {'CUMPLE' if r3['viol_g']==r3['viol_f']==0 and r3['n']>=600 else 'FALLA'}")
    print(f"    holgura |ghat1|/cota: mediana {r3['rat_med']:.3f}  max {r3['rat_max']:.3f}")

    print("\n--- V4: forma (TD), rho = 2 (perdida constante 2) ---")
    r4 = bloque_ancla(hosts, Qs_fuera, (4, 5, 6), npl=12, forma_td=True)
    print(f"    configuraciones: {r4['n']}")
    print(f"    violaciones de |ghat1|/M <= 2*beta_ancla: {r4['viol_g']}  -> "
          f"{'CUMPLE' if r4['viol_g']==0 and r4['n']>=400 else 'FALLA'}")
    print(f"    holgura |ghat1|/(2 beta_ancla): mediana {r4['rat_med']:.3f}  max {r4['rat_max']:.3f}")

    print()
    ok5 = bloque_V5()
    print()
    ok7 = bloque_V7()
    print()
    bloque_V6()
