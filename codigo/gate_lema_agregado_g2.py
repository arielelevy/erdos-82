"""Gate G2 del Lema Agregado (H-inf): documentos/lema_agregado_Hinf_2026-09-03.md, pasos 3,4,5,5'b,6 y §4.
Doc de salida: documentos/GATE_lema_agregado_G2_2026-09-03.md

Predicado de compatibilidad: copia LITERAL de lema_host_anclas.celda (factorizado como en colae_a2.compat_from,
devolviendo la rebanada (q, pa, pb) del primer candidato aceptado -- mismo orden de candidatos que `celda`).

Objetos, por celda (a,b,J0), k=6, w=2, r=k-w, Omega = V \\ (J0 u {a,b}):
  T   = J0 u T', T' subset Omega, |T'| = r-1 ;  S_T = T u {a,b}  (s = k+1 coordenadas)
  Pi_T = {pi in {0,1}^S : T u {x virtual con fila pi} es compatible}          (pooled sobre rebanadas)
  Pi_T^(sl) = los pi cuya rebanada es sl = (q,pa,pb)                           (por rebanada)
  n0 = #{u in T : base_u = q}  (coordenadas LIBRES: admiten los dos bits),  base_u = deg_T(u)+A_au+A_bu
  n- = #{base_u = q-1} (forzadas a 1),  n+ = #{base_u = q+1} (forzadas a 0)
  mu(Pi) = sum_{pi in Pi} mubar(pi),  mubar(pi) = prod_i p_i^{pi_i} (1-p_i)^{1-pi_i},  p_i = deg_i/m (host)
  disp_T = (sum_Pi mubar^3)(sum_Pi mubar)/(sum_Pi mubar^2)^2   (perdida REAL de la CS con peso producto)

Identidades testeadas (D = N(i) n Omega, i = J0[0]):
  (CD)   sum_{R in A_{t+1}} sum_{x in R n D} N^{D^c \\ R}_{S_x}(pi_x)  ==  sum_{R' in A_t} sum_{y in R' \\ D} N^{D \\ R'}_{S_y}(pi_y)
         y ADEMAS ambos == sum_T sum_{Pi_T} N^{D\\T}(pi) N^{D^c\\T}(pi)   (=> (CD) es tautologia)
  (DIR)  (t+1)|A_{t+1}| == sum_{T:|T' n D|=t} sum_{Pi_T} N^{D\\T}(pi) ;  (r-t)|A_t| == sum_T sum_{Pi_T} N^{D^c\\T}(pi)
  (PAR)  N^U_S(pi) == |U| mubar^U(pi) (1 + D^U(pi)),  D^U = sum_{|J|>=2} c_J bias~^U_J ;  sum_pi mubar^U D^2 == e^U(S)

CRITERIOS PREFIJADOS
 (G2-a) [del encargo] mu(Pi_S) >= 2^{-k/2}/k en >= 90 % de los S (S distintos, y ponderado por #x).
 (G2-a') exponente medio: log2(<mu(Pi_S)>_S)/k en [-0,6, -0,4] (o sea m^{-c/2 - o(1)} EN MEDIA).
 (G2-cd) (CD) izquierda == derecha == suma por T, en TODAS las celdas y t (enteros, 0 fallas), y (DIR) exacta.
 (G2-par) (PAR) exacta a 1e-9 en el sub-host D = N(i) sobre S \\ {i} (la coordenada i es degenerada en D).
 (G2-cs) error real |L/M - 1| <= cota CS sqrt(sum_T e_T / sum_T mu(Pi_T)) en todas las (celda, t) con M > 0.
 (G2-disp) casi-regular eps=0,2: log2(disp_T)/k mediana <= 0,10 (prediccion: (1+eps)^{~k/2} -> 0,13/2 = 0,066)
           y la cota del doc gamma^{2s} es >= 4x mas floja que la real en la mediana.
 (G2-cl) dos clases con pesos (1, delta) y tamanos (1, 1/delta^2): la desigualdad
           |sum_Pi mubar^2 D| <= sqrt(#cl) sqrt(mu(Pi) e) FALLA para delta <= 0,1 (contraejemplo numerico exacto).
Uso: python gate_lema_agregado_g2.py [--m 32 40 48] [--n 30] [--seed 1] [--k8]
     python gate_lema_agregado_g2.py --fase2 --m 32 40 48 --n 8     (Pi_T analitico sobre TODOS los T, forma directa,
                                                                    masas condicionadas por configuracion h, version firmada)
"""
import argparse
import itertools
import math
import sys
import time
from collections import Counter, defaultdict

import numpy as np


# ---------------------------------------------------------------------------------------------
# Predicado (literal de lema_host_anclas.celda, factorizado)
# ---------------------------------------------------------------------------------------------
def compat_slice(alpha, beta, D):
    delta = alpha - beta
    if delta > 1 or delta < -1:
        return None
    cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
    for pa, pb in cand:
        q = alpha + pa
        s = 0
        ok = True
        for d in D:
            ti = q + 1 - d
            if ti != 0 and ti != 1:
                ok = False
                break
            s += ti
        if ok and s + pa + pb == q + 1:
            return (q, pa, pb)
    return None


def cores(adj, m, a, b, J0, k, w, libres):
    """R compatibles con su rebanada (q,pa,pb) y sus grados D en F u {a,b}."""
    pop = int.bit_count
    J0mask = sum(1 << v for v in J0)
    out = []
    for combo in itertools.combinations(libres, k - w):
        Fmask = J0mask
        for v in combo:
            Fmask |= 1 << v
        alpha = pop(adj[a] & Fmask)
        beta = pop(adj[b] & Fmask)
        if alpha - beta > 1 or alpha - beta < -1:
            continue
        Fv = list(J0) + list(combo)
        D = [pop(adj[u] & Fmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1) for u in Fv]
        sl = compat_slice(alpha, beta, D)
        if sl is not None:
            out.append((combo, sl, D))
    return out


def Pi_de_T(adj, a, b, T, PAT):
    """Patrones admisibles de S_T = T u {a,b}. Devuelve lista de (indice de patron, rebanada).
    PAT: matriz (2^(k+1), k+1) de patrones; columnas 0..k-2 = T (en el orden de T), k-1 = bit a, k = bit b."""
    pop = int.bit_count
    Tmask = sum(1 << v for v in T)
    aT = pop(adj[a] & Tmask)
    bT = pop(adj[b] & Tmask)
    base = [pop(adj[u] & Tmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1) for u in T]
    kk = len(T)
    out = []
    for idx in range(PAT.shape[0]):
        pi = PAT[idx]
        pa, pb = int(pi[kk]), int(pi[kk + 1])
        D = [base[t] + int(pi[t]) for t in range(kk)] + [int(pi[:kk].sum()) + pa + pb]
        sl = compat_slice(aT + pa, bT + pb, D)
        if sl is not None:
            out.append((idx, sl))
    return out, base, (aT, bT)


