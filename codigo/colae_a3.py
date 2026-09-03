"""(COLA-e) A3: ¿la vara necesita (COLA-e) o le alcanza MARKOV?  Contabilidad tipico/atipico por celda con
la medida nu_w CORRECTA (peso den^2 por celda, TD_cierre §3.2), y estabilidad de "tipico" bajo el switching
R -> R - x + y de lema_host_casi_regular §3.3.

Objeto. Par deficiente (a,b) FIJO. F(a,b) = k-conjuntos F de V\\{a,b} compatibles (predicado EXACTO de
lema_host_anclas.celda, vectorizado; la version escalar se conserva como control y se cruza en (A3-0)).
Celda c = J0 (|J0| = w), F_c = {F in F(a,b): F ⊇ J0}, den_c = |F_c|, sg_F = (-1)^{sum_{i in J0} h_i},
T_c = sum sg_F, s_c = |T_c|/den_c, nu_w(c) = den_c^2 / sum den^2, Lambda_w = sum T_c^2 / sum den_c^2.
Energia e(F) = sum_{J ⊆ F, |J| >= 2} bias_J^2 con x~ centrada por pares (HG12), como k3_cola_energia.py.
Tipico: e(F) <= tau, tau = C * E_unif[e] (E_unif sobre k-conjuntos uniformes de V\\{a,b}).
phi_c = |F_c^atyp| / den_c.   D(F) = sum_{J0 ⊆ F} den(J0)  (peso "par" del core).

CRITERIOS, FIJADOS ANTES DE MEDIR
 (A3-0) el enumerador vectorizado coincide con lema_host_anclas.celda (literal) en 20 celdas por host: 0 diferencias.
 (A3-1) identidad E_nu[phi] = sum_{F atyp} D(F) / sum_F D(F), y E_nu[E_{F_c}[e]] = sum_F e(F) D(F) / sum_F D(F):
        exactas a 1e-9 (es bookkeeping: verifica que la contabilidad del documento es la que corre).
 (A3-2) tipicos >= 90 % con C = 2, tanto entre k-conjuntos uniformes como entre cores compatibles, en gnp/bloques/p=0,6.
        En perfil eta=0,15 (cola real, cv 0,5 en k3_cola) se reporta.
 (A3-3) salidas del switching: fraccion de movimientos (R,x,u)->y con R tipico y R' = R-x+y atipico <= 10 %;
        y sanidad de §3.3: 100 % de las imagenes son compatibles con h_i flipeado y mismo (q,pa,pb).
 (A3-4) Lambda^D / Lambda en [0,5, 2]: la ponderacion den^2 (par) no cambia la seleccion de energia mas de 2x
        (instrumento a m = 48; el contenido asintotico es la desigualdad (4a-nu) del documento).
 (A3-5) e_x(F)/e(F) (energia que se lleva UN vertice) mediana en [0,3, 0,7]: la clausula "max_x e_x <= C' E[e]/k"
        del encargo es falsa por un factor ~k/2 porque el orden dominante es j ~ k/2.
Uso: python colae_a3.py [--m 48] [--k 6] [--pares 2] [--C 2] [--ncel_sw 60]
"""
import argparse
import itertools
import random
import sys

import numpy as np

# ----------------------------------------------------------------------------- hosts (k3_cola_energia.py)


def gnp(m, seed, p=0.5):
    rng = np.random.default_rng(seed)
    A = (rng.random((m, m)) < p).astype(int)
    A = np.triu(A, 1); return A + A.T


def perfil(m, seed, eta):
    rng = np.random.default_rng(seed)
    f = 0.5 + eta * (2 * np.arange(m) / (m - 1) - 1); fb = f.mean()
    P = np.clip(np.outer(f, f) / fb, 0, 1)
    A = (rng.random((m, m)) < P).astype(int)
    A = np.triu(A, 1); return A + A.T


