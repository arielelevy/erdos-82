"""Modelo de CERO PARAMETROS para el termino (ii) (perfiles) de vara_1r_tipico S2.

k = 6, w = 2, J0 = {0,1}. Por el Lema (1r-indep), condicionado a las filas ancla todo X_R
es funcion de (perfil de los 4 vertices de R, G[R]). Aca se computa EXACTO
    nu(multiset de perfiles, anclas J0, tau) = E_{G[R] uniforme}[X_R]
    P(multiset, anclas) = P_{G[R]}[compat]
(perfil por vertice = (a_u, b_u, j1_u, j2_u) in {0,1}^4, 16 tipos; anclas J0 =
(a_1,b_1,a_2,b_2,e0), 32 clases), y se simula el proceso empirico de perfiles:
    n ~ Multinomial(m-4, uniforme/16),   mu_tau = sum_keys peso(key)*nu,   den = sum peso*P
    ratio_pred(m) = E[ media_tau |mu_tau| ] / E[den]
SIN ajustar nada. Se compara contra el medido (vara_1r_host, 48 celdas):
    m=48: 0.130568      m=96: 0.115061

CRITERIOS, FIJADOS ANTES DE CORRER
 (M-1) |ratio_pred - medido| / medido <= 0.25 en los DOS m -> la estructura de terminos
       de S2 es la correcta (el medido ES el termino de perfiles).
 (M-2) se reporta la pendiente log-log del modelo entre m=48 y 96 (la ley de decaimiento
       verdadera del termino (ii) a estos tamanos, que el muestreo no pudo decidir).
 (M-3) CONTROL: el mismo modelo con nu reemplazado por su promedio global (sin variacion
       entre perfiles) debe dar ratio ~ |media firmada| << medido. Si no, el termino (ii)
       no es lo que domina y la lectura de S2 esta mal.
"""

import itertools
import numpy as np

K, W = 6, 2
NF = K - W  # 4 vertices libres
rng = np.random.default_rng(82)

# ---- precomputo de los 64 grafos internos de R ----
PARES = [(i, j) for i in range(NF) for j in range(i + 1, NF)]
NH = 1 << len(PARES)
DEGH = np.zeros((NH, NF), dtype=np.int64)
for H in range(NH):
    for idx, (i, j) in enumerate(PARES):
        if (H >> idx) & 1:
            DEGH[H, i] += 1
            DEGH[H, j] += 1

PERF = list(itertools.product((0, 1), repeat=4))  # (a,b,j1,j2)
KEYS = list(itertools.combinations_with_replacement(range(16), NF))  # 3876 multisets
ANCLAS = list(itertools.product((0, 1), repeat=5))  # (a1,b1,a2,b2,e0)


def nu_key(key, anc):
    """(nu[tau=0..3], P) exactos promediando sobre los 64 G[R]."""
    a1, b1, a2, b2, e0 = anc
    pa_u = np.array([PERF[p][0] for p in key])
    pb_u = np.array([PERF[p][1] for p in key])
    j1_u = np.array([PERF[p][2] for p in key])
    j2_u = np.array([PERF[p][3] for p in key])
    alpha = a1 + a2 + pa_u.sum()
    beta = b1 + b2 + pb_u.sum()
    delta = alpha - beta
    if abs(delta) > 1:
        return np.zeros(4), 0.0
    degJ1 = e0 + j1_u.sum()   # deg_F del vertice 1 de J0
    degJ2 = e0 + j2_u.sum()
    sg = -1.0 if ((degJ1 + degJ2) & 1) else 1.0   # w par
    cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
    # vectorizado sobre los 64 H
    degR = DEGH + (j1_u + j2_u)[None, :]          # deg_F de los libres, (64,4)
    DR = degR + (pa_u + pb_u)[None, :]            # D_u de los libres
    DJ1 = degJ1 + a1 + b1                          # D de J0 (escalares)
    DJ2 = degJ2 + a2 + b2
    nu = np.zeros(4)
    P = 0.0
    for pa, pb in cand:
        q = alpha + pa
        tR = q + 1 - DR                            # (64,4)
        t1 = q + 1 - DJ1
        t2 = q + 1 - DJ2
        okJ = (0 <= t1 <= 1) and (0 <= t2 <= 1)
        if not okJ:
            continue
        okR = ((tR == 0) | (tR == 1)).all(axis=1)
        suma = tR.sum(axis=1) + t1 + t2 + pa + pb
        adm = okR & (suma == q + 1)                # (64,)
        nadm = adm.sum()
        if nadm == 0:
            continue
        P += nadm / NH
        for tau in range(4):
            tt1, tt2 = tau & 1, (tau >> 1) & 1
            eta = -1.0 if (((W + tt1) * pa + tt2 * pb) & 1) else 1.0
            nu[tau] += eta * sg * nadm / NH
        # por Lema eta+/-: a lo sumo un candidato admisible por H; los eventos de los dos
        # candidatos son disjuntos, asi que sumar esta bien.
    return nu, P