# ---------------------------------------------------------------------------------------------
def gnp(m, seed, p=0.5):
    rng = np.random.default_rng(seed)
    A = (rng.random((m, m)) < p).astype(int)
    A = np.triu(A, 1); return A + A.T


def perfil(m, seed, eta):
    """Casi-regular con perfil lineal de densidades f_i in [0,5-eta, 0,5+eta] (colae_a3.perfil literal)."""
    rng = np.random.default_rng(seed)
    f = 0.5 + eta * (2 * np.arange(m) / (m - 1) - 1); fb = f.mean()
    P = np.clip(np.outer(f, f) / fb, 0, 1)
    A = (rng.random((m, m)) < P).astype(int)
    A = np.triu(A, 1); return A + A.T


def mubar_vec(PAT, p):
    """mubar(pi) para todos los patrones, densidades p (vector de s coordenadas)."""
    return np.prod(np.where(PAT == 1, p[None, :], 1 - p[None, :]), axis=1)


def energia_y_D(A, U, S, p, PAT, subs):
    """Sub-host U, coordenadas S (lista), densidades p (de U). Devuelve N^U(pi) para todo pi, la prediccion
    |U| mubar (1 + D(pi)) via Fourier (orden >= 2) y e^U(S) = sum_{|J|>=2} bias~_J^2 (Parseval)."""
    X = A[np.ix_(U, S)].astype(float)
    xt = (X - p[None, :]) / np.sqrt(p * (1 - p))[None, :]
    biases = {J: xt[:, list(J)].prod(1).mean() for J in subs}
    e = sum(v * v for v in biases.values())
    # N^U(pi) directo
    codes = (X.astype(int) * (1 << np.arange(len(S)))[None, :]).sum(1)
    Npi = np.bincount(codes, minlength=PAT.shape[0]).astype(float)
    # D(pi) = sum_J c_J(pi) bias_J, c_J = prod_{i in J} s_{pi_i} sqrt(p q)/p^{(pi_i)}
    sq = np.sqrt(p * (1 - p))
    cf = np.where(PAT == 1, sq / p, -sq / (1 - p))          # (npat, s): factor por coordenada
    Dpi = np.zeros(PAT.shape[0])
    for J, bJ in biases.items():
        Dpi += cf[:, list(J)].prod(1) * bJ
    mb = mubar_vec(PAT, p)
    return Npi, len(U) * mb * (1 + Dpi), e, mb, Dpi


def q10_50_90(x):
    x = np.asarray(x, float)
    return np.quantile(x, 0.1), np.median(x), np.quantile(x, 0.9)


