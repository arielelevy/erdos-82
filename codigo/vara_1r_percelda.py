"""Test POR CELDA del null de perfiles: el instrumento para el termino (3) del eslabon 2.

EL NULL. Para un host FIJO y una celda (a,b,J0): reemplazar los internos G[R] por el
ensemble uniforme CONDICIONADO a los perfiles ancla REALES del host. Por (1r-indep) eso
es s_pred = media_tau |mu_tau| / den_pred con
    mu_tau = sum_R nu(perfiles(R), ancla, tau) ,   den_pred = sum_R P(perfiles(R), ancla)
computable EXACTO desde los conteos de perfiles del host (16 tipos), sin parametros.

LA LECTURA. s_med - s_pred por celda mide exactamente lo que el null NO captura: la
correlacion entre la estructura de ARISTAS del host y el caracter -- el termino (3) de
eslabon2_forma_final. En gnp deberia ser ~0; en twin deberia ser POSITIVO sistematico.

CRITERIOS, FIJADOS ANTES DE CORRER (k = 6, m = 96, 24 celdas por host)
 (PC-1) gnp: mediana de s_med/s_pred en [0,7, 1,4] y correlacion por celda >= 0,6
        -> el null de perfiles explica el host sano (los ordenes >= 2 son chicos ahi).
 (PC-2) twin: el null debe QUEDARSE CORTO: mediana de s_med/s_pred > la de gnp, con
        exceso sistematico -> el exceso ES el termino (3), y el instrumento lo ve.
 (PC-3) por celda se reporta el piso den^{-1/2}; celdas con s_med bajo el piso no se leen.
"""

import itertools
import math
import random
import numpy as np

K, W = 6, 2
NF = K - W
PARES = [(i, j) for i in range(NF) for j in range(i + 1, NF)]
NH = 1 << len(PARES)
DEGH = np.zeros((NH, NF), dtype=np.int64)
for H in range(NH):
    for idx, (i, j) in enumerate(PARES):
        if (H >> idx) & 1:
            DEGH[H, i] += 1
            DEGH[H, j] += 1
PERF = list(itertools.product((0, 1), repeat=4))   # (a,b,j1,j2)
PIDX = {p: i for i, p in enumerate(PERF)}
KEYS = list(itertools.combinations_with_replacement(range(16), NF))
ANCLAS = list(itertools.product((0, 1), repeat=5))  # (a1,b1,a2,b2,e0)
AIDX = {a: i for i, a in enumerate(ANCLAS)}


def nu_key(key, anc):
    a1, b1, a2, b2, e0 = anc
    pa_u = np.array([PERF[p][0] for p in key]); pb_u = np.array([PERF[p][1] for p in key])
    j1_u = np.array([PERF[p][2] for p in key]); j2_u = np.array([PERF[p][3] for p in key])
    alpha = a1 + a2 + pa_u.sum(); beta = b1 + b2 + pb_u.sum()
    delta = alpha - beta
    if abs(delta) > 1:
        return np.zeros(4), 0.0
    degJ1 = e0 + j1_u.sum(); degJ2 = e0 + j2_u.sum()
    sg = -1.0 if ((degJ1 + degJ2) & 1) else 1.0
    cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
    degR = DEGH + (j1_u + j2_u)[None, :]
    DR = degR + (pa_u + pb_u)[None, :]
    DJ1 = degJ1 + a1 + b1; DJ2 = degJ2 + a2 + b2
    nu = np.zeros(4); P = 0.0
    for pa, pb in cand:
        q = alpha + pa
        t1 = q + 1 - DJ1; t2 = q + 1 - DJ2
        if not (0 <= t1 <= 1 and 0 <= t2 <= 1):
            continue
        tR = q + 1 - DR
        okR = ((tR == 0) | (tR == 1)).all(axis=1)
        adm = okR & (tR.sum(axis=1) + t1 + t2 + pa + pb == q + 1)
        nadm = int(adm.sum())
        if nadm == 0:
            continue
        P += nadm / NH
        for tau in range(4):
            tt1, tt2 = tau & 1, (tau >> 1) & 1
            eta = -1.0 if (((W + tt1) * pa + tt2 * pb) & 1) else 1.0
            nu[tau] += eta * sg * nadm / NH
    return nu, P


MULT = np.zeros((len(KEYS), 16), dtype=np.int64)
for ik, key in enumerate(KEYS):
    for p in key:
        MULT[ik, p] += 1


def peso_keys(n):
    out = np.ones(len(KEYS))
    for p in range(16):
        mp = MULT[:, p]; npv = float(n[p])
        c = np.ones(len(KEYS))
        c = np.where(mp == 1, npv, c)
        c = np.where(mp == 2, npv * (npv - 1) / 2.0, c)
        c = np.where(mp == 3, npv * (npv - 1) * (npv - 2) / 6.0, c)
        c = np.where(mp == 4, npv * (npv - 1) * (npv - 2) * (npv - 3) / 24.0, c)
        out *= c
    return out