print("precomputando nu(key, anclas): 3876 x 32 ...")
NU = np.zeros((len(KEYS), len(ANCLAS), 4))
PP = np.zeros((len(KEYS), len(ANCLAS)))
for ik, key in enumerate(KEYS):
    for ia, anc in enumerate(ANCLAS):
        nu, P = nu_key(key, anc)
        NU[ik, ia] = nu
        PP[ik, ia] = P
print("listo. P>0 en", int((PP > 0).sum()), "de", PP.size, "celdas (key,ancla)")

# pesos combinatorios por key dado el vector de conteos n (16,)
MULT = np.zeros((len(KEYS), 16), dtype=np.int64)
for ik, key in enumerate(KEYS):
    for p in key:
        MULT[ik, p] += 1

MEDIDO = {48: 0.130568, 96: 0.115061}


def peso_keys(n):
    """numero de R con cada multiset: prod_p C(n_p, mult_p)."""
    # C(n,0)=1, C(n,1)=n, C(n,2)=n(n-1)/2, ...
    out = np.ones(len(KEYS))
    for p in range(16):
        mp = MULT[:, p]
        npv = n[p]
        c = np.ones(len(KEYS))
        c = np.where(mp == 1, npv, c)
        c = np.where(mp == 2, npv * (npv - 1) / 2.0, c)
        c = np.where(mp == 3, npv * (npv - 1) * (npv - 2) / 6.0, c)
        c = np.where(mp == 4, npv * (npv - 1) * (npv - 2) * (npv - 3) / 24.0, c)
        out *= c
    return out


def simular(m, draws=1500, control=False):
    nu_glob = None
    if control:
        # (M-3): nu constante = promedio global ponderado por P (media firmada pura)
        w_unif = (PP).mean(axis=1)  # peso plano sobre anclas
        pass
    num_acc = 0.0
    den_acc = 0.0
    for _ in range(draws):
        ia = rng.integers(len(ANCLAS))
        n = rng.multinomial(m - 4, [1.0 / 16] * 16)
        w = peso_keys(n)
        den = float(w @ PP[:, ia])
        if den <= 0:
            continue
        if control:
            # media firmada global de ESTA ancla (sin variacion entre perfiles):
            mu = np.array([float(w @ NU[:, ia, t]) for t in range(4)])
            # el control es: reemplazar nu(key) por su media (den-ponderada) => mu igual!
            # el control correcto: barajar los nu entre keys rompiendo la correlacion con
            # el peso empirico => equivalente a usar n ESPERADO (sin fluctuacion):
            nbar = np.full(16, (m - 4) / 16.0)
            wbar = peso_keys(nbar)
            denb = float(wbar @ PP[:, ia])
            mu = np.array([float(wbar @ NU[:, ia, t]) for t in range(4)]) * (den / denb if denb > 0 else 0)
        else:
            mu = np.array([float(w @ NU[:, ia, t]) for t in range(4)])
        num_acc += np.abs(mu).mean()
        den_acc += den
    return num_acc / den_acc if den_acc > 0 else float("nan")


for m in (48, 96):
    r = simular(m)
    med = MEDIDO[m]
    err = abs(r - med) / med
    print(f"m={m}: ratio_pred={r:.6f}  medido={med:.6f}  desvio={100*err:.1f}%  "
          + ("(M-1) OK" if err <= 0.25 else "(M-1) FALLA"))
r48 = simular(48)
r96 = simular(96)
if r48 > 0 and r96 > 0:
    slope = np.log(r48 / r96) / np.log(96 / 48)
    print(f"(M-2) pendiente log-log del MODELO 48->96: {slope:.3f}  (1/sqrt(m) seria 0.5)")
c48 = simular(48, control=True)
c96 = simular(96, control=True)
print(f"(M-3) CONTROL sin fluctuacion de perfiles: m=48 -> {c48:.6f}, m=96 -> {c96:.6f}")
print("      (debe ser << medido; si no, el termino (ii) no es lo que se mide)")