# ---------------------------------------------------------------------------------------------
def analizar_host(nombre, A, k, w, n_cells, seed, min_F=20, hacer_identidades=True):
    m = len(A); r = k - w; s = k + 1
    adj = [int(sum(int(A[u][v]) << v for v in range(m))) for u in range(m)]
    pcol = A.sum(1) / m
    PAT = np.array([[(idx >> t) & 1 for t in range(s)] for idx in range(1 << s)], int)
    subs = [J for j in range(2, s + 1) for J in itertools.combinations(range(s), j)]
    rng = np.random.default_rng(seed)
    print(f"\n=== {nombre}: m={m} k={k} w={w}  p_col in [{pcol.min():.3f},{pcol.max():.3f}] "
          f"(p+/p- = {pcol.max()/pcol.min():.3f})  2^(-k/2)/k = {2**(-k/2)/k:.4f}")
    # acumuladores (a)
    mu_pool, mu_sl, mu_pool_w, mu_sl_w = [], [], [], []
    frac_forz, n0s, disp_l, ncl_cont, ncl_L2, gam_bound = [], [], [], [], [], []
    por_q = defaultdict(list); por_t1 = defaultdict(list); por_t0 = defaultdict(list)
    # acumuladores (identidades)
    fallas_cd = 0; fallas_dir = 0; ncd = 0; err_par_max = 0.0
    filas_ratio = []   # (celda, t, |A_t|, |A_t+1|, rho_real, rho_prof, errL1, errL0, cotaCS1, cotaCS0)
    ncel = 0
    gam = float(np.sqrt(np.max(np.maximum(pcol / (1 - pcol), (1 - pcol) / pcol))))
    t0 = time.time()
    for ci in range(n_cells):
        a, b = [int(v) for v in rng.choice(m, 2, replace=False)]
        resto = [v for v in range(m) if v not in (a, b)]
        J0 = [int(v) for v in rng.choice(resto, w, replace=False)]
        libres = [v for v in resto if v not in J0]
        fam = cores(adj, m, a, b, J0, k, w, libres)
        if len(fam) < min_F:
            continue
        ncel += 1
        i_anc = J0[0]
        Dset = [v for v in libres if A[i_anc][v]]           # D = N(i) n Omega
        Dc = [v for v in libres if not A[i_anc][v]]
        # --- todas las T' (r-1)-subconjuntos de Omega: Pi_T, mubar ---
        # Para no repetir: cache por T'
        cache = {}

        def get_T(Tp):
            if Tp in cache:
                return cache[Tp]
            T = J0 + list(Tp)
            S = T + [a, b]
            adm, base, ab = Pi_de_T(adj, a, b, T, PAT)
            cache[Tp] = (T, S, adm, base, ab)
            return cache[Tp]

        # (a): S que provienen de cores reales, ponderados por #x
        seenT = set()
        for combo, sl, Dg in fam:
            for x in combo:
                Tp = tuple(v for v in combo if v != x)
                T, S, adm, base, ab = get_T(Tp)
                pS = pcol[S]
                mb = mubar_vec(PAT, pS)
                idx_pool = [i for i, _ in adm]
                idx_sl = [i for i, sl2 in adm if sl2 == sl]
                mp = mb[idx_pool].sum(); ms = mb[idx_sl].sum()
                mu_pool_w.append(mp); mu_sl_w.append(ms)
                if Tp not in seenT:
                    seenT.add(Tp)
                    mu_pool.append(mp); mu_sl.append(ms)
                    q = sl[0]
                    n0 = sum(1 for bu in base if bu == q)
                    nm = sum(1 for bu in base if bu == q - 1); npl = sum(1 for bu in base if bu == q + 1)
                    n0s.append(n0); frac_forz.append((nm + npl) / (k - 1))
                    por_q[q].append(ms)
                    # dispersion real de la CS con peso producto, sobre Pi_T (pooled)
                    mm = mb[idx_pool]
                    disp_l.append((mm ** 3).sum() * mm.sum() / (mm ** 2).sum() ** 2)
                    gam_bound.append(mm.max() / mm.min())
                    ncl_cont.append(len(set(np.round(mm, 12))))
                    # clases con L=2 niveles: redondear p_i a {p-, p+} (mediana como corte)
                    pL = np.where(pS >= np.median(pcol), pcol.max(), pcol.min())
                    mbL = mubar_vec(PAT, pL)[idx_pool]
                    ncl_L2.append(len(set(np.round(mbL, 12))))
                    # por t: D = N(i): t = |T' n D|; patrones con bit i = 1 (van a A_{t+1}) / 0 (A_t)
                    t = sum(1 for v in Tp if A[i_anc][v])
                    pos_i = T.index(i_anc)
                    m1 = mb[[i for i in idx_pool if PAT[i, pos_i] == 1]].sum()
                    m0 = mb[[i for i in idx_pool if PAT[i, pos_i] == 0]].sum()
                    por_t1[t].append(m1); por_t0[t].append(m0)
        if not hacer_identidades:
            continue
        # --- identidades (CD), (DIR), (PAR), cociente real vs modelo producto ---
        Rset = {combo: sl for combo, sl, _ in fam}
        A_t = defaultdict(list)
        for combo in Rset:
            A_t[sum(1 for v in combo if A[i_anc][v])].append(combo)
        Dset_s = set(Dset); Dc_s = set(Dc)
        pD = np.array([A[Dset][:, j].mean() for j in range(m)])     # densidades del sub-host D (columnas)
        pDc = np.array([A[Dc][:, j].mean() for j in range(m)])

        def N_U(Ulist, S, pat_row):
            return sum(1 for z in Ulist if all(A[z][S[j]] == pat_row[j] for j in range(len(S))))

        for t in range(0, r):
            if not A_t[t] and not A_t[t + 1]:
                continue
            # (CD) literal, lado izquierdo
            L = 0
            for combo in A_t[t + 1]:
                F = J0 + list(combo)
                for x in combo:
                    if x not in Dset_s:
                        continue
                    S = [v for v in F if v != x] + [a, b]
                    pat = [A[x][v] for v in S]
                    Ul = [z for z in Dc if z not in combo]
                    L += N_U(Ul, S, pat)
            Rr = 0
            for combo in A_t[t]:
                F = J0 + list(combo)
                for y in combo:
                    if y not in Dc_s:
                        continue
                    S = [v for v in F if v != y] + [a, b]
                    pat = [A[y][v] for v in S]
                    Ul = [z for z in Dset if z not in combo]
                    Rr += N_U(Ul, S, pat)
            # suma por T sobre TODAS las T' con |T' n D| = t
            ST = 0; L1 = 0; L0 = 0; M1 = 0.0; M0 = 0.0; sum_mu1 = 0.0; sum_mu0 = 0.0; sum_e1 = 0.0; sum_e0 = 0.0
            for Tp in itertools.combinations(libres, r - 1):
                if sum(1 for v in Tp if A[i_anc][v]) != t:
                    continue
                T, S, adm, base, ab = get_T(Tp)
                if not adm:
                    continue
                pos_i = T.index(i_anc)
                Sm = [v for v in S if v != i_anc]          # coordenadas sin la degenerada
                cols = [S.index(v) for v in Sm]
                Dl = [z for z in Dset if z not in Tp]; Dcl = [z for z in Dc if z not in Tp]
                # patrones en S\i, codificados
                PATm = PAT[:, cols]
                # conteos directos por patron sobre S (bits completos)
                codesD = Counter(tuple(A[z][v] for v in S) for z in Dl)
                codesDc = Counter(tuple(A[z][v] for v in S) for z in Dcl)
                # modelo producto en S\i
                mbD = mubar_vec(PATm, pD[Sm]); mbDc = mubar_vec(PATm, pDc[Sm])
                for idx, sl in adm:
                    key = tuple(PAT[idx])
                    nD = codesD.get(key, 0); nDc = codesDc.get(key, 0)
                    ST += nD * nDc
                    if PAT[idx, pos_i] == 1:
                        L1 += nD; M1 += len(Dl) * mbD[idx]; sum_mu1 += mbD[idx]
                    else:
                        L0 += nDc; M0 += len(Dcl) * mbDc[idx]; sum_mu0 += mbDc[idx]
                # energias del sub-host sobre S\i (una vez por T)
                subs_m = [J for j in range(2, len(Sm) + 1) for J in itertools.combinations(range(len(Sm)), j)]
                if any(PAT[idx, pos_i] == 1 for idx, _ in adm):
                    Npi, pred, e1, _, _ = energia_y_D(A, Dset, Sm, pD[Sm], PATm[:1 << len(Sm)] if False else
                                                     np.array([[(ix >> t2) & 1 for t2 in range(len(Sm))] for ix in range(1 << len(Sm))]),
                                                     subs_m)
                    err_par_max = max(err_par_max, float(np.abs(Npi - pred).max()))
                    sum_e1 += e1
                if any(PAT[idx, pos_i] == 0 for idx, _ in adm):
                    Npi, pred, e0, _, _ = energia_y_D(A, Dc, Sm, pDc[Sm],
                                                     np.array([[(ix >> t2) & 1 for t2 in range(len(Sm))] for ix in range(1 << len(Sm))]),
                                                     subs_m)
                    err_par_max = max(err_par_max, float(np.abs(Npi - pred).max()))
                    sum_e0 += e0
            ncd += 1
            if not (L == Rr == ST):
                fallas_cd += 1
            if not (L1 == (t + 1) * len(A_t[t + 1]) and L0 == (r - t) * len(A_t[t])):
                fallas_dir += 1
            if len(A_t[t]) and len(A_t[t + 1]) and M0 > 0 and M1 > 0:
                rho_real = len(A_t[t + 1]) / len(A_t[t])
                rho_prof = (r - t) / (t + 1) * M1 / M0
                cs1 = math.sqrt(sum_e1 / sum_mu1) if sum_mu1 > 0 else float('nan')
                cs0 = math.sqrt(sum_e0 / sum_mu0) if sum_mu0 > 0 else float('nan')
                filas_ratio.append((ci, t, len(A_t[t]), len(A_t[t + 1]), rho_real, rho_prof,
                                    L1 / M1 - 1, L0 / M0 - 1, cs1, cs0))
    dt = time.time() - t0
    print(f"  celdas con #F>={min_F}: {ncel}/{n_cells}   S distintos: {len(mu_pool)}   (S,x): {len(mu_pool_w)}   [{dt:.0f} s]")
    umbral = 2 ** (-k / 2) / k
    for nom, arr in (("mu(Pi_S) pooled, S distintos", mu_pool), ("mu(Pi_S) por rebanada, S distintos", mu_sl),
                     ("mu(Pi_S) pooled, pond. #x", mu_pool_w), ("mu(Pi_S) por rebanada, pond. #x", mu_sl_w)):
        arr = np.array(arr)
        a10, a50, a90 = q10_50_90(arr)
        lg = np.log2(arr) / k
        print(f"  {nom:36s}: p10/med/p90 = {a10:.4f}/{a50:.4f}/{a90:.4f}  |  log2/k p10/med/p90 = "
              f"{np.quantile(lg,0.1):+.3f}/{np.median(lg):+.3f}/{np.quantile(lg,0.9):+.3f}  |  "
              f"frac >= 2^(-k/2)/k: {np.mean(arr >= umbral):.3f}  |  log2(<mu>)/k = {np.log2(arr.mean())/k:+.3f}")
    n0s = np.array(n0s); ff = np.array(frac_forz)
    print(f"  coordenadas LIBRES n0 (de k-1={k-1}): distribucion {dict(sorted(Counter(n0s.tolist()).items()))}  "
          f"media {n0s.mean():.2f} ({n0s.mean()/(k-1):.2f} de k-1); fraccion FORZADA media {ff.mean():.2f}")
    print("  por rebanada q: <mu(Pi^sl)> y #S:", {q: (round(float(np.mean(v)), 4), len(v)) for q, v in sorted(por_q.items())})
    print("  por t=|T' n N(i)|: <mu(Pi^(bit i=1))>, <mu(Pi^(bit i=0))>, #T:",
          {t: (round(float(np.mean(por_t1[t])), 4), round(float(np.mean(por_t0[t])), 4), len(por_t1[t])) for t in sorted(por_t1)})
    dl = np.array(disp_l); gb = np.array(gam_bound)
    print(f"  dispersion CS real disp_T: p10/med/p90 = {q10_50_90(dl)[0]:.3f}/{q10_50_90(dl)[1]:.3f}/{q10_50_90(dl)[2]:.3f}  "
          f"log2(disp)/k med = {np.median(np.log2(dl))/k:+.4f}  max = {dl.max():.3f}  |  max/min mubar sobre Pi: med {np.median(gb):.3f} max {gb.max():.3f} "
          f"|  gamma={gam:.3f}, gamma^(2s) = {gam**(2*s):.1f}")
    print(f"  #clases (mubar distintos en Pi_T): continuo med {np.median(ncl_cont):.0f} max {max(ncl_cont)}  vs |Pi_T| med "
          f"{np.median([len(set()) for _ in ()] or [0]) if False else ''}L=2 niveles med {np.median(ncl_L2):.0f} max {max(ncl_L2)}")
    if hacer_identidades:
        print(f"  (CD) izq == der == suma_T: {ncd - fallas_cd}/{ncd} (celda,t)   (DIR) exacta: {ncd - fallas_dir}/{ncd}   "
              f"(PAR) max|N - |U|mubar(1+D)| = {err_par_max:.2e}")
        fr = np.array(filas_ratio)
        if len(fr):
            e_ratio = fr[:, 4] / fr[:, 5] - 1
            viol1 = np.sum(np.abs(fr[:, 6]) > fr[:, 8] + 1e-12); viol0 = np.sum(np.abs(fr[:, 7]) > fr[:, 9] + 1e-12)
            print(f"  cociente |A_t+1|/|A_t| vs modelo producto (n={len(fr)}): err rel p10/med/p90 = "
                  f"{np.quantile(e_ratio,0.1):+.3f}/{np.median(e_ratio):+.3f}/{np.quantile(e_ratio,0.9):+.3f}  max|err| {np.abs(e_ratio).max():.3f}")
            print(f"     error por suma |L1/M1-1|: med {np.median(np.abs(fr[:,6])):.3f} max {np.abs(fr[:,6]).max():.3f}  cota CS med {np.nanmedian(fr[:,8]):.3f}  "
                  f"violaciones {viol1}/{len(fr)}   |   |L0/M0-1|: med {np.median(np.abs(fr[:,7])):.3f} max {np.abs(fr[:,7]).max():.3f}  "
                  f"cota CS med {np.nanmedian(fr[:,9]):.3f}  violaciones {viol0}/{len(fr)}")
            print(f"     cota CS / error real (mediana): {np.nanmedian(fr[:,8]/np.maximum(np.abs(fr[:,6]),1e-9)):.1f}x")
    return dict(mu_pool=mu_pool, mu_sl=mu_sl, n0=n0s, disp=dl)


