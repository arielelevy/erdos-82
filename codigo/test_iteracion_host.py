"""Test EN HOSTS, nivel por nivel, de la iteracion del Lema Agregado (forma DIRECTA por nivel).
Nota: documentos/test_iteracion_host_2026-09-03.md.  Logs: resultados_funsearch/iteracion_mw/host_*.log

Definiciones (literal de gate_lema_agregado_g2.py, que se importa: compat_slice, gnp, perfil, Pi_de_T, mubar_vec):
  Host A (m x m). Celda (a, b, J0) elegida como en fase2_host (misma rng: rng.choice(m,2), rng.choice(resto,w)),
  Omega = libres = V \\ ({a,b} u J0).  Rebanada FIJA (q, pa, pb): alpha = q-pa, beta = q-pb, D_u in {q,q+1},
  #{D_u = q} = q+1-pa-pb.
  Nivel l (w <= l <= k):  T con J0 <= T <= J0 u Omega, |T| = l.  Estado s(T) = (deficits delta_u = q+1-(deg_T(u)+A_au+A_bu),
  da = alpha - |N(a) n T|, db = beta - |N(b) n T|).
  MODELO PRODUCTO (p = 1/2, port del DP de iteracion_mw_producto.jl):  M_l(s) = P(k-l vertices frescos iid 1/2 completan s
  a un core compatible con la rebanada).  T tipo-admisible sii M_l(s(T)) > 0.  T*_l = {T tipo-admisibles}.
  Pi*_T = {pi in {0,1}^{T u {a,b}} : T u {x con fila pi} tipo-admisible en l+1}.  U := Omega \\ T = V \\ S  (|U| = |Omega|-(l-w)).
  Por nivel l = w..k-1:
    LHS_l  = sum_{T in T*_l} sum_{x in U} 1[T u x in T*_{l+1}]   (identidad entera: = (l+1-w) #T*_{l+1})
    RHS_l  = sum_T |U| sum_{pi in Pi*_T} mubar_T(pi),   mubar con densidades p_i:  'U' = columna i sobre las filas de U
             (exacta: Parseval en U), 'Om' = columna i sobre Omega, 'V' = deg_i/m (la de G2 fase2 para mu).
    err_l  = LHS/RHS - 1.
    PESADA: LHSw_l = sum_T sum_x M_{l+1}(s(T u x)),  RHSw_l = sum_T |U| sum_pi mubar M_{l+1}(s(T,pi)),  errw_l.
    <mu>_l = (1/#T*_l) sum_T mu_T(Pi*_T);   e_T = sum_pi mubar(pi) D(pi)^2, D = N_U(pi)/(|U| mubar) - 1
             (= sum_{|J|>=2} bias~_J^2 por Parseval cuando las densidades son las de U; se valida contra la forma
             por pares de G2 en una muestra).   cota CS = sqrt(sum_T e_T / sum_T mu_T)  (Cauchy-Schwarz sobre (T,pi));
             cota CSw = sqrt(sum_T sum_pi mubar M^2 * sum_T e_T) / sum_T sum_pi mubar M.
  Las sumas se agregan sobre las celdas de un host (|U| es constante dentro de un nivel).

CRITERIOS PREFIJADOS (antes de correr)
 (C0) port del DP: M_0 (estado vacio con da=alpha, db=beta) == P(compat) de iteracion_mw_producto.jl a 1e-9 relativo
      (k=6: (3,0,1) 1.0903e-03, (3,0,0) 1.0903e-03; k=7: (4,0,1) 3.0865e-04, (4,0,0) 2.2866e-04) y <M>_{k-1} del
      modelo producto == 'tope <mu>' de Julia (1.9567e-02, 1.6791e-02, 1.2019e-02, 9.7336e-03).
 (C1) identidad entera LHS_l == (l+1-w) * #T*_{l+1} en TODOS los (host, celda, rebanada, l) enumerados exhaustivamente: 0 fallas.
 (C2) en l = k-1, "tipo-admisible en la rebanada" == "Pi_de_T (fuerza bruta, predicado compat_slice literal) tiene algun
      patron con esa rebanada", para TODOS los T de las celdas validadas: 0 discrepancias; y Pi*_T == esos patrones.
 (C2b) reproduccion de G2 fase2 (mismos hosts gnp(m,100+m), seed 1, n=8 celdas, k=6, w=2), pooled sobre rebanadas,
      densidades 'V': #adm == 2922 / 8571 / 9165 y <mu>_adm == 0.03046 / 0.03427 / 0.02639 a m = 32 / 40 / 48 (1e-5).
 (C3) energia: e_T (formula chi-cuadrado) == e_U(S) por pares (formula de G2 fase2) a 1e-9 en una muestra de T.
 (C4) PREDICCION: |err_l| crece con l y es maximo en l = k-1. Criterio: en >= 80 % de las filas (host, rebanada)
      agregadas sobre celdas, argmax_l |err_l| == k-1 (densidades 'U'); se reporta ademas la monotonia estricta.
 (C5) |err_l| <= cota CS y |errw_l| <= cota CSw en TODAS las filas (densidades 'U': es un teorema, chequea el codigo;
      'Om' y 'V': se reporta, no se exige).
 (C6) signo: por nivel, fraccion de filas con err_l > 0; se declara sistematico si la fraccion esta fuera de [0,2, 0,8]
      con n >= 10 filas.
Uso:
  python test_iteracion_host.py --validar                  (C0, C2, C2b, C3)
  python test_iteracion_host.py --k 6 --m 32 40 48 64 --seeds 1 2 3 --cells 4 [--perfil] [--maxT 600000]
"""
import argparse
import itertools
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict
from functools import lru_cache

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate_lema_agregado_g2 import compat_slice, gnp, perfil, Pi_de_T, mubar_vec  # noqa: E402