def hosts_de_prueba(m, seed):
    rng = random.Random(seed)
    A = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                A[i][j] = A[j][i] = 1
    h = m // 2
    B = [[0] * h for _ in range(h)]
    for i in range(h):
        for j in range(i + 1, h):
            if rng.random() < 0.5:
                B[i][j] = B[j][i] = 1
    T = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            if i // 2 != j // 2 and B[i // 2][j // 2]:
                T[i][j] = 1
    return {"gnp": A, "twin": T}


print("precomputando NU/PP (3876 x 32)...", flush=True)
NU = np.zeros((len(KEYS), len(ANCLAS), 4))
PP = np.zeros((len(KEYS), len(ANCLAS)))
for ik, key in enumerate(KEYS):
    for ia, anc in enumerate(ANCLAS):
        nu, P = nu_key(key, anc)
        NU[ik, ia] = nu
        PP[ik, ia] = P
print("listo.", flush=True)


def celda(adjm, m, a, b, J0):
    """(s_med, den_med, s_pred, den_pred) exactos para la celda."""
    pop = int.bit_count
    j1v, j2v = J0
    anc = ((adjm[j1v] >> a) & 1, (adjm[j1v] >> b) & 1,
           (adjm[j2v] >> a) & 1, (adjm[j2v] >> b) & 1,
           (adjm[j1v] >> j2v) & 1)
    ia = AIDX[anc]
    libres = [v for v in range(m) if v not in (a, b, j1v, j2v)]
    # prediccion desde los conteos de perfiles reales
    n = [0] * 16
    for u in libres:
        p = ((adjm[u] >> a) & 1, (adjm[u] >> b) & 1,
             (adjm[u] >> j1v) & 1, (adjm[u] >> j2v) & 1)
        n[PIDX[p]] += 1
    w = peso_keys(n)
    den_pred = float(w @ PP[:, ia])
    mu = np.array([float(w @ NU[:, ia, t]) for t in range(4)])
    s_pred = float(np.abs(mu).mean() / den_pred) if den_pred > 0 else float("nan")
    # medido exacto
    J0mask = (1 << j1v) | (1 << j2v)
    S = {}
    nF = 0
    for combo in itertools.combinations(libres, K - W):
        Fmask = J0mask
        for v in combo:
            Fmask |= 1 << v
        alpha = pop(adjm[a] & Fmask); beta = pop(adjm[b] & Fmask)
        delta = alpha - beta
        if delta > 1 or delta < -1:
            continue
        Fv = [j1v, j2v] + list(combo)
        degs = [pop(adjm[u] & Fmask) for u in Fv]
        au = [(adjm[a] >> u) & 1 for u in Fv]
        bu = [(adjm[b] >> u) & 1 for u in Fv]
        cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
        hit = None
        for pa, pb in cand:
            q = alpha + pa
            s = 0; ok = True
            for i in range(K):
                ti = q + 1 - (degs[i] + au[i] + bu[i])
                if ti != 0 and ti != 1:
                    ok = False; break
                s += ti
            if ok and s + pa + pb == q + 1:
                hit = (pa, pb); break
        if hit is None:
            continue
        sg = -1 if ((degs[0] + degs[1]) & 1) else 1
        key = (delta, hit[0])
        S[key] = S.get(key, 0) + sg
        nF += 1
    if nF == 0:
        return None
    tot = 0.0
    for tau in range(4):
        t1, t2 = tau & 1, (tau >> 1) & 1
        T = 0
        for (delta, pa), ssum in S.items():
            pb = {1: 1, -1: 0, 0: pa}[delta]
            sig = -1 if (((W + t1) * pa + t2 * pb) & 1) else 1
            T += sig * ssum
        tot += abs(T)
    s_med = tot / (4 * nF)
    return s_med, nF, s_pred, den_pred


def main():
    m = 96
    rng = random.Random(777)
    for nombre, A in hosts_de_prueba(m, seed=100 + m).items():
        adjm = [sum(A[u][v] << v for v in range(m)) for u in range(m)]
        rats, smeds, spreds = [], [], []
        print(f"\n{nombre} (m={m}, k={K}):")
        print(f"{'celda':>5} {'s_med':>9} {'s_pred':>9} {'med/pred':>9} {'#F':>6} {'piso':>7}")
        for c in range(24):
            a, b = rng.sample(range(m), 2)
            resto = [v for v in range(m) if v not in (a, b)]
            J0 = rng.sample(resto, 2)
            r = celda(adjm, m, a, b, tuple(J0))
            if r is None:
                continue
            s_med, nF, s_pred, _ = r
            piso = nF ** -0.5
            if s_med < piso or s_pred <= 0:
                continue  # (PC-3) no se lee
            rats.append(s_med / s_pred); smeds.append(s_med); spreds.append(s_pred)
            if len(rats) <= 10:
                print(f"{c:>5} {s_med:>9.4f} {s_pred:>9.4f} {s_med/s_pred:>9.2f} "
                      f"{nF:>6} {piso:>7.4f}")
        if not rats:
            print("   sin celdas legibles")
            continue
        med = sorted(rats)[len(rats) // 2]
        rho = float(np.corrcoef(smeds, spreds)[0, 1]) if len(rats) > 2 else float("nan")
        print(f"   celdas legibles: {len(rats)}  mediana med/pred: {med:.2f}  "
              f"corr(s_med, s_pred): {rho:.3f}")


if __name__ == "__main__":
    main()