# ---------------------------------------------------------------------------------------------
def contraejemplo_clases():
    """Dos clases: pesos mubar (1, delta), tamanos (1, N=1/delta^2). Peso producto w = mubar^2 en el error.
    Maximo de |sum_Pi mubar^2 D| sujeto a Parseval sum_Pi mubar D^2 <= e (Lagrange exacto)."""
    print("\n=== (G2-cl) contraejemplo a  |sum_Pi mubar^2 D| / W  <=  sqrt(#cl) sqrt(mu(Pi) e) / W   (2 clases) ===")
    print("   ERROR RELATIVO |sum_Pi mubar^2 D| / W, W = sum_Pi mubar^2, normalizado por sqrt(e):")
    print("   delta     N     real (sup) = sqrt(sum mubar^3)/W   doc = sqrt(#cl / mu(Pi))   doc/real   sqrt(disp_T)*sqrt(1/mu)")
    for delta in (0.5, 0.2, 0.1, 0.05, 0.01):
        N = round(1 / delta ** 2)
        mus = np.array([1.0] + [delta] * N)
        W = (mus ** 2).sum(); mu = mus.sum()
        sup = math.sqrt((mus ** 3).sum()) / W            # D = lambda*mubar en Pi satura la CS ponderada
        doc = math.sqrt(2 / mu)
        disp = (mus ** 3).sum() * mus.sum() / W ** 2
        print(f"   {delta:5.2f} {N:6d}   {sup:12.4f}                    {doc:12.4f}          {doc/sup:6.3f}     {math.sqrt(disp/mu):10.4f}")
    print("   (doc/real < 1 => la cota escrita con sqrt(#clases) es FALSA para el peso producto; la correcta es "
          "sqrt(disp_T * e / mu(Pi)), disp_T = (sum mubar^3)(sum mubar)/(sum mubar^2)^2 >= 1)")
    # ajuste del exponente de la masa admisible media (fase 2, log2<mu>_adm/k) como a + b/k
    print("\n=== ajuste a + b/k del exponente medido log2(<mu(Pi_T)>_adm)/k (fase 2, gnp) ===")
    for m, pts in ((32, {6: -0.8395, 7: -0.8177, 8: -0.7811}), (40, {6: -0.8112, 7: -0.7993, 8: -0.7695})):
        ks = np.array(sorted(pts)); ys = np.array([pts[k] for k in ks])
        b, a = np.polyfit(1 / ks, ys, 1)
        print(f"   m={m}: a = {a:+.3f} (exponente asintotico por k; el doc usa -0,5)  b = {b:+.2f}   "
              f"=> mu ~ m^{{{a:.2f} c}};  error sqrt(e/mu) = m^{{({1-a:.2f} c - 1)/2}}: c=0,52 -> {((1-a)*0.52-1)/2:+.4f}, "
              f"c=0,5356 -> {((1-a)*0.5356-1)/2:+.4f}, c=0,5224 -> {((1-a)*0.5224-1)/2:+.4f};  cierre c < {1/(1-a):.3f}")
    # el costo de condicionar a las otras w-1 anclas: error 2^{(w-1)/2} m^{-0,11}; contra la tolerancia de la vara 0,9414^r
    print("\n=== 3bis: hasta que w = delta*k cubre la cadena condicional (error 2^{(w-1)/2} m^{-x} vs 0,9414^{k-w}) ===")
    for x, nom in ((0.11, "doc"), (0.079, "masa medida")):
        bits = x / 0.52; tol = -math.log2(0.9414)
        dmax = (bits - tol) / (0.5 + tol)
        print(f"   {nom:12s}: m^-{x} = 2^-{bits:.3f}k ; tolerancia 2^-{tol:.3f}r ; cadena de §3bis cubre solo w <= {dmax:.2f} k")
        print(f"   {'':12s}  version FIRMADA (|chi|=1, error ABSOLUTO m^-{x}): cubre todo w, margen {bits - tol:.3f} bits/k > 0: {bits > tol}")