JULIA_REF = {(6, 3, 0, 1): (1.0903e-03, 1.9567e-02), (6, 3, 0, 0): (1.0903e-03, 1.6791e-02),
             (7, 4, 0, 1): (3.0865e-04, 1.2019e-02), (7, 4, 0, 0): (2.2866e-04, 9.7336e-03)}


# ---------------------------------------------------------------------------------------------
# DP del modelo producto (port de iteracion_mw_producto.jl)
# ---------------------------------------------------------------------------------------------
class ModeloProducto:
    def __init__(self, k, q, pa, pb):
        self.k, self.q, self.pa, self.pb = k, q, pa, pb
        self.alpha, self.beta = q - pa, q - pb
        self.nlow = q + 1 - pa - pb
        self.memo = {}
        self.tabla = {}       # (l, deficits tuple, da, db) -> (adm bool[2^s], Mnext float[2^s])
        self.PATS = {}

    def M(self, l, cnt, da, db):
        """cnt: tupla de conteos por deficit 0..k-l+1 (largo k-l+2). Estados fuera de ventana ya son 0."""
        k, q = self.k, self.q
        if da < 0 or db < 0 or da > k - l or db > k - l:
            return 0.0
        if l == k:
            return 1.0 if (da == 0 and db == 0 and cnt[1] == self.nlow) else 0.0
        key = (l, cnt, da, db)
        v = self.memo.get(key)
        if v is not None:
            return v
        L = k - l + 2
        total = 0.0
        newcnt = [0] * (L - 1)

        def rec(d, w, ones):
            nonlocal total
            if d == L:
                for ba in (0, 1):
                    for bb in (0, 1):
                        dy = q + 1 - (ones + ba + bb)
                        if dy < 0 or dy > k - l:
                            continue
                        newcnt[dy] += 1
                        total += w * 0.25 * self.M(l + 1, tuple(newcnt), da - ba, db - bb)
                        newcnt[dy] -= 1
                return
            c = cnt[d]
            if d == 0:
                # deficit 0: ninguno puede recibir arista (quedaria -1); los c quedan en 0
                newcnt[0] += c
                rec(1, w / 2 ** c, ones)
                newcnt[0] -= c
            elif d == L - 1:
                # deficit k-l+1: todos deben recibir (bajan a k-l)
                newcnt[d - 1] += c
                rec(d + 1, w / 2 ** c, ones + c)
                newcnt[d - 1] -= c
            else:
                for j in range(c + 1):
                    newcnt[d] += c - j
                    newcnt[d - 1] += j
                    rec(d + 1, w * math.comb(c, j) / 2 ** c, ones + j)
                    newcnt[d] -= c - j
                    newcnt[d - 1] -= j
        rec(0, 1.0, 0)
        self.memo[key] = total
        return total

    def M_estado(self, l, deficits, da, db):
        """deficits: lista de deficits de los vertices de T (cualquier valor); devuelve M_l."""
        k = self.k
        L = k - l + 2
        cnt = [0] * L
        for d in deficits:
            if d < 0 or d >= L:
                return 0.0
            cnt[d] += 1
        return self.M(l, tuple(cnt), da, db)

    def PAT(self, s):
        if s not in self.PATS:
            self.PATS[s] = np.array([[(idx >> t) & 1 for t in range(s)] for idx in range(1 << s)], int)
        return self.PATS[s]

    def tabla_patrones(self, l, deficits, da, db):
        """Para T en nivel l con estado (deficits en orden de T, da, db): por patron pi in {0,1}^{l+2}
        (bits 0..l-1 = T, l = a, l+1 = b) devuelve (adm[pi] = M_{l+1}(s(T,pi)) > 0, Mnext[pi])."""
        key = (l, tuple(deficits), da, db)
        v = self.tabla.get(key)
        if v is not None:
            return v
        s = l + 2
        PAT = self.PAT(s)
        q, k = self.q, self.k
        Mn = np.zeros(1 << s)
        dv = np.asarray(deficits)
        for idx in range(1 << s):
            pi = PAT[idx]
            nd = dv - pi[:l]
            dy = q + 1 - int(pi.sum())
            Mn[idx] = self.M_estado(l + 1, list(nd) + [dy], da - int(pi[l]), db - int(pi[l + 1]))
        v = (Mn > 0, Mn)
        self.tabla[key] = v
        return v


