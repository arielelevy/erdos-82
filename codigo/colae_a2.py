"""(COLA-e) ruta A2: los ingredientes VERIFICABLES del argumento de punto fijo / bootstrap.
Doc: documentos/COLAe_A2_punto_fijo_2026-09-02.md

Objetos (celda (a,b,J0), k=6, w=2, r=k-w, Omega = V \\ (J0 u {a,b}), M=|Omega|; F = J0 u R):
  lambda_j(J) := P(J subset R | R compatible) / P_unif(J subset R),  J subset Omega, |J| = j
                 (factor de seleccion INDIVIDUAL de la compatibilidad sobre J; E_J[lambda_j(J)] = 1 exacto)
  mu_j        := E_J[lambda_j(J)^2] = E_{F,F' compat indep}[C(|R n R'|, j)] / E_unif[C(|R n R'|, j)]
                 (momento de solape de dos cores compatibles; mu_j - 1 = Var_J lambda_j)
  kappa_j     := avg_{|J|=j} bias_J^4 / (avg_{|J|=j} bias_J^2)^2   sobre J subset V  (kurtosis de sesgos del host;
                 gaussiano = 3), bias_J = (1/m) sum_u prod_{i in J} sigma_ui, sigma = 1-2A
  |Pi_T|      := #patrones pi in {0,1}^{k+1} sobre S_T = T u {a,b} tales que T u {x} es compatible para un x
                 virtual con fila pi (T = F \\ x, |T| = k-1). Es la fraccion de patrones ADMISIBLES del switching.
  ratio_prod  := r*#F / (Nbar * sum_T |Pi_T|),  Nbar = m/2^{k+1}   (conteo real / prediccion del modelo producto;
                 a m <= 48 Nbar < 1: se reporta como identidad, NO como medida de pequenez)
  En-K-4      := identidad  sum_{|J|=j} bias_J^4 = m^{-4} sum_{u,v,w,z} K_j(N_uvwz; m),
                 N_uvwz = #{i : sigma_ui sigma_vi sigma_wi sigma_zi = -1}   (verificacion exacta en enteros)

CONTROL de granularidad (regla del repo: poder): para cada celda, una subfamilia UNIFORME de |F| cores tomados
al azar entre TODOS los R (sin compatibilidad) con las mismas estadisticas -> "null". Lo que separa seleccion de
granularidad es el cociente compat/null, no el valor absoluto.

CRITERIOS, FIJADOS ANTES DE MEDIR
 (A2-1) [criterio del encargo] max_J lambda_j(J) <= e^{0,5 j} para j = 1,2,3 en gnp m=32,48.  Se reporta tal cual.
        Prediccion previa: a j=3 con r=4 y #F ~ 10^2-10^3 la granularidad sola (un core que contenga J da
        lambda = C(M,4)/(#F*(M-3))) lo viola; por eso (A2-1').
 (A2-1') max_J lambda_j(J) [compat] <= 1,5 * max_J lambda_j(J) [null, media de 3 replicas], y lo mismo para el p99.
        Si pasa: la compatibilidad no selecciona J individuales mas alla de la granularidad.
 (A2-2) mu_j [compat] / mu_j [null] en [0,8, 1,25] para j=1,2,3 (el solape de pares de cores compatibles es el
        de pares uniformes, a granularidad).
 (A2-3) kappa_j en [2, 4] para j=1..4 en gnp (valor gaussiano 3), y En-K-4 exacta (0 fallas) en m=10,12, j<=4.
 (A2-4) |Pi_T|/2^{k+1}: mediana en [2^{-k/2-2}, 2^{-k/2+2}] (o sea |Pi_T| tipico ~ 2^{k/2}: la fraccion
        admisible es exponencialmente chica en k, lo que cuesta el factor sqrt(2^{k+1}/|Pi|) en la CS).
Uso: python colae_a2.py [--m 32 48] [--n 30] [--seed 1] [--min_F 20]
"""
import argparse
import itertools
import math
import random
import sys
from collections import Counter, defaultdict

import numpy as np


# ---------------------------------------------------------------------------------------------
# Predicado de compatibilidad: copia LITERAL de lema_host_anclas.celda (referencia), mas una version
# que devuelve los R y una version "virtual" (patron dado) para |Pi_T|. Se chequea que coincidan.
# ---------------------------------------------------------------------------------------------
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