def exponentes():
    print("\n=== (d) bookkeeping de exponentes, formula (3c/2 - 1)/2 + eta  y  c - 1 + 2eta,  -c/2 ===")
    for nom, c in (("A2/doc c=0,52", 0.52), ("T1 c=0,5356", 0.5356), ("T2 c=0,5224", 0.5224)):
        print(f"   {nom:16s}: e(S) exp = {c-1:+.4f}+2eta ; mu exp = {-c/2:+.4f} ; error = {(1.5*c-1)/2:+.4f}+eta ; "
              f"cruzado (producto) = {1.5*c-1:+.4f}+2eta ; c<2/3: {c < 2/3}")
    # perdida de dispersion en el peso producto (si se insistiera en la forma (CD)): (1+eps)^{k/4}... en exponente de m
    for eps, pm in ((0.2, 0.5), (0.2, 0.54), (0.1, 0.5), (0.07, 0.5)):
        pp = pm * (1 + eps); qq = 1 - pp; qm = 1 - pm
        rr = (pp * qm) / (qq * pm)                     # cociente de pesos al mover UN uno de p- a p+
        for c in (0.52,):
            # max/min sobre Pi: (rr)^{n0/2}, n0 ~ k/2 => rr^{k/4}; perdida en el error sqrt => rr^{k/8}
            print(f"   eps={eps} p-={pm}: r+/r- = {rr:.3f}; max/min mubar sobre Pi ~ r^(k/4) = m^{c*math.log2(rr)/4:+.4f}; "
                  f"perdida en el error sqrt = m^{c*math.log2(rr)/8:+.4f}  (cota gamma^s del doc: m^{c*math.log2(math.sqrt(max(pp/qq,qq/pp))):+.4f})")


# =============================================================================================
# FASE 2 (gate, 03/09 tarde): Pi_T ANALITICO para TODOS los (k-1)-conjuntos T (no solo los que salen
# de cores), forma DIRECTA (DIR) con peso mubar (sin producto de pesos), masas condicionadas a la
# configuracion h de las anclas, y la version FIRMADA (paridad) del conteo.
#
# Objetos (por celda (a,b,J0); T = J0 u T', T' subset Omega, |T'| = r-1; S = T u {a,b}; U = V \ S, |U| = m-s):
#   Pi_T   = patrones pi in {0,1}^S tales que T u {x con fila pi} es compatible (predicado compat_slice literal)
#   mu(Pi_T) = sum_{Pi_T} mubar(pi), mubar con las densidades p_i = deg_i/m del host (columna)
#   Pi_T^(h) = los pi con configuracion de bits altos h in {0,1}^w en las anclas;  Pi_T^(i=1) = bit i de x = 1
#   adm = {T : Pi_T no vacio};  real = {T : algun z in U tiene fila en Pi_T}
# CRITERIOS PREFIJADOS (fase 2)
#  (F2-0) Pi analitico == Pi_de_T (fuerza bruta, 2^s patrones) en TODOS los T de 3 celdas a k=6: 0 diferencias
#         (en |Pi_T|, mu(Pi_T) a 1e-12 y en las masas por configuracion h).
#  (F2-a) exponente de la masa admisible PROMEDIO UNIFORME sobre T adm (la que entra en la CS sobre T):
#         log2(<mu(Pi_T)>_{T adm})/k. El doc necesita >= -c/2 - o(1) = -0,5 - o(1). Se reporta a k = 6,7,8 y la
#         tendencia; criterio: log2(<mu>_adm)/k >= -0,60 en todos los (m,k) (si no, el exponente del doc es falso
#         en mas de 0,1 en la escala -c/2).
#  (F2-a2) fraccion de T adm con mu(Pi_T) >= 2^{-k/2}/k (criterio (a) del encargo, sobre T adm uniforme y sobre
#         T que provienen de cores) >= 0,90.
#  (F2-h) masa condicionada a la configuracion h de las w anclas: <mu(Pi_T^(h))>_{T adm} / <mu(Pi_T)>_{T adm}.
#         Prediccion del gate: ~ 2^{-w} (cada ancla cuesta un factor 1/2 en promedio, libre o forzada).
#         Si <= 2^{-w} * 2 en todas las (m, k, w) => el "condicionar es gratis" de §3bis es FALSO en la masa.
#  (F2-dir) forma directa: (t+1)|A_{t+1}| == sum_{T adm, |T' n D| = t} sum_{Pi_T^(i=1)} N_U(pi) EXACTA (enteros),
#         y el error |L/M - 1| (M = |U| sum mubar) respeta la CS  sqrt(sum_T e_T / sum_T mu_T)  con e_T la energia
#         de S en U (Parseval en U, con las densidades de U): 0 violaciones. Se reporta cota/real.
#  (F2-sg) version firmada: |sum_T sum_{Pi_T} chi(pi) (N_U - |U| mubar)| / sum_T |U| mu(Pi_T)  <=  la MISMA cota CS
#         (|chi| = 1): 0 violaciones; y se reporta |par_host - par_modelo| (absoluto) contra m^{-0,11}.
# =============================================================================================
def poly_free(ps):
    """Coeficientes de prod_u (q_u + p_u z): coef[j] = masa producto de elegir exactamente j unos entre los libres."""
    coef = np.array([1.0])
    for p in ps:
        coef = np.convolve(coef, np.array([1 - p, p]))
    return coef