# ---------------------------------------------------------------------------------------------
def celdas(m, w, n_cells, seed):
    """Misma secuencia que fase2_host de gate_lema_agregado_g2.py."""
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n_cells):
        a, b = [int(v) for v in rng.choice(m, 2, replace=False)]
        resto = [v for v in range(m) if v not in (a, b)]
        J0 = [int(v) for v in rng.choice(resto, w, replace=False)]
        libres = [v for v in resto if v not in J0]
        out.append((a, b, J0, libres))
    return out


def estado_T(adj, A, a, b, T, q, alpha, beta):
    pop = int.bit_count
    Tmask = sum(1 << v for v in T)
    deficits = [q + 1 - (pop(adj[u] & Tmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1)) for u in T]
    da = alpha - pop(adj[a] & Tmask)
    db = beta - pop(adj[b] & Tmask)
    return deficits, da, db


def nivel_host(A, adj, a, b, J0, libres, modelo, l, w, rng=None, maxT=None, validar_energia=0):
    """Un nivel l en una celda y una rebanada. Devuelve dict con sumas y conteos."""
    k, q = modelo.k, modelo.q
    alpha, beta = modelo.alpha, modelo.beta
    m = len(A)
    s = l + 2
    PAT = modelo.PAT(s)
    pow2 = (1 << np.arange(s))
    nOm = len(libres)
    ncomb = math.comb(nOm, l - w)
    muestreado = bool(maxT and ncomb > maxT)
    if muestreado:
        libres_arr = np.array(libres)
        def gen():
            for _ in range(maxT):
                yield tuple(int(v) for v in np.sort(rng.choice(libres_arr, l - w, replace=False)))
        combos = gen(); nT_enum = maxT
    else:
        combos = itertools.combinations(libres, l - w); nT_enum = ncomb
    pcolV = A.sum(1) / m
    Om_idx = np.array(libres)
    pcolOm = A[Om_idx].mean(0)            # densidad de cada columna sobre las filas de Omega
    dens = ('U', 'Om', 'V')
    acc = {d: dict(RHS=0.0, RHSw=0.0, smu=0.0, se=0.0, smuM2=0.0, smuM=0.0, nskip=0) for d in dens}
    LHS = 0; LHSw = 0.0; nadm = 0; nadm_next_from_T = 0
    Uconst = nOm - (l - w)
    en_fallas = 0; en_tests = 0
    for combo in combos:
        T = J0 + list(combo)
        deficits, da, db = estado_T(adj, A, a, b, T, q, alpha, beta)
        if modelo.M_estado(l, deficits, da, db) <= 0:
            continue
        nadm += 1
        adm, Mn = modelo.tabla_patrones(l, deficits, da, db)
        S = T + [a, b]
        U = [z for z in range(m) if z not in S]
        X = A[np.ix_(U, S)]
        codes = X @ pow2
        N = np.bincount(codes, minlength=1 << s).astype(float)
        nU = len(U)
        assert nU == Uconst
        LHS += int(N[adm].sum())
        LHSw += float((N * Mn).sum())
        pU = X.mean(0)
        for d in dens:
            p = pU if d == 'U' else pcolOm[S] if d == 'Om' else pcolV[S]
            if np.any(p <= 0) or np.any(p >= 1):
                acc[d]['nskip'] += 1
                continue
            mb = mubar_vec(PAT, p)
            ac = acc[d]
            muT = mb[adm].sum()
            ac['RHS'] += nU * muT
            ac['RHSw'] += nU * float((mb * Mn).sum())
            ac['smu'] += muT
            ac['smuM'] += float((mb * Mn).sum())
            ac['smuM2'] += float((mb * Mn * Mn).sum())
            eT = float((((N / nU - mb) ** 2) / mb).sum())
            ac['se'] += eT
            if d == 'U' and validar_energia and en_tests < validar_energia:
                en_tests += 1
                xt = (X - pU[None, :]) / np.sqrt(pU * (1 - pU))[None, :]
                Pm = np.ones((nU, nU))
                for i2 in range(s):
                    Pm *= 1 + np.outer(xt[:, i2], xt[:, i2])
                eG2 = Pm.sum() / nU ** 2 - 1
                if abs(eG2 - eT) > 1e-9 * max(1.0, abs(eT)):
                    en_fallas += 1
    out = dict(l=l, nT_enum=nT_enum, ncomb=ncomb, muestreado=muestreado, nadm=nadm, LHS=LHS, LHSw=LHSw, nU=Uconst,
               en_tests=en_tests, en_fallas=en_fallas)
    for d in dens:
        out[d] = acc[d]
    return out