def compat_from(alpha, beta, D):
    """El mismo predicado de `celda`, factorizado: alpha, beta = |N(a) n F|, |N(b) n F|; D = grados en F u {a,b}."""
    delta = alpha - beta
    if delta > 1 or delta < -1:
        return False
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
            return True
    return False


def cores_R(adj, m, a, b, J0, k, w, libres):
    """Lista de R (tuplas) compatibles; mismo predicado que `celda`."""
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
        if compat_from(alpha, beta, D):
            out.append(combo)
    return out


def tam_Pi(adj, a, b, T, k):
    """|Pi_T|: patrones pi sobre S_T = T u {a,b} (k+1 bits) tales que T u {x virtual con fila pi} es compatible."""
    pop = int.bit_count
    Tmask = sum(1 << v for v in T)
    alphaT = pop(adj[a] & Tmask)
    betaT = pop(adj[b] & Tmask)
    base = [pop(adj[u] & Tmask) + ((adj[a] >> u) & 1) + ((adj[b] >> u) & 1) for u in T]
    n = 0
    kk = len(T)
    for pi in range(1 << (kk + 2)):
        bitsT = [(pi >> t) & 1 for t in range(kk)]
        pa = (pi >> kk) & 1
        pb = (pi >> (kk + 1)) & 1
        D = [base[t] + bitsT[t] for t in range(kk)] + [sum(bitsT) + pa + pb]
        if compat_from(alphaT + pa, betaT + pb, D):
            n += 1
    return n


# ---------------------------------------------------------------------------------------------
def gnp(m, seed, p=0.5):
    rng = random.Random(seed)
    A = np.zeros((m, m), dtype=int)
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < p:
                A[i, j] = A[j, i] = 1
    return A


def kraw(j, N, m):
    """K_j(N; m) = [z^j] (1+z)^{m-N} (1-z)^N."""
    return sum((-1) ** t * math.comb(N, t) * math.comb(m - N, j - t) for t in range(0, j + 1))


def sesgos(sig, j):
    m = sig.shape[0]
    out = {}
    for J in itertools.combinations(range(m), j):
        out[J] = float(np.prod(sig[:, list(J)], axis=1).mean())
    return out


def enk4_exacto(m, seed, jmax=4):
    """Identidad En-K-4 en enteros: m^4 * sum_J bias_J^4 * m^4 ... se compara sum_J (sum_u prod)^4 con
    sum_{u,v,w,z} K_j(N_uvwz; m), ambos enteros."""
    A = gnp(m, seed)
    sig = 1 - 2 * A
    fallas = 0
    for j in range(1, jmax + 1):
        lhs = 0
        for J in itertools.combinations(range(m), j):
            s = int(np.prod(sig[:, list(J)], axis=1).sum())
            lhs += s ** 4
        rhs = 0
        for u in range(m):
            for v in range(m):
                sv = sig[u] * sig[v]
                for w_ in range(m):
                    svw = sv * sig[w_]
                    for z in range(m):
                        N = int(np.sum(svw * sig[z] == -1))
                        rhs += kraw(j, N, m)
        if lhs != rhs:
            fallas += 1
        print(f"  En-K-4  m={m} j={j}: lhs={lhs} rhs={rhs} {'OK' if lhs == rhs else 'FALLA'}")
    return fallas


def kurtosis_sesgos(A, jmax=4):
    sig = 1 - 2 * A
    out = {}
    for j in range(1, jmax + 1):
        b = np.array(list(sesgos(sig, j).values()))
        m2 = np.mean(b ** 2)
        m4 = np.mean(b ** 4)
        out[j] = (m4 / m2 ** 2, m2, m4)
    return out


# ---------------------------------------------------------------------------------------------
def stats_lambda(fam, libres, r, M, jmax):
    """Para la familia fam (lista de tuplas R): lambda_j(J) para TODO J subset libres, |J|=j.
    Devuelve por j: (max, p99, frac > e^{0.5j}, mu_j)."""
    nF = len(fam)
    res = {}
    for j in range(1, jmax + 1):
        cnt = Counter()
        for R in fam:
            for J in itertools.combinations(sorted(R), j):
                cnt[J] += 1
        punif = math.comb(M - j, r - j) / math.comb(M, r)
        nJ = math.comb(M, j)
        lam = np.zeros(nJ)
        # los J con cnt 0 quedan en 0
        vals = np.array([c for c in cnt.values()], dtype=float) / nF / punif
        lam[: len(vals)] = vals
        mx = lam.max()
        p99 = np.quantile(lam, 0.99)
        frac = np.mean(lam > math.exp(0.5 * j))
        mu = np.mean(lam ** 2)  # E_J lambda^2 ; E_J lambda = 1 exacto
        assert abs(lam.mean() - 1) < 1e-9, lam.mean()
        res[j] = (mx, p99, frac, mu)
    return res