def Pi_analitico(base, aT, bT, pS, anc_pos, w):
    """Pi_T por rebanadas sin enumerar patrones. base[u] = deg_T(u)+A_au+A_bu (u in T, orden de T);
    pS = densidades de S = T + [a, b]; anc_pos = posiciones de las anclas en T.
    Devuelve (n_pat, mu_total, mu_h (dict h->masa), mu_bit (dict pos->masa con pi_pos = 1), n0, slice_info).
    Reproduce compat_slice literal: delta = alpha - beta in {-1,0,1}, cand por delta, q = alpha + pa,
    D_i in {q, q+1} para todo i in F = T u {x}, y #low + pa + pb = q + 1."""
    kk = len(base)
    base = np.asarray(base)
    n_pat = 0; mu_tot = 0.0
    mu_h = defaultdict(float); mu_bit = defaultdict(float); n0_rep = None
    for pia in (0, 1):
        for pib in (0, 1):
            alpha = aT + pia; beta = bT + pib
            delta = alpha - beta
            if delta > 1 or delta < -1:
                continue
            cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
            for pa, pb in cand:
                q = alpha + pa
                if np.any(base < q - 1) or np.any(base > q + 1):
                    continue
                forz1 = base == q - 1; forz0 = base == q + 1; free = base == q
                nm = int(forz1.sum()); n0 = int(free.sum())
                # x: D_x = nm + j + pia + pib in {q, q+1}; #low_T = nm + (n0 - j); t_x = q+1-D_x;
                # condicion: #low_T + t_x + pa + pb = q + 1
                sols = []
                for Dx in (q, q + 1):
                    j = Dx - nm - pia - pib
                    if j < 0 or j > n0:
                        continue
                    tx = q + 1 - Dx
                    if nm + (n0 - j) + tx + pa + pb == q + 1:
                        sols.append(j)
                if not sols:
                    continue
                n0_rep = n0
                wab = (pS[kk] if pia else 1 - pS[kk]) * (pS[kk + 1] if pib else 1 - pS[kk + 1])
                wforz = float(np.prod(pS[:kk][forz1])) * float(np.prod(1 - pS[:kk][forz0]))
                free_idx = np.flatnonzero(free)
                for j in sols:
                    n_pat += math.comb(n0, j)
                    coef = poly_free(pS[:kk][free_idx])
                    mu_tot += wab * wforz * coef[j]
                    # configuraciones h de las anclas: h_i = [D_i == q+1]
                    anc_forz_h = {}
                    anc_free = []
                    for i_pos in anc_pos:
                        if forz1[i_pos]:
                            anc_forz_h[i_pos] = 0        # pi = 1 forzado -> D = q -> bajo
                        elif forz0[i_pos]:
                            anc_forz_h[i_pos] = 1        # pi = 0 forzado -> D = q+1 -> alto
                        else:
                            anc_free.append(i_pos)
                    others = [u for u in free_idx if u not in anc_free]
                    coef_o = poly_free(pS[:kk][others])
                    for hbits in itertools.product((0, 1), repeat=len(anc_free)):
                        j2 = j - sum(hbits)
                        if j2 < 0 or j2 >= len(coef_o):
                            continue
                        wanc = 1.0
                        for i_pos, hb in zip(anc_free, hbits):
                            wanc *= pS[i_pos] if hb else 1 - pS[i_pos]
                        h = tuple(anc_forz_h[i_pos] if i_pos in anc_forz_h else hbits[anc_free.index(i_pos)]
                                  for i_pos in anc_pos)
                        mu_h[h] += wab * wforz * wanc * coef_o[j2]
                    # masa con bit pos = 1 (para la forma directa con D = N(i), i = anc_pos[0])
                    for i_pos in anc_pos[:1]:
                        if forz1[i_pos]:
                            mu_bit[i_pos] += wab * wforz * coef[j]
                        elif forz0[i_pos]:
                            pass
                        else:
                            others = [u for u in free_idx if u != i_pos]
                            coef_o = poly_free(pS[:kk][others])
                            if j - 1 >= 0 and j - 1 < len(coef_o):
                                mu_bit[i_pos] += wab * wforz * pS[i_pos] * coef_o[j - 1]
    return n_pat, mu_tot, dict(mu_h), dict(mu_bit), n0_rep