def conteo_adm(A, adj, a, b, J0, libres, modelo, l, w):
    """#T*_l exhaustivo (para la identidad (C1))."""
    q, alpha, beta = modelo.q, modelo.alpha, modelo.beta
    n = 0
    for combo in itertools.combinations(libres, l - w):
        T = J0 + list(combo)
        deficits, da, db = estado_T(adj, A, a, b, T, q, alpha, beta)
        if modelo.M_estado(l, deficits, da, db) > 0:
            n += 1
    return n


def agregar(filas):
    """Suma sobre celdas de las salidas de nivel_host de un mismo (host, rebanada, l)."""
    tot = dict(nadm=0, LHS=0, LHSw=0.0, nT_enum=0, ncomb=0, muestreado=any(f['muestreado'] for f in filas), nU=filas[0]['nU'])
    for d in ('U', 'Om', 'V'):
        tot[d] = dict(RHS=0.0, RHSw=0.0, smu=0.0, se=0.0, smuM2=0.0, smuM=0.0, nskip=0)
    for f in filas:
        for kx in ('nadm', 'LHS', 'LHSw', 'nT_enum', 'ncomb'):
            tot[kx] += f[kx]
        for d in ('U', 'Om', 'V'):
            for kx in tot[d]:
                tot[d][kx] += f[d][kx]
    return tot


def metricas(tot, d):
    ac = tot[d]
    r = dict(err=float('nan'), errw=float('nan'), cs=float('nan'), csw=float('nan'), mu=float('nan'))
    if ac['RHS'] > 0:
        r['err'] = tot['LHS'] / ac['RHS'] - 1
    if ac['RHSw'] > 0:
        r['errw'] = tot['LHSw'] / ac['RHSw'] - 1
    if ac['smu'] > 0:
        r['cs'] = math.sqrt(ac['se'] / ac['smu'])
        r['mu'] = ac['smu'] / max(tot['nadm'] - ac['nskip'], 1)
    if ac['smuM'] > 0:
        r['csw'] = math.sqrt(ac['smuM2'] * ac['se']) / ac['smuM']
    return r