def bloques(m, seed):
    rng = np.random.default_rng(seed)
    p = np.where(np.arange(m) < m // 2, 0.50, 0.544)
    P = (p[:, None] + p[None, :]) / 2
    A = (rng.random((m, m)) < P).astype(int)
    A = np.triu(A, 1); return A + A.T


def centrada_pares(A):
    m = len(A)
    f = A.sum(1) / m; fb = f.mean()
    Q = np.clip(np.outer(f, f) / fb, 1e-6, 1 - 1e-6)
    X = (A - Q) / np.sqrt(Q * (1 - Q))
    np.fill_diagonal(X, 0.0)
    return X


# ----------------------------------------------------------------------------- predicado literal (lema_host_anclas.celda)


def celda(adj, m, a, b, J0, k, w):
    """Devuelve lista de vectores h (bits altos de las anclas) de los cores compatibles."""
    pop = int.bit_count
    resto = [v for v in range(m) if v not in (a, b)]
    libres = [v for v in resto if v not in J0]
    J0mask = sum(1 << v for v in J0)
    hs = []
    for combo in itertools.combinations(libres, k - w):
        Fmask = J0mask
        for v in combo:
            Fmask |= 1 << v
        alpha = pop(adj[a] & Fmask)
        beta = pop(adj[b] & Fmask)
        delta = alpha - beta
        if delta > 1 or delta < -1:
            continue
        Fv = list(J0) + list(combo)
        D = [pop(adj[u] & Fmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1) for u in Fv]
        cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
        for pa, pb in cand:
            q = alpha + pa
            ok = True
            s = 0
            for i in range(k):
                ti = q + 1 - D[i]
                if ti != 0 and ti != 1:
                    ok = False
                    break
                s += ti
            if ok and s + pa + pb == q + 1:
                hs.append([1 if D[i] == q + 1 else 0 for i in range(w)])
                break
    return hs


# ----------------------------------------------------------------------------- enumerador vectorizado de F(a,b)


def combos_tail(t, r):
    return np.array(list(itertools.combinations(range(t), r)), dtype=np.int16).reshape(-1, r)


def enumerar(A, a, b, k):
    """Todos los k-conjuntos compatibles de V\\{a,b}. Devuelve F (N x k, vertices ordenados), q, pa, pb, D (N x k)."""
    m = len(A)
    resto = np.array([v for v in range(m) if v not in (a, b)])
    n = len(resto)
    cache = {}
    Fs, Qs, PAs, PBs, Ds = [], [], [], [], []
    for i1 in range(n):
        for i2 in range(i1 + 1, n):
            t = n - i2 - 1
            if t < k - 2:
                continue
            if t not in cache:
                cache[t] = combos_tail(t, k - 2)
            tail = cache[t] + (i2 + 1)
            idx = np.concatenate([np.full((len(tail), 1), i1, np.int16), np.full((len(tail), 1), i2, np.int16), tail], 1)
            F = resto[idx]                                              # N x k
            alpha = A[a][F].sum(1); beta = A[b][F].sum(1); delta = alpha - beta
            ok = np.abs(delta) <= 1
            if not ok.any():
                continue
            F, alpha, beta, delta = F[ok], alpha[ok], beta[ok], delta[ok]
            D = np.zeros(F.shape, int)
            for j in range(k):
                D += A[F, F[:, j][:, None]]
            D += A[a][F] + A[b][F]
            acc = np.zeros(len(F), bool); Q = np.zeros(len(F), int); PA = np.zeros(len(F), int); PB = np.zeros(len(F), int)
            # candidatos en el orden literal: delta=1 -> (0,1); delta=-1 -> (1,0); delta=0 -> (0,0) luego (1,1)
            for pa, pb, sel in ((0, 1, delta == 1), (1, 0, delta == -1), (0, 0, delta == 0), (1, 1, delta == 0)):
                cand = sel & ~acc
                if not cand.any():
                    continue
                q = alpha + pa
                T = q[:, None] + 1 - D
                good = cand & ((T == 0) | (T == 1)).all(1) & (T.sum(1) + pa + pb == q + 1)
                acc |= good; Q[good] = q[good]; PA[good] = pa; PB[good] = pb
            if acc.any():
                Fs.append(F[acc]); Qs.append(Q[acc]); PAs.append(PA[acc]); PBs.append(PB[acc]); Ds.append(D[acc])
    if not Fs:
        return np.zeros((0, k), int), np.zeros(0, int), np.zeros(0, int), np.zeros(0, int), np.zeros((0, k), int)
    return np.concatenate(Fs), np.concatenate(Qs), np.concatenate(PAs), np.concatenate(PBs), np.concatenate(Ds)


# ----------------------------------------------------------------------------- energias


def subsets_ge2(k):
    return [J for j in range(2, k + 1) for J in itertools.combinations(range(k), j)]


def energias_cores(X, F, subs):
    """e(F) para cada fila de F (N x k) y la energia por vertice e_x(F) (N x k)."""
    N, k = F.shape
    e = np.zeros(N); ex = np.zeros((N, k))
    sub = X[:, F]                                                     # m x N x k
    for J in subs:
        bias = np.prod(sub[:, :, list(J)], axis=2).mean(0)           # N
        b2 = bias ** 2
        e += b2
        for i in J:
            ex[:, i] += b2
    return e, ex


def ext_todos_y(X, S, excl):
    """e_y(S u y) para TODO y (vector m; excl -> nan). |S| = k-1. bias_{J' u y} = mean_u P_{J'}[u] X[u,y]."""
    m = X.shape[0]
    S = list(S)
    out = np.zeros(m)
    for j in range(1, len(S) + 1):
        for Jp in itertools.combinations(S, j):
            P = np.prod(X[:, list(Jp)], axis=1)                       # m
            out += ((P @ X) / m) ** 2
    out[list(excl)] = np.nan
    return out


# ----------------------------------------------------------------------------- contabilidad por celda


def celdas(F, D, Q, e, atyp, w):
    """Agrupa (F, J0 ⊆ F) por J0. Devuelve dict con den, T, A (atipicos), Se (suma de e), y el id de celda de cada (F,J0)."""
    N, k = F.shape
    m_id = int(F.max()) + 1
    idx = list(itertools.combinations(range(k), w))
    keys, sg = [], []
    for J in idx:
        J = list(J)
        key = np.zeros(N, np.int64)
        for j in J:
            key = key * m_id + F[:, j]
        h = (D[:, J] == (Q + 1)[:, None]).sum(1)
        keys.append(key); sg.append(1 - 2 * (h % 2))
    keys = np.concatenate(keys); sg = np.concatenate(sg)
    ee = np.tile(e, len(idx)); aa = np.tile(atyp.astype(int), len(idx))
    uk, inv = np.unique(keys, return_inverse=True)
    nc = len(uk)
    den = np.bincount(inv, minlength=nc).astype(float)
    T = np.bincount(inv, weights=sg, minlength=nc)
    Aa = np.bincount(inv, weights=aa, minlength=nc)
    Se = np.bincount(inv, weights=ee, minlength=nc)
    Tt = np.bincount(inv, weights=sg * (1 - aa), minlength=nc)        # T sobre tipicos
    dent = den - Aa
    # D(F) = sum_{J0 ⊆ F} den(J0)
    Dcore = den[inv].reshape(len(idx), N).sum(0)
    return dict(den=den, T=T, A=Aa, Se=Se, Tt=Tt, dent=dent, Dcore=Dcore, ncel=nc)


def fmt(x, d=3):
    return f"{x:.{d}f}" if np.isfinite(x) else "nan"


# ----------------------------------------------------------------------------- switching de §3.3


def switching(A, X, F, Q, PA, PB, D, e, atyp, tau, a, b, w, ncel, rng, subs):
    """Movimientos (R,x,u)->y sobre celdas con w anclas. Devuelve estadisticas de sanidad y de salidas."""
    m = len(A); N, k = F.shape
    Fset = {tuple(sorted(F[n])): n for n in range(N)}
    cel = {}
    for n in range(N):
        for J in itertools.combinations(sorted(F[n]), w):
            cel.setdefault(J, []).append(n)
    grandes = [J for J, L in cel.items() if len(L) >= 20]
    rng.shuffle(grandes)
    mov = 0; sane = 0; from_typ = 0; exit_typ = 0; ey_sw = []; ey_all = []; hflip = 0
    for J0 in grandes[:ncel]:
        for n in cel[J0]:
            Fv = list(F[n]); q = Q[n]; pa = PA[n]; pb = PB[n]
            pos = {v: j for j, v in enumerate(Fv)}
            R = [v for v in Fv if v not in J0]
            for i in J0:
                if D[n][pos[i]] != q + 1:            # h_i = 1
                    continue
                for x in R:
                    if not A[i, x]:
                        continue
                    S = [v for v in Fv if v != x]
                    Sx = S + [a, b]
                    for u in R:
                        if u == x or D[n][pos[u]] != q or A[x, u]:
                            continue
                        # y: patron de x sobre Sx salvo bit i apagado y bit u prendido; y fuera de F u {a,b}
                        pat = A[x, Sx].copy()
                        pat[Sx.index(i)] = 0; pat[Sx.index(u)] = 1
                        cand = np.where((A[:, Sx] == pat).all(1))[0]
                        cand = [y for y in cand if y not in Fv and y != a and y != b]
                        if not cand:
                            continue
                        # extension: e_y(S u y) para todo y (referencia) vs los y del switching
                        ey = ext_todos_y(X, S, set(Fv) | {a, b})
                        ey_all.append(np.nanmean(ey))
                        for y in cand:
                            mov += 1
                            Fp = tuple(sorted(S + [y]))
                            n2 = Fset.get(Fp)
                            if n2 is not None and Q[n2] == q and PA[n2] == pa and PB[n2] == pb:
                                sane += 1
                                p2 = list(F[n2]).index(i)
                                if D[n2][p2] == q:
                                    hflip += 1
                            ey_sw.append(ey[y])
                            if not atyp[n]:
                                from_typ += 1
                                e2 = e[n2] if n2 is not None else np.nan
                                if not (e2 <= tau):
                                    exit_typ += 1
    return dict(mov=mov, sane=sane, hflip=hflip, from_typ=from_typ, exit_typ=exit_typ,
                ey_sw=np.nanmean(ey_sw) if ey_sw else np.nan, ey_all=np.mean(ey_all) if ey_all else np.nan,
                ncel=min(ncel, len(grandes)))


# ----------------------------------------------------------------------------- main


def analizar(nombre, A, k, pares, C, ncel_sw, seed, ws=(2, 3)):
    m = len(A)
    X = centrada_pares(A)
    adj = [sum(int(A[u][v]) << v for v in range(m)) for u in range(m)]
    rng = random.Random(seed)
    subs = subsets_ge2(k)
    deg = A.sum(1) / (m - 1)
    print(f"\n=== {nombre}  m={m} k={k}  densidad={A.sum()/(m*(m-1)):.3f}  grados en [{deg.min():.2f},{deg.max():.2f}]  "
          f"B_spec={np.linalg.norm(X,2)**2/m:.2f}")
    for _ in range(pares):
        a, b = rng.sample(range(m), 2)
        F, Q, PA, PB, D = enumerar(A, a, b, k)
        N = len(F)
        # (A3-0) control contra el predicado literal en 20 celdas w=2
        dif = 0
        for _c in range(20):
            J0 = rng.sample([v for v in range(m) if v not in (a, b)], 2)
            hs = celda(adj, m, a, b, J0, k, 2)
            sel = np.array([set(J0) <= set(F[n]) for n in range(N)], bool) if N else sel
            if len(hs) != int(sel.sum()):
                dif += 1
            else:
                hv = sorted(tuple(int(D[n][list(F[n]).index(i)] == Q[n] + 1) for i in J0) for n in np.where(sel)[0])
                if hv != sorted(tuple(h) for h in hs):
                    dif += 1
        # energias
        resto = [v for v in range(m) if v not in (a, b)]
        Sunif = np.array([sorted(rng.sample(resto, k)) for _ in range(4000)])
        eu, exu = energias_cores(X, Sunif, subs)
        Eu = eu.mean(); tau = C * Eu
        e, ex = energias_cores(X, F, subs)
        atyp = e > tau
        share_u = np.median(exu / eu[:, None]); share_max = np.median(exu.max(1) / eu)
        print(f"-- par (a,b)=({a},{b}): |F|={N}  (A3-0) dif={dif}/20 {'OK' if dif==0 else 'FALLA'} | "
              f"E_unif[e]={Eu:.4f} cv={eu.std()/Eu:.2f}  E_F[e]={e.mean():.4f}  Lambda={e.mean()/Eu:.3f} | "
              f"tau={tau:.3f}: tipicos k-sets={(eu<=tau).mean():.4f} cores={(~atyp).mean():.4f} "
              f"{'OK' if (eu<=tau).mean()>=0.9 and (~atyp).mean()>=0.9 else 'X'}(A3-2) | "
              f"(A3-5) e_x/e med={share_u:.3f}  max_x e_x/e med={share_max:.3f} {'OK' if 0.3<=share_u<=0.7 else 'X'}")
        for w in ws:
            r = k - w
            cc = celdas(F, D, Q, e, atyp, w)
            den, T, Aa, Se, Dc = cc['den'], cc['T'], cc['A'], cc['Se'], cc['Dcore']
            S2 = (den ** 2).sum()
            lam = (T ** 2).sum() / S2
            lam_t = (cc['Tt'] ** 2).sum() / max((cc['dent'] ** 2).sum(), 1)
            Enu_phi = (den * Aa).sum() / S2
            Enu_phi_D = (Dc * atyp).sum() / Dc.sum()
            Enu_e = (den * Se).sum() / S2
            Enu_e_D = (Dc * e).sum() / Dc.sum()
            lamD = Enu_e / Eu
            phi_unif = atyp.mean()
            eta = 0.947 ** r / 2
            mass_bad = (den[Aa / den >= eta] ** 2).sum() / S2
            markov = Enu_phi / eta
            s = np.abs(T) / den
            st = np.where(cc['dent'] > 0, np.abs(cc['Tt']) / np.maximum(cc['dent'], 1), 0)
            tri = np.all(s <= st + Aa / den + 1e-12)
            denbar = den.mean()
            D2 = (Dc ** 2).mean() / Dc.mean() ** 2
            id1 = abs(Enu_phi - Enu_phi_D); id2 = abs(Enu_e - Enu_e_D)
            print(f"   w={w} r={r}: celdas={cc['ncel']} den med/max={np.median(den):.0f}/{den.max():.0f} den_max/den_bar={den.max()/denbar:.2f} "
                  f"E[D^2]/E[D]^2={D2:.3f} | Lambda_w={lam:.4f} (tasa {lam**(1/(2*r)):.3f}) Lambda_w^typ={lam_t:.4f} | "
                  f"phi_unif={phi_unif:.4f} E_nu[phi]={Enu_phi:.4f} ratio={Enu_phi/max(phi_unif,1e-12):.2f} | "
                  f"Lambda^D={lamD:.3f} Lambda^D/Lambda={lamD/(e.mean()/Eu):.3f} {'OK' if 0.5<=lamD/(e.mean()/Eu)<=2 else 'X'}(A3-4) | "
                  f"(A3-1) |id|={id1:.1e},{id2:.1e} {'OK' if id1<1e-9 and id2<1e-9 else 'FALLA'} | "
                  f"eta={eta:.3f} nu(phi>=eta)={mass_bad:.2e} <= E_nu[phi]/eta={markov:.2e} | s<=s_typ+phi {'OK' if tri else 'FALLA'}")
        sw = switching(A, X, F, Q, PA, PB, D, e, atyp, tau, a, b, 2, ncel_sw, rng, subs)
        if sw['mov']:
            print(f"   switching w=2 ({sw['ncel']} celdas): movimientos={sw['mov']} sanidad compat+mismo(q,pa,pb)={sw['sane']/sw['mov']:.4f} "
                  f"h_i flipeado={sw['hflip']/sw['mov']:.4f} | desde tipico={sw['from_typ']} salidas={sw['exit_typ']} "
                  f"({sw['exit_typ']/max(sw['from_typ'],1):.4f}) {'OK' if sw['exit_typ']/max(sw['from_typ'],1)<=0.10 else 'X'}(A3-3) | "
                  f"e_y(F') switching={sw['ey_sw']:.4f} vs todo y={sw['ey_all']:.4f} ratio={sw['ey_sw']/sw['ey_all']:.3f} | "
                  f"base atipicos entre cores={phi_unif:.4f}")
        sys.stdout.flush()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=48)
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--pares", type=int, default=2)
    ap.add_argument("--C", type=float, default=2.0)
    ap.add_argument("--ncel_sw", type=int, default=60)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    m = a.m
    hosts = [("gnp", gnp(m, 1)), ("perfil0.15", perfil(m, 2, 0.15)), ("bloques", bloques(m, 3)), ("gnp p=0.6", gnp(m, 4, 0.6))]
    for nombre, A in hosts:
        analizar(nombre, A, a.k, a.pares, a.C, a.ncel_sw, a.seed)


if __name__ == "__main__":
    main()