def fase2_host(nombre, A, k, w, n_cells, seed, validar=False, directo=True, max_T_directo=None):
    m = len(A); r = k - w; s = k + 1
    adj = [int(sum(int(A[u][v]) << v for v in range(m))) for u in range(m)]
    pcol = A.sum(1) / m
    pop = int.bit_count
    rng = np.random.default_rng(seed)
    umbral = 2 ** (-k / 2) / k
    print(f"\n=== FASE2 {nombre}: m={m} k={k} w={w} r-1={r-1}  p_col in [{pcol.min():.3f},{pcol.max():.3f}]  2^(-k/2)/k = {umbral:.4f}")
    PAT = np.array([[(idx >> t) & 1 for t in range(s)] for idx in range(1 << s)], int) if validar else None
    tot = dict(nT=0, nadm=0, nreal=0, mu_adm=[], mu_real=[], npat=[], n0=[], muh_frac=defaultdict(float),
               muh_pos=defaultdict(int), mu_core_w=[], fallas_val=0, nval=0)
    dir_rows = []; sg_rows = []
    t0 = time.time()
    for ci in range(n_cells):
        a, b = [int(v) for v in rng.choice(m, 2, replace=False)]
        resto = [v for v in range(m) if v not in (a, b)]
        J0 = [int(v) for v in rng.choice(resto, w, replace=False)]
        libres = [v for v in resto if v not in J0]
        i_anc = J0[0]
        # (DIR) acumuladores por t: L (conteo real), M (modelo), sum_e, sum_mu, y firmado
        acc = defaultdict(lambda: dict(L=0, M=0.0, se=0.0, smu=0.0))
        sg = dict(Lsg=0.0, Msg=0.0, den_real=0, den_mod=0.0, se=0.0, smu=0.0)
        n_adm_cell = 0
        for Tp in itertools.combinations(libres, r - 1):
            T = J0 + list(Tp)
            S = T + [a, b]
            Tmask = sum(1 << v for v in T)
            aT = pop(adj[a] & Tmask); bT = pop(adj[b] & Tmask)
            base = [pop(adj[u] & Tmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1) for u in T]
            pS = pcol[S]
            npat, mu, muh, mubit, n0 = Pi_analitico(base, aT, bT, pS, list(range(w)), w)
            tot['nT'] += 1
            if validar:
                adm, _, _ = Pi_de_T(adj, a, b, T, PAT)
                tot['nval'] += 1
                if adm:
                    idx = [i for i, _ in adm]
                    mb = mubar_vec(PAT, pS)[idx]
                    mu_bf = mb.sum()
                    # masas por configuracion (fuerza bruta): h_i = [base_i + pi_i == q+1]
                    muh_bf = defaultdict(float)
                    for (i2, sl), mbv in zip(adm, mb):
                        q = sl[0]
                        h = tuple(1 if base[i_pos] + PAT[i2, i_pos] == q + 1 else 0 for i_pos in range(w))
                        muh_bf[h] += mbv
                    ok = (npat == len(adm) and abs(mu - mu_bf) < 1e-12 and
                          all(abs(muh.get(h, 0.0) - muh_bf.get(h, 0.0)) < 1e-12 for h in set(muh) | set(muh_bf)))
                else:
                    ok = (npat == 0)
                if not ok:
                    tot['fallas_val'] += 1
            if npat == 0:
                continue
            n_adm_cell += 1
            tot['nadm'] += 1; tot['mu_adm'].append(mu); tot['npat'].append(npat); tot['n0'].append(n0)
            for h, v in muh.items():
                tot['muh_frac'][h] += v
                tot['muh_pos'][h] += 1
            if not directo or (max_T_directo and n_adm_cell > max_T_directo):
                continue
            # conteo real en U = V \ S
            U = [z for z in range(m) if z not in S]
            X = A[np.ix_(U, S)]
            pU = X.mean(0)
            # patrones admisibles reales: chequear cada fila de U con compat_slice (predicado literal)
            realizado = False
            Lsg_T = 0.0; L1_T = 0
            for row in X:
                D = [base[t2] + int(row[t2]) for t2 in range(len(T))] + [int(row[:len(T)].sum()) + int(row[-2]) + int(row[-1])]
                sl = compat_slice(aT + int(row[-2]), bT + int(row[-1]), D)
                if sl is None:
                    continue
                realizado = True
                q = sl[0]
                hsum = sum(1 for i_pos in range(w) if D[i_pos] == q + 1)
                Lsg_T += (-1) ** hsum
                sg['den_real'] += 1
                if row[0] == 1:          # bit del ancla i_anc = J0[0], posicion 0 de T
                    L1_T += 1
            if realizado:
                tot['nreal'] += 1; tot['mu_real'].append(mu)
            # energia de S en U con las densidades de U (Parseval exacto en U) -- orden >= 2
            if np.all(pU > 0) and np.all(pU < 1):
                xt = (X - pU[None, :]) / np.sqrt(pU * (1 - pU))[None, :]
                # e_U(S) = sum_{|J|>=2} bias_J^2 = (1/|U|^2) sum_{z,z'} prod_i (1 + xt_zi xt_z'i) - 1 - sum_i bias_i^2(=0)
                # forma cerrada: sum_J bias_J^2 = (1/|U|^2) sum_{z,z'} prod_i (1 + xt_zi xt_z'i)  (incluye J vacio = 1, |J|=1 = 0)
                Pm = np.ones((len(U), len(U)))
                for i2 in range(s):
                    Pm *= 1 + np.outer(xt[:, i2], xt[:, i2])
                eU = Pm.sum() / len(U) ** 2 - 1
                mu_U = Pi_analitico(base, aT, bT, pU, list(range(w)), w)
                muU = mu_U[1]; mubitU = mu_U[3].get(0, 0.0)
            else:
                continue
            t = sum(1 for v in Tp if A[i_anc][v])
            d = acc[t]
            d['L'] += L1_T; d['M'] += len(U) * mubitU; d['se'] += eU; d['smu'] += mubitU
            # firmado: modelo = |U| sum_h (-1)^{|h|} mu_h  (con densidades de U)
            Msg_T = len(U) * sum(((-1) ** sum(h)) * v for h, v in mu_U[2].items())
            sg['Lsg'] += Lsg_T; sg['Msg'] += Msg_T; sg['den_mod'] += len(U) * muU; sg['se'] += eU; sg['smu'] += muU
        for t, d in sorted(acc.items()):
            if d['M'] > 0 and d['smu'] > 0:
                dir_rows.append((ci, t, d['L'], d['M'], d['L'] / d['M'] - 1, math.sqrt(d['se'] / d['smu'])))
        if sg['den_mod'] > 0:
            sg_rows.append((ci, sg['Lsg'], sg['Msg'], sg['den_real'], sg['den_mod'],
                            abs(sg['Lsg'] - sg['Msg']) / sg['den_mod'], math.sqrt(sg['se'] / sg['smu']),
                            (sg['Lsg'] / sg['den_real'] if sg['den_real'] else float('nan')), sg['Msg'] / sg['den_mod']))
    dt = time.time() - t0
    mu_adm = np.array(tot['mu_adm']); npat = np.array(tot['npat']); n0 = np.array(tot['n0'])
    print(f"  T totales {tot['nT']}  adm {tot['nadm']} ({tot['nadm']/tot['nT']:.4f})  realizados {tot['nreal']}  [{dt:.0f} s]"
          + (f"   (F2-0) validacion Pi analitico vs fuerza bruta: {tot['nval']-tot['fallas_val']}/{tot['nval']}" if validar else ""))
    if len(mu_adm):
        lg = np.log2(mu_adm) / k
        print(f"  (F2-a) <mu(Pi_T)>_adm = {mu_adm.mean():.5f}  log2/k = {np.log2(mu_adm.mean())/k:+.4f}   "
              f"[mediana mu {np.median(mu_adm):.5f}, log2(med)/k {np.log2(np.median(mu_adm))/k:+.4f}]   -c/2 = -0,5"
              f"   |Pi_T| p10/med/p90 = {np.quantile(npat,.1):.0f}/{np.median(npat):.0f}/{np.quantile(npat,.9):.0f}  2^-s = {2**-s:.5f}")
        print(f"  (F2-a2) frac T adm con mu >= 2^(-k/2)/k: {np.mean(mu_adm >= umbral):.3f}"
              + (f"  | sobre T realizados: {np.mean(np.array(tot['mu_real']) >= umbral):.3f}  <mu>_real = {np.mean(tot['mu_real']):.5f} log2/k {np.log2(np.mean(tot['mu_real']))/k:+.4f}" if tot['mu_real'] else ""))
        print(f"  n0 (libres, de k-1={k-1}): {dict(sorted(Counter(n0.tolist()).items()))}  media {n0.mean():.2f} = {n0.mean()/(k-1):.2f}(k-1)")
        S_mu = mu_adm.sum()
        fr = {h: v / S_mu for h, v in sorted(tot['muh_frac'].items())}
        print(f"  (F2-h) masa condicionada por configuracion h (fraccion de la masa total): {{{', '.join(f'{h}: {v:.4f}' for h, v in fr.items())}}}"
              f"  2^-w = {2**-w:.4f}  max/2^-w = {max(fr.values())/2**-w:.2f}"
              f"  | frac. de T adm que admiten cada h: {{{', '.join(f'{h}: {tot['muh_pos'][h]/tot['nadm']:.3f}' for h in sorted(tot['muh_pos']))}}}")
        # ancla i = J0[0]: masa condicionada a h_{otras} para el cociente de dos puntos de h_i
        if w >= 2:
            for h_oth in itertools.product((0, 1), repeat=w - 1):
                m1 = sum(v for h, v in tot['muh_frac'].items() if h[1:] == h_oth and h[0] == 1)
                m0 = sum(v for h, v in tot['muh_frac'].items() if h[1:] == h_oth and h[0] == 0)
                print(f"      h_otras={h_oth}: masa(h_i=1)/total = {m1/S_mu:.4f}  masa(h_i=0)/total = {m0/S_mu:.4f}  "
                      f"(cada una deberia ser ~ m^{{-c/2}} para el error m^{{-0,11}}; es <mu>*{(m1+m0)/S_mu:.3f})")
    if dir_rows:
        fr_ = np.array(dir_rows)
        viol = int(np.sum(np.abs(fr_[:, 4]) > fr_[:, 5] + 1e-12))
        print(f"  (F2-dir) forma directa D=N(i): n={len(fr_)} (celda,t)   |L/M-1| med {np.median(np.abs(fr_[:,4])):.3f} max {np.abs(fr_[:,4]).max():.3f}   "
              f"cota CS med {np.median(fr_[:,5]):.3f}   violaciones {viol}/{len(fr_)}   cota/real med {np.median(fr_[:,5]/np.maximum(np.abs(fr_[:,4]),1e-9)):.1f}x")
    if sg_rows:
        sr = np.array(sg_rows)
        viol = int(np.sum(sr[:, 5] > sr[:, 6] + 1e-12))
        print(f"  (F2-sg) firmado: n={len(sr)} celdas  |sum chi(N - modelo)|/den_mod med {np.median(sr[:,5]):.4f} max {sr[:,5].max():.4f}  "
              f"cota CS med {np.median(sr[:,6]):.3f}  violaciones {viol}/{len(sr)}   |par_host - par_mod| med {np.nanmedian(np.abs(sr[:,7]-sr[:,8])):.4f}  "
              f"m^-0,11 = {m**-0.11:.3f}   par_mod med {np.median(np.abs(sr[:,8])):.4f}  par_host med {np.nanmedian(np.abs(sr[:,7])):.4f}")
    return tot