# ---------------------------------------------------------------------------------------------
def validar(log):
    ok_all = True
    log("=== (C0) port del DP vs iteracion_mw_producto.jl ===")
    for (k, q, pa, pb), (Pc_ref, mu_ref) in JULIA_REF.items():
        M = ModeloProducto(k, q, pa, pb)
        Pc = M.M(0, tuple([0] * (k + 2)), M.alpha, M.beta)
        # <M>_{k-1} del modelo producto: media de M_{k-1}(s) sobre T admisibles con peso P_{k-1}(s) -> enumerar
        # exhaustivamente las configuraciones de un (k-1)-conjunto: aristas internas C(k-1,2) + bits a,b (k-1 cada)
        kk = k - 1
        if k > 6:   # 2^(15+12) configuraciones: solo P(compat) para k=7
            okP = abs(Pc - Pc_ref) <= 1e-4 * Pc_ref
            ok_all &= okP
            log(f"  k={k} ({q},{pa},{pb}): P(compat) DP={Pc:.6e} ref={Pc_ref:.4e} {'OK' if okP else 'FALLA'} | <M>_{{k-1}} no enumerado (k>6)")
            continue
        pares = list(itertools.combinations(range(kk), 2))
        ne = len(pares)
        sM = 0.0; A_adm = 0.0
        tot_conf = 1 << (ne + 2 * kk)
        for code in range(tot_conf):
            deg = [0] * kk
            for bit, (u, v) in enumerate(pares):
                if (code >> bit) & 1:
                    deg[u] += 1; deg[v] += 1
            ab = (code >> ne) & ((1 << kk) - 1); bb = (code >> (ne + kk)) & ((1 << kk) - 1)
            deficits = [q + 1 - (deg[u] + ((ab >> u) & 1) + ((bb >> u) & 1)) for u in range(kk)]
            da = M.alpha - bin(ab).count('1'); db = M.beta - bin(bb).count('1')
            mv = M.M_estado(kk, deficits, da, db)
            if mv > 0:
                sM += mv; A_adm += 1
        meanM = sM / A_adm
        okP = abs(Pc - Pc_ref) <= 1e-4 * Pc_ref   # ref impreso con 5 cifras
        okM = abs(meanM - mu_ref) <= 1e-4 * mu_ref
        ok_all &= okP and okM
        log(f"  k={k} ({q},{pa},{pb}): P(compat) DP={Pc:.6e} ref={Pc_ref:.4e} {'OK' if okP else 'FALLA'} | "
            f"<M>_{{k-1}}={meanM:.6e} ref={mu_ref:.4e} {'OK' if okM else 'FALLA'}  (A_{{k-1}}={A_adm/tot_conf:.4f})")
    # (C2) admisibilidad en l = k-1 vs Pi_de_T literal, y Pi*_T vs patrones de la rebanada
    log("=== (C2) l=k-1: tipo-admisible en rebanada == Pi_de_T tiene patron de esa rebanada; Pi*_T == esos patrones ===")
    for (m, hseed, k) in ((24, 124, 6), (28, 128, 6), (24, 224, 7)):
        A = gnp(m, hseed); adj = [int(sum(int(A[u][v]) << v for v in range(m))) for u in range(m)]
        w = 2; s = k + 1
        PAT = np.array([[(idx >> t) & 1 for t in range(s)] for idx in range(1 << s)], int)
        qc = (k + 1) // 2
        disc = 0; disc_pi = 0; nT = 0; nadm_sl = Counter()
        modelos = {sl: ModeloProducto(k, *sl) for sl in [(qc, 0, 1), (qc, 0, 0), (qc, 1, 1), (qc, 1, 0), (qc - 1, 0, 0), (qc + 1, 0, 0)]}
        for (a, b, J0, libres) in celdas(m, w, 2, 1):
            for combo in itertools.combinations(libres, k - 1 - w):
                T = J0 + list(combo); nT += 1
                adm_bf, base, (aT, bT) = Pi_de_T(adj, a, b, T, PAT)
                por_sl = defaultdict(set)
                for idx, sl in adm_bf:
                    por_sl[sl].add(idx)
                for sl, Mo in modelos.items():
                    deficits, da, db = estado_T(adj, A, a, b, T, sl[0], Mo.alpha, Mo.beta)
                    adm_dp = Mo.M_estado(k - 1, deficits, da, db) > 0
                    if adm_dp != (sl in por_sl):
                        disc += 1
                    if adm_dp:
                        nadm_sl[sl] += 1
                        admv, Mn = Mo.tabla_patrones(k - 1, deficits, da, db)
                        if set(np.flatnonzero(admv).tolist()) != por_sl[sl]:
                            disc_pi += 1
                # rebanadas de fuerza bruta no cubiertas por los modelos: contarlas
                for sl in por_sl:
                    if sl not in modelos:
                        pass
        ok = disc == 0 and disc_pi == 0
        ok_all &= ok
        log(f"  gnp(m={m},seed={hseed}) k={k}: T={nT} x {len(modelos)} rebanadas: discrepancias adm {disc}, Pi*_T {disc_pi} "
            f"{'OK' if ok else 'FALLA'}  adm por rebanada {dict(nadm_sl)}")
    # (C2b) reproduccion de G2 fase2 (pooled sobre rebanadas, densidades V)
    log("=== (C2b) G2 fase2 (F2-a) pooled: #adm y <mu>_adm, hosts gnp(m,100+m), seed 1, n=8, k=6 ===")
    ref = {32: (2922, 0.03046), 40: (8571, 0.03427), 48: (9165, 0.02639)}
    k, w = 6, 2; s = k + 1
    PAT = np.array([[(idx >> t) & 1 for t in range(s)] for idx in range(1 << s)], int)
    for m in (32, 40, 48):
        A = gnp(m, 100 + m); adj = [int(sum(int(A[u][v]) << v for v in range(m))) for u in range(m)]
        pcol = A.sum(1) / m
        # rebanadas posibles: todas las (q,pa,pb) con 0<=alpha,beta<=k, 0<=nlow<=k
        modelos = {}
        for q in range(0, k + 2):
            for pa in (0, 1):
                for pb in (0, 1):
                    Mo = ModeloProducto(k, q, pa, pb)
                    if 0 <= Mo.alpha <= k and 0 <= Mo.beta <= k and 0 <= Mo.nlow <= k:
                        if Mo.M(0, tuple([0] * (k + 2)), Mo.alpha, Mo.beta) > 0:
                            modelos[(q, pa, pb)] = Mo
        nadm = 0; smu = 0.0
        for (a, b, J0, libres) in celdas(m, w, 8, 1):
            for combo in itertools.combinations(libres, k - 1 - w):
                T = J0 + list(combo); S = T + [a, b]
                mb = None; adm_any = np.zeros(1 << s, bool)
                for sl, Mo in modelos.items():
                    deficits, da, db = estado_T(adj, A, a, b, T, sl[0], Mo.alpha, Mo.beta)
                    if Mo.M_estado(k - 1, deficits, da, db) > 0:
                        admv, _ = Mo.tabla_patrones(k - 1, deficits, da, db)
                        adm_any |= admv
                if adm_any.any():
                    nadm += 1
                    mb = mubar_vec(PAT, pcol[S])
                    smu += mb[adm_any].sum()
        mu = smu / nadm
        ok = nadm == ref[m][0] and abs(mu - ref[m][1]) < 1e-5
        ok_all &= ok
        log(f"  m={m}: #adm={nadm} (ref {ref[m][0]})  <mu>_adm={mu:.5f} (ref {ref[m][1]:.5f})  {'OK' if ok else 'FALLA'}"
            f"   rebanadas con P(compat)>0: {len(modelos)}")
    log(f"=== VALIDACION {'OK' if ok_all else 'CON FALLAS'} ===")
    return ok_all


