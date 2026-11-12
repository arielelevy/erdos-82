# Frente B2. Adversario de A1 (COLAPSO) en grafones escalonados de K partes con densidades en [0,1].
# Minimiza  J = (rho* - 1/2) + LAM * max(0, c - chi_eta)   (rho*, chi exactos por MILP; ver B2_core.py)
#   modo "frontera": lo de arriba.   modo "sinchi" (control de poder 1): c = 0, debe reencontrar rho* -> 1/2.
#   modo "sinrho"  (control de poder 2): maximiza chi_eta solo, debe encontrar no-colapso.
# Busqueda: (1+1)-ES con paso adaptativo (regla 1/5), mutaciones densas y ralas, reinicios; arranques aleatorios
# ("rand") o sembrados en un resistente de dos mitades refinado y perturbado ("seed").
# Uso: python B2_adversario.py K c eta TMAX SEED modo arranque
import sys, time, json, numpy as np
import B2_core as C
K = int(sys.argv[1]); cc = float(sys.argv[2]); eta = float(sys.argv[3]); TMAX = float(sys.argv[4]); SEED = int(sys.argv[5])
modo = sys.argv[6]; arr = sys.argv[7]
LAM = 3.0; SMIN = 0.02; WMIN = 1e-3
rng = np.random.default_rng(SEED)
iu = np.triu_indices(K)

def unpack(th):
    w = np.abs(th[:K]) + 1e-12; w = w / w.sum()
    Q = np.zeros((K, K)); Q[iu] = np.clip(th[K:], 0, 1); Q = Q + np.triu(Q, 1).T
    return w, Q

def evalua(th):
    w, Q = unpack(th)
    s = C.spread(w, Q)
    if s < SMIN: return None
    if modo == "sinrho":
        ch = C.chi_milp(w, Q, 0.5 - eta)
        if not np.isfinite(ch): return None
        return (-ch, np.nan, ch, s)
    r = C.rho_milp(w, Q)
    if not np.isfinite(r): return None
    if modo == "sinchi": return (r - 0.5, r, np.nan, s)
    ch = C.chi_milp(w, Q, 0.5 - eta)
    if not np.isfinite(ch): return None
    return ((r - 0.5) + LAM * max(0.0, cc - ch), r, ch, s)

def arranque():
    if arr == "rand":
        return np.concatenate([rng.dirichlet(np.ones(K) * 3), rng.random(K * (K + 1) // 2)])
    # sembrado: dos mitades H (K//2 partes) y L (resto), P_HH = 1/2+a, P_LL = 1/2-a, P_HL = 1/2, mas ruido
    kh = K // 2; a = rng.uniform(0.1, 0.5); sg = rng.choice([0.02, 0.05, 0.1, 0.2])
    w = np.concatenate([rng.dirichlet(np.ones(kh) * 2) / 2, rng.dirichlet(np.ones(K - kh) * 2) / 2])
    Q = np.full((K, K), 0.5); Q[:kh, :kh] = 0.5 + a; Q[kh:, kh:] = 0.5 - a
    E = rng.normal(0, sg, (K, K)); Q = np.clip(Q + (E + E.T) / 2, 0, 1)
    return np.concatenate([w, Q[iu]])

t0 = time.time(); gbest = None; nev = 0; nrun = 0
n = K + K * (K + 1) // 2
while time.time() - t0 < TMAX:
    th = arranque(); v = evalua(th); nev += 1
    if v is None: continue
    nrun += 1; sg = 0.1; fails = 0
    while time.time() - t0 < TMAX and sg > 2e-5 and fails < 400:
        d = rng.normal(0, sg, n)
        tipo = rng.integers(3)
        if tipo == 1: d *= (rng.random(n) < 3.0 / n)
        elif tipo == 2: d *= (rng.random(n) < 0.3)
        d[:K] *= 0.5
        th2 = th + d; th2[K:] = np.clip(th2[K:], 0, 1); th2[:K] = np.abs(th2[:K])
        v2 = evalua(th2); nev += 1
        if v2 is not None and v2[0] < v[0] - 1e-10:
            th, v = th2, v2; sg *= 1.5; fails = 0
        else:
            sg *= 0.97; fails += 1
    if gbest is None or v[0] < gbest[0][0] - 1e-9:
        gbest = (v, th.copy())
        w, Q = unpack(th)
        print(json.dumps({"K": K, "c": cc, "eta": eta, "modo": modo, "arr": arr, "seed": SEED, "t": round(time.time() - t0),
                          "nev": nev, "run": nrun, "J": v[0], "rho": v[1], "chi": v[2], "s": v[3],
                          "w": w.tolist(), "Q": Q.tolist()}), flush=True)
print(json.dumps({"FINAL": True, "K": K, "c": cc, "eta": eta, "modo": modo, "arr": arr, "seed": SEED, "nev": nev, "runs": nrun,
                  "J": gbest[0][0], "rho": gbest[0][1], "chi": gbest[0][2]}), flush=True)