def fase2(args):
    print("\n################ FASE 2: Pi_T analitico sobre TODOS los T, forma directa, masas condicionadas ################")
    # (F2-0) validacion a k=6 (fuerza bruta 128 patrones), pocas celdas
    fase2_host("val_gnp_m24", gnp(24, 124), 6, 2, 3, args.seed, validar=True, directo=False)
    fase2_host("val_perfil_m24", perfil(24, 125, 0.125), 6, 2, 3, args.seed, validar=True, directo=False)
    fase2_host("val_gnp_m28_w3", gnp(28, 128), 6, 3, 3, args.seed, validar=True, directo=False)
    for m in args.m:
        fase2_host(f"gnp_m{m}", gnp(m, 100 + m), 6, 2, args.n, args.seed, directo=True)
    fase2_host("casireg_eps0.2_m48", perfil(48, 148, 0.04545), 6, 2, args.n, args.seed, directo=True)
    fase2_host("ancho_P1_m48", perfil(48, 149, 0.125), 6, 2, args.n, args.seed, directo=True)
    # tendencia en k (sin conteo directo salvo pocas T): k = 7, 8 a m = 32, 40 ; w = 2, 3, 4 a k = 8
    fase2_host("gnp_m32_k7", gnp(32, 132), 7, 2, 4, args.seed, directo=False)
    fase2_host("gnp_m40_k7", gnp(40, 140), 7, 2, 3, args.seed, directo=False)
    fase2_host("gnp_m32_k8_w2", gnp(32, 132), 8, 2, 2, args.seed, directo=False)
    fase2_host("gnp_m32_k8_w3", gnp(32, 132), 8, 3, 2, args.seed, directo=False)
    fase2_host("gnp_m32_k8_w4", gnp(32, 132), 8, 4, 3, args.seed, directo=False)
    fase2_host("gnp_m40_k8_w2", gnp(40, 140), 8, 2, 1, args.seed, directo=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fase2", action="store_true")
    ap.add_argument("--m", type=int, nargs="+", default=[32, 40, 48])
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--k8", action="store_true", help="tendencia en k: k=8 en m=40, pocas celdas, sin identidades")
    a = ap.parse_args()
    if a.fase2:
        fase2(a)
        return
    k, w = 6, 2
    exponentes()
    contraejemplo_clases()
    for m in a.m:
        analizar_host(f"gnp_m{m}", gnp(m, 100 + m), k, w, a.n, a.seed)
    # casi-regular eps = 0,2: f in [0,5-eta, 0,5+eta], (0,5+eta)/(0,5-eta) = 1,2 => eta = 0,04545
    analizar_host("casireg_eps0.2_m48", perfil(48, 148, 0.04545), k, w, a.n, a.seed)
    # (P1) ancho: p in [0,4, 0,65] => f = 0,525 +- 0,125
    analizar_host("ancho_P1_m48", perfil(48, 149, 0.125) if False else
                  (lambda rng: (lambda P: (lambda B: B + B.T)(np.triu((rng.random((48, 48)) < P).astype(int), 1)))(
                      np.clip(np.outer(0.525 + 0.125 * (2 * np.arange(48) / 47 - 1), 0.525 + 0.125 * (2 * np.arange(48) / 47 - 1)) / 0.525, 0, 1)))(
                      np.random.default_rng(149)), k, w, a.n, a.seed)
    if a.k8:
        analizar_host("gnp_m40_k8", gnp(40, 140), 8, 2, 4, a.seed, min_F=20, hacer_identidades=False)


if __name__ == "__main__":
    main()