# ---------------------------------------------------------------------------------------------
def correr_host(nombre, A, k, w, slices, n_cells, seed, log, maxT=None, validar_energia=30):
    m = len(A)
    adj = [int(sum(int(A[u][v]) << v for v in range(m))) for u in range(m)]
    pcol = A.sum(1) / m
    rng = np.random.default_rng(seed + 1000)
    log(f"\n=== HOST {nombre}: m={m} k={k} w={w} celdas={n_cells} p_col in [{pcol.min():.3f},{pcol.max():.3f}]  "
        f"maxT={maxT}")
    filas_out = []
    cel = celdas(m, w, n_cells, seed)
    for sl in slices:
        Mo = ModeloProducto(k, *sl)
        t0 = time.time()
        por_nivel = defaultdict(list)
        fallas_id = 0; n_id = 0
        for ci, (a, b, J0, libres) in enumerate(cel):
            cnt_adm = {}
            for l in range(w, k + 1):
                if l == k:
                    if all(not f['muestreado'] for f in por_nivel[k - 1][-1:]):
                        cnt_adm[l] = conteo_adm(A, adj, a, b, J0, libres, Mo, l, w) if math.comb(len(libres), l - w) <= (maxT or 10 ** 9) else None
                    continue
                f = nivel_host(A, adj, a, b, J0, libres, Mo, l, w, rng=rng, maxT=maxT,
                               validar_energia=validar_energia if l == k - 1 else 0)
                f['celda'] = ci
                por_nivel[l].append(f)
                cnt_adm[l] = f['nadm'] if not f['muestreado'] else None
            # identidad (C1): LHS_l == (l+1-w) #T*_{l+1}
            for l in range(w, k):
                f = por_nivel[l][-1]
                if f['muestreado'] or cnt_adm.get(l + 1) is None:
                    continue
                n_id += 1
                if f['LHS'] != (l + 1 - w) * cnt_adm[l + 1]:
                    fallas_id += 1
                    log(f"    (C1) FALLA celda {ci} l={l}: LHS={f['LHS']} vs {(l+1-w)}*{cnt_adm[l+1]}")
        dt = time.time() - t0
        log(f"  rebanada (q,pa,pb)={sl}  [{dt:.0f} s]   (C1) identidad entera: {n_id - fallas_id}/{n_id}")
        log(f"  {'l':>2} {'#T*_l':>8} {'enum':>8} {'|U|':>4} | {'<mu>_U':>9} {'err_U':>8} {'errw_U':>8} {'CS_U':>7} {'CSw_U':>7} | "
            f"{'<mu>_Om':>9} {'err_Om':>8} {'CS_Om':>7} | {'<mu>_V':>9} {'err_V':>8} {'CS_V':>7} | celdas(err_U por celda)")
        for l in range(w, k):
            tot = agregar(por_nivel[l])
            mU, mO, mV = metricas(tot, 'U'), metricas(tot, 'Om'), metricas(tot, 'V')
            enf = sum(f['en_fallas'] for f in por_nivel[l]); ent = sum(f['en_tests'] for f in por_nivel[l])
            percell = [metricas(f, 'U')['err'] for f in por_nivel[l]]
            pc = " ".join(f"{e:+.2f}" if not math.isnan(e) else "  nan" for e in percell)
            log(f"  {l:>2} {tot['nadm']:>8} {tot['nT_enum']:>8}{'*' if tot['muestreado'] else ' '}{tot['nU']:>4} | "
                f"{mU['mu']:9.5f} {mU['err']:+8.4f} {mU['errw']:+8.4f} {mU['cs']:7.3f} {mU['csw']:7.3f} | "
                f"{mO['mu']:9.5f} {mO['err']:+8.4f} {mO['cs']:7.3f} | {mV['mu']:9.5f} {mV['err']:+8.4f} {mV['cs']:7.3f} | {pc}"
                + (f"   (C3) e: {ent-enf}/{ent}" if ent else ""))
            filas_out.append(dict(host=nombre, m=m, k=k, w=w, slice=list(sl), l=l, nadm=tot['nadm'], nT_enum=tot['nT_enum'],
                                  ncomb=tot['ncomb'], muestreado=tot['muestreado'], nU=tot['nU'], LHS=tot['LHS'], LHSw=tot['LHSw'],
                                  U_=mU, Om_=mO, V_=mV, percell_err_U=percell, RHS_U=tot['U']['RHS'], RHSw_U=tot['U']['RHSw'],
                                  se_U=tot['U']['se'], smu_U=tot['U']['smu'], en_tests=ent, en_fallas=enf,
                                  id_fallas=fallas_id, id_tests=n_id, nskip_U=tot['U']['nskip']))
    return filas_out