def lambda_dict(fam, r, M, j):
    """lambda_j(J) como dict J -> valor (solo J con conteo > 0; los demas valen 0)."""
    nF = len(fam)
    cnt = Counter()
    for R in fam:
        for J in itertools.combinations(sorted(R), j):
            cnt[J] += 1
    punif = math.comb(M - j, r - j) / math.comb(M, r)
    return {J: c / nF / punif for J, c in cnt.items()}


def extras_celda(A, a, b, J0, libres, fam, r, M, jmax):
    """(i) lambda_1(v) por clase a_v+b_v y grado; (ii) producto: lambda_2(u,v)/(lambda_1(u)lambda_1(v));
    (iii) desacople L1: Lambda^{(j)} := sum_J btil_J^2 lambda(J) / sum_J btil_J^2  (sesgos CENTRADOS por columna,
    J subset Omega) contra la cota CS  1 + sqrt(kappa_j^cell * (mu_j - 1))."""
    m = A.shape[0]
    l1 = lambda_dict(fam, r, M, 1)
    l1v = {v: l1.get((v,), 0.0) for v in libres}
    # (i)
    cls = defaultdict(list)
    for v in libres:
        cls[int(A[a, v] + A[b, v] + sum(A[v, u] for u in J0))].append(l1v[v])
    degs = np.array([sum(A[v, u] for u in libres) for v in libres], dtype=float)
    lam1 = np.array([l1v[v] for v in libres])
    cor_deg = np.corrcoef(np.abs(degs - degs.mean()), lam1)[0, 1] if lam1.std() > 0 else float('nan')
    # (ii)
    l2 = lambda_dict(fam, r, M, 2)
    ratios = []
    for (u, v), val in l2.items():
        den = l1v[u] * l1v[v]
        if den > 0:
            ratios.append(val / den)
    ratios = np.array(ratios)
    # (ii) null: misma estadistica sobre una subfamilia uniforme del mismo tamano
    allR = list(itertools.combinations(libres, r))
    sub = random.Random(97 * a + 13 * b + 5).sample(allR, len(fam))
    n1 = lambda_dict(sub, r, M, 1); n2 = lambda_dict(sub, r, M, 2)
    ratios_null = np.array([val / (n1.get((u,), 0) * n1.get((v,), 0)) for (u, v), val in n2.items()
                            if n1.get((u,), 0) * n1.get((v,), 0) > 0])
    # (iii)
    sig = 1.0 - 2.0 * A
    xt = sig - sig.mean(axis=0, keepdims=True)
    sd = xt.std(axis=0, keepdims=True); sd[sd == 0] = 1.0
    xt = xt / sd
    out3 = {}
    for j in range(1, jmax + 1):
        lj = lambda_dict(fam, r, M, j)
        b2 = []; lam = []
        for J in itertools.combinations(libres, j):
            bj = float(np.prod(xt[:, list(J)], axis=1).mean())
            b2.append(bj * bj); lam.append(lj.get(J, 0.0))
        b2 = np.array(b2); lam = np.array(lam)
        Lam = (b2 * lam).sum() / b2.sum()
        kap = (b2 ** 2).mean() / b2.mean() ** 2
        mu = (lam ** 2).mean()
        out3[j] = (Lam, kap, mu, 1 + math.sqrt(max(kap * (mu - 1), 0.0)))
    return {c: (len(v), float(np.mean(v)), float(np.max(v))) for c, v in sorted(cls.items())}, cor_deg, (ratios, ratios_null), out3


