# Frente E. Refinamiento del adversario fraccional sobre cografos: parte de una estructura (P, tipo, w),
# la hace crecer por DUPLICACIÓN de hojas (gemelo verdadero/falso de una hoja existente; conserva cografo),
# y optimiza pesos por búsqueda local. Minimiza rho* (retención fraccional exacta, ver E_cotree_frac.py).
# Uso: python E_cotree_refina.py TMAX SEED LMAX
import sys, time, numpy as np
import E_cotree_frac as M
rng = np.random.default_rng(int(sys.argv[2]))
TMAX = float(sys.argv[1]); LMAX = int(sys.argv[3])

def optimiza(P, tipo, w, iters, sigma0=0.04):
    cur, s = M.rho(P, tipo, w)
    for it in range(iters):
        w2 = np.abs(w + rng.normal(0, sigma0 / (1 + it / 20), len(w))); w2 /= w2.sum()
        c2, s2 = M.rho(P, tipo, w2)
        if s2 >= 0.05 and c2 < cur - 1e-9: cur, w, s = c2, w2, s2
    return cur, w, s

def duplica(P, tipo, w):
    L = len(w); u = int(rng.integers(0, L))
    P2 = np.zeros((L + 1, L + 1)); P2[:L, :L] = P
    P2[L, :L] = P[u]; P2[:L, L] = P[u]
    if rng.random() < 0.5: P2[L, u] = P2[u, L] = 1
    tipo2 = np.append(tipo, float(rng.random() < 0.5))
    w2 = np.append(w, w[u] / 2); w2[u] /= 2
    return P2, tipo2, w2

# semilla: K_a ⊔ I_b con a=2/3 (rho*=2/3)
P = np.zeros((2, 2)); tipo = np.array([1.0, 0.0]); w = np.array([2/3, 1/3])
best = (M.rho(P, tipo, w)[0], P, tipo, w)
print(f"inicio rho*={best[0]:.4f}"); sys.stdout.flush()
t0 = time.time()
while time.time() - t0 < TMAX:
    c0, P, tipo, w = best
    if len(w) < LMAX and rng.random() < 0.7:
        P2, tipo2, w2 = duplica(P, tipo, w)
    else:
        P2, tipo2, w2 = P.copy(), tipo.copy(), w.copy()
        if rng.random() < 0.3:
            i = int(rng.integers(0, len(w))); tipo2[i] = 1 - tipo2[i]
    c2, w2, s2 = optimiza(P2, tipo2, w2, 40)
    if s2 >= 0.05 and c2 < best[0] - 1e-6:
        best = (c2, P2, tipo2, w2)
        print(f"t={time.time()-t0:5.0f}s L={len(w2)} rho*={c2:.4f} s={s2:.4f} tipo={tipo2.astype(int).tolist()} w={np.round(w2,4).tolist()} P={P2.astype(int).tolist()}")
        sys.stdout.flush()
print(f"FINAL L<={LMAX} min rho*={best[0]:.4f}")