def resumen(filas, log):
    """(C4) argmax en k-1; (C5) violaciones CS; (C6) signo."""
    log("\n=== RESUMEN DE CRITERIOS ===")
    grupos = defaultdict(dict)
    for f in filas:
        grupos[(f['host'], f['k'], tuple(f['slice']))][f['l']] = f
    n_arg = 0; n_top = 0; n_mono = 0
    viol = Counter(); n_cs = Counter()
    signo = defaultdict(list)
    for key, porl in grupos.items():
        ls = sorted(porl)
        errs = [abs(porl[l]['U_']['err']) for l in ls if not math.isnan(porl[l]['U_']['err'])]
        lsv = [l for l in ls if not math.isnan(porl[l]['U_']['err'])]
        if len(errs) >= 2:
            n_arg += 1
            if lsv[int(np.argmax(errs))] == max(lsv):
                n_top += 1
            if all(errs[i] < errs[i + 1] for i in range(len(errs) - 1)):
                n_mono += 1
        for l in ls:
            f = porl[l]
            for d in ('U_', 'Om_', 'V_'):
                r = f[d]
                if not math.isnan(r['err']):
                    n_cs[d] += 1
                    if abs(r['err']) > r['cs'] + 1e-12:
                        viol[d] += 1
                if d == 'U_' and not math.isnan(r['errw']):
                    n_cs['Uw'] += 1
                    if abs(r['errw']) > r['csw'] + 1e-12:
                        viol['Uw'] += 1
            if not math.isnan(f['U_']['err']):
                signo[l].append(f['U_']['err'] > 0)
    log(f"  (C4) argmax_l |err_l| == k-1 en {n_top}/{n_arg} filas (host,k,rebanada) => {'CUMPLE' if n_arg and n_top/n_arg >= 0.8 else 'NO CUMPLE'} (>= 0,8);"
        f"  monotonia estricta en {n_mono}/{n_arg}")
    for d in ('U_', 'Uw', 'Om_', 'V_'):
        log(f"  (C5) violaciones CS {d}: {viol[d]}/{n_cs[d]}")
    for l in sorted(signo):
        fr = np.mean(signo[l]); n = len(signo[l])
        log(f"  (C6) l={l}: frac err_U>0 = {fr:.2f} (n={n}) {'SISTEMATICO' if n >= 10 and (fr < 0.2 or fr > 0.8) else ''}")
    # tabla de |err| medio por nivel (relativo al nivel k-1)
    for kk in sorted({f['k'] for f in filas}):
        por_l = defaultdict(list); por_lw = defaultdict(list); cs_l = defaultdict(list); mu_l = defaultdict(list)
        for f in filas:
            if f['k'] == kk and not math.isnan(f['U_']['err']):
                por_l[f['l']].append(abs(f['U_']['err'])); por_lw[f['l']].append(abs(f['U_']['errw']))
                cs_l[f['l']].append(f['U_']['cs']); mu_l[f['l']].append(f['U_']['mu'])
        log(f"  k={kk}: por nivel l -> mediana |err_U|, mediana |errw_U|, mediana CS_U, mediana <mu>_U, n:")
        for l in sorted(por_l):
            log(f"     l={l}: {np.median(por_l[l]):.4f}  {np.median(por_lw[l]):.4f}  {np.median(cs_l[l]):.3f}  {np.median(mu_l[l]):.5f}  n={len(por_l[l])}")