def analizar_host(nombre, A, k, w, n_cells, seed, min_F, jmax=3, n_null=3):
    m = A.shape[0]
    r = k - w
    adj = [sum(int(A[u][v]) << v for v in range(m)) for u in range(m)]
    ex_cls = defaultdict(list); ex_cor = []; ex_rat = []; ex_ratn = []; ex3 = defaultdict(list)
    rng = random.Random(seed)
    cells = []
    for _ in range(n_cells):
        x, y = rng.sample(range(m), 2)
        resto = [v for v in range(m) if v not in (x, y)]
        cells.append((x, y, rng.sample(resto, w)))
    acc = defaultdict(list)     # (j, 'compat'/'null', stat) -> lista por celda
    Pi_sizes = []
    ratio_prod = []
    nFs = []
    check_ok = 0
    for a, b, J0 in cells:
        libres = [v for v in range(m) if v not in (a, b) and v not in J0]
        M = len(libres)
        fam = cores_R(adj, m, a, b, J0, k, w, libres)
        # chequeo contra la referencia literal
        if len(celda(adj, m, a, b, J0, k, w)) == len(fam):
            check_ok += 1
        nF = len(fam)
        if nF < min_F:
            continue
        nFs.append(nF)
        cls, cor_deg, ratios, o3 = extras_celda(A, a, b, J0, libres, fam, r, M, jmax)
        for c, v in cls.items():
            ex_cls[c].append(v)
        ex_cor.append(cor_deg); ex_rat.append(ratios[0]); ex_ratn.append(ratios[1])
        for j, v in o3.items():
            ex3[j].append(v)
        st = stats_lambda(fam, libres, r, M, jmax)
        for j in range(1, jmax + 1):
            for name, val in zip(("max", "p99", "frac", "mu"), st[j]):
                acc[(j, "compat", name)].append(val)
        # null: subfamilias uniformes del mismo tamano
        allR = list(itertools.combinations(libres, r))
        nulls = defaultdict(list)
        for t in range(n_null):
            sub = random.Random(seed * 1000 + t + 17 * a + 31 * b).sample(allR, nF)
            stn = stats_lambda(sub, libres, r, M, jmax)
            for j in range(1, jmax + 1):
                for name, val in zip(("max", "p99", "frac", "mu"), stn[j]):
                    nulls[(j, name)].append(val)
        for (j, name), vs in nulls.items():
            acc[(j, "null", name)].append(float(np.mean(vs)))
        # |Pi_T| y el cociente contra el modelo producto
        Ts = set()
        for R in fam:
            F = tuple(J0) + tuple(R)
            for x in R:
                Ts.add(tuple(sorted(v for v in F if v != x)))
        sumPi = 0
        for T in Ts:
            s = tam_Pi(adj, a, b, T, k)
            Pi_sizes.append(s)
            sumPi += s
        Nbar = m / 2 ** (k + 1)
        ratio_prod.append(r * nF / (Nbar * sumPi))
    print(f"\n=== {nombre}: m={m} k={k} w={w} | celdas={len(cells)} usadas={len(nFs)} (#F>={min_F}) | "
          f"#F med={np.median(nFs):.0f} min={min(nFs)} max={max(nFs)} | predicado == referencia en {check_ok}/{len(cells)} celdas")
    print(f"  {'j':>2} {'max compat':>11} {'max null':>9} {'coc':>5} | {'p99 compat':>10} {'p99 null':>9} {'coc':>5} | "
          f"{'frac>e^.5j':>10} {'null':>6} | {'mu compat':>9} {'mu null':>8} {'coc':>5} | e^0.5j  (A2-1) (A2-1') (A2-2)")
    for j in range(1, jmax + 1):
        g = lambda name, who: np.array(acc[(j, who, name)])
        mx_c, mx_n = g("max", "compat").mean(), g("max", "null").mean()
        p_c, p_n = g("p99", "compat").mean(), g("p99", "null").mean()
        f_c, f_n = g("frac", "compat").mean(), g("frac", "null").mean()
        mu_c, mu_n = g("mu", "compat").mean(), g("mu", "null").mean()
        a21 = "OK" if g("max", "compat").max() <= math.exp(0.5 * j) else "VIOLA"
        a21p = "OK" if (mx_c <= 1.5 * mx_n and p_c <= 1.5 * p_n) else "VIOLA"
        a22 = "OK" if 0.8 <= mu_c / mu_n <= 1.25 else "VIOLA"
        print(f"  {j:>2} {mx_c:>11.2f} {mx_n:>9.2f} {mx_c/mx_n:>5.2f} | {p_c:>10.2f} {p_n:>9.2f} {p_c/p_n:>5.2f} | "
              f"{f_c:>10.4f} {f_n:>6.4f} | {mu_c:>9.3f} {mu_n:>8.3f} {mu_c/mu_n:>5.3f} | {math.exp(0.5*j):5.2f}   "
              f"{a21:>5}  {a21p:>5}  {a22:>5}")
        # el maximo sobre celdas (el criterio del encargo es sobre J individual, o sea sobre el peor J)
        print(f"     max sobre celdas del max_J: compat {g('max','compat').max():.2f}  null {g('max','null').max():.2f}")
    Pi = np.array(Pi_sizes, dtype=float)
    lo, hi = 2 ** (-k / 2 - 2), 2 ** (-k / 2 + 2)
    med = np.median(Pi) / 2 ** (k + 1)
    print(f"  |Pi_T| sobre {len(Pi)} T admisibles: med={np.median(Pi):.0f} p10={np.quantile(Pi,0.1):.0f} "
          f"p90={np.quantile(Pi,0.9):.0f} max={Pi.max():.0f} de 2^{k+1}={2**(k+1)} | fraccion med={med:.4f} "
          f"vs 2^(-k/2)={2**(-k/2):.4f}  (A2-4) {'OK' if lo <= med <= hi else 'VIOLA'}")
    rp = np.array(ratio_prod)
    print(f"  ratio conteo real / modelo producto por celda: med={np.median(rp):.3f} min={rp.min():.3f} max={rp.max():.3f}"
          f"  (Nbar={m/2**(k+1):.3f} < 1: identidad, no medida)")
    # extras
    print("  (i) lambda_1(v) por clase c_v = |N(v) n J0| + a_v + b_v (media sobre celdas de la media / del max en la clase):")
    for c in sorted(ex_cls):
        arr = np.array(ex_cls[c])
        print(f"      c_v={c}: n med={np.median(arr[:,0]):.0f}  lambda_1 media={arr[:,1].mean():.3f}  max={arr[:,2].mean():.3f}")
    print(f"      corr(|deg_Omega(v) - media|, lambda_1(v)) media sobre celdas = {np.nanmean(ex_cor):+.3f}")
    allr = np.concatenate(ex_rat)
    print(f"  (ii) producto: lambda_2(u,v)/(lambda_1(u)lambda_1(v)) sobre {len(allr)} pares con conteo>0: "
          f"med={np.median(allr):.3f} p10={np.quantile(allr,0.1):.3f} p90={np.quantile(allr,0.9):.3f} "
          f"media|log|={np.mean(np.abs(np.log(allr))):.3f}")
    alln = np.concatenate(ex_ratn)
    print(f"       null (subfamilia uniforme, mismo tamano): {len(alln)} pares: med={np.median(alln):.3f} p10={np.quantile(alln,0.1):.3f} "
          f"p90={np.quantile(alln,0.9):.3f} media|log|={np.mean(np.abs(np.log(alln))):.3f}")
    print("  (iii) desacople L1 por celda (sesgos centrados, J subset Omega): Lambda^(j) medido vs cota 1+sqrt(kappa_j (mu_j-1))")
    for j in sorted(ex3):
        arr = np.array(ex3[j])
        viol = int(np.sum(arr[:, 0] > arr[:, 3] + 1e-9))
        print(f"      j={j}: Lambda med={np.median(arr[:,0]):.3f} max={arr[:,0].max():.3f} | kappa_j^cell med={np.median(arr[:,1]):.2f} "
              f"| mu_j med={np.median(arr[:,2]):.3f} | cota med={np.median(arr[:,3]):.3f} | celdas con Lambda > cota: {viol}/{len(arr)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, nargs="+", default=[32, 48])
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--w", type=int, default=2)
    ap.add_argument("--min_F", type=int, default=20)
    ap.add_argument("--skip_enk", action="store_true")
    a = ap.parse_args()
    if not a.skip_enk:
        print("(A2-3) identidad En-K-4 en enteros:")
        fallas = enk4_exacto(10, a.seed) + enk4_exacto(12, a.seed + 1)
        print(f"  fallas: {fallas}")
    for m in a.m:
        A = gnp(m, a.seed + m)
        ku = kurtosis_sesgos(A, 4)
        print(f"\n(A2-3) kappa_j gnp m={m}: " + "  ".join(f"j={j}: {ku[j][0]:.2f} (avg b^2={ku[j][1]:.2e}, m*avg={m*ku[j][1]:.2f})"
                                                    for j in ku)
              + "  -> " + ("OK" if all(2 <= ku[j][0] <= 4 for j in ku) else "VIOLA"))
        analizar_host(f"gnp_m{m}", A, a.k, a.w, a.n, a.seed, a.min_F)


if __name__ == "__main__":
    main()