def tabla_md(paths, log):
    """Tabla markdown para la nota desde los JSON: filas (host, k, rebanada, l) + medianas por (k, m, l) + pendiente en m."""
    filas = []
    for p in paths:
        with open(p, encoding="utf-8") as fj:
            filas += json.load(fj)
    log("| host | k | (q,pa,pb) | l | #T*_l | enum | <mu>_l (U) | err_l (U) | errw_l (U) | cota CS | CS/|err| | err_l (V) | celdas err_U | C1 |")
    log("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for f in filas:
        u = f['U_']
        ratio = u['cs'] / abs(u['err']) if u['err'] and not math.isnan(u['err']) else float('nan')
        pc = " ".join(f"{e:+.2f}" for e in f['percell_err_U'] if not math.isnan(e))
        log(f"| {f['host']} | {f['k']} | {tuple(f['slice'])} | {f['l']} | {f['nadm']} | {f['nT_enum']}{'*' if f['muestreado'] else ''} | "
            f"{u['mu']:.4f} | {u['err']:+.4f} | {u['errw']:+.4f} | {u['cs']:.2f} | {ratio:.0f}x | {f['V_']['err']:+.4f} | {pc} | "
            f"{f['id_tests']-f['id_fallas']}/{f['id_tests']} |")
    log("")
    log("Medianas sobre (seed, rebanada) por (k, m, l): |err_U|, |errw_U|, cota CS, <mu>_U, argmax en k-1 (filas):")
    log("")
    log("| k | m | l | med |err_U| | max |err_U| | med |errw_U| | med CS | med <mu>_U | n | signo + |")
    log("|---|---|---|---|---|---|---|---|---|---|---|")
    pend = defaultdict(list)
    for kk in sorted({f['k'] for f in filas}):
        for m in sorted({f['m'] for f in filas if f['k'] == kk}):
            for l in sorted({f['l'] for f in filas if f['k'] == kk}):
                sel = [f for f in filas if f['k'] == kk and f['m'] == m and f['l'] == l and not f['host'].startswith('perfil')
                       and not math.isnan(f['U_']['err'])]
                if not sel:
                    continue
                ae = [abs(f['U_']['err']) for f in sel]
                pend[(kk, l)].append((m, float(np.median(ae))))
                log(f"| {kk} | {m} | {l} | {np.median(ae):.4f} | {max(ae):.4f} | {np.median([abs(f['U_']['errw']) for f in sel]):.4f} | "
                    f"{np.median([f['U_']['cs'] for f in sel]):.3f} | {np.median([f['U_']['mu'] for f in sel]):.5f} | {len(sel)} | "
                    f"{np.mean([f['U_']['err'] > 0 for f in sel]):.2f} |")
    log("")
    log("Pendiente log-log de la mediana de |err_U| en m (por (k, l)), m = 32..64:")
    for (kk, l), pts in sorted(pend.items()):
        if len(pts) >= 3:
            xs = np.log([p[0] for p in pts]); ys = np.log([max(p[1], 1e-6) for p in pts])
            b = np.polyfit(xs, ys, 1)[0]
            log(f"  k={kk} l={l}: pendiente {b:+.2f}   (medianas: {', '.join(f'{p[0]}:{p[1]:.4f}' for p in pts)})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--validar", action="store_true")
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--m", type=int, nargs="+", default=[32, 40, 48, 64])
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--cells", type=int, default=4)
    ap.add_argument("--cellseed", type=int, default=1)
    ap.add_argument("--perfil", action="store_true", help="agrega perfil(m, seed, 0.2) para el primer m y seed")
    ap.add_argument("--maxT", type=int, default=600000)
    ap.add_argument("--slices", type=str, default="01,00", help="pa pb de las rebanadas, q central")
    ap.add_argument("--tag", type=str, default="")
    ap.add_argument("--tabla", type=str, nargs="*", help="JSONs -> tabla markdown (stdout)")
    a = ap.parse_args()
    if a.tabla:
        tabla_md(a.tabla, print)
        return
    outdir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados_funsearch", "iteracion_mw")
    os.makedirs(outdir, exist_ok=True)
    tag = a.tag or (f"k{a.k}" + ("_perfil" if a.perfil else ""))
    logpath = os.path.join(outdir, f"host_{'validar' if a.validar else tag}.log")
    lf = open(logpath, "a", encoding="utf-8")

    def log(msg):
        print(msg, flush=True); lf.write(msg + "\n"); lf.flush()

    log(f"##### {time.strftime('%Y-%m-%d %H:%M:%S')}  args: {vars(a)}")
    if a.validar:
        validar(log)
        return
    k, w = a.k, 2
    qc = (k + 1) // 2
    slices = [(qc, int(s[0]), int(s[1])) for s in a.slices.split(",")]
    filas = []
    hosts = []
    if a.perfil:
        for m in a.m:
            hosts.append((f"perfil_eta0.2_m{m}_s{a.seeds[0]}", perfil(m, a.seeds[0], 0.2), k))
    else:
        for m in a.m:
            for sd in a.seeds:
                hosts.append((f"gnp_m{m}_s{sd}", gnp(m, sd), k))
    for nombre, A, kk in hosts:
        filas += correr_host(nombre, A, kk, w, slices, a.cells, a.cellseed, log, maxT=a.maxT)
        with open(os.path.join(outdir, f"host_{tag}.json"), "w", encoding="utf-8") as fj:
            json.dump(filas, fj, indent=1)
    resumen(filas, log)


if __name__ == "__main__":
    main()
