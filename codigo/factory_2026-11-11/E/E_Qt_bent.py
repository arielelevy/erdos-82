# Frente E. Testigo contra «spread lineal + resistencia => módulos / gemelos»:
# Q_t = K_t (altos) / I_t (bajos) con cruce de Walsh B_uv = f(u xor v), f(x,y)=bent(x) xor y, t=2^(2r+1).
# Verifica: cruce t/2-regular, sigma_2, PRIMALIDAD (ningún módulo no trivial), ausencia de gemelos,
# h exacto por fuerza bruta (t=8) y por CP-SAT en modo decisión (t=32), contra la cota del lema de
# sustitución entera (consulta_halving_entero_2026-10-10): |S|/|H| < 1/2 + (2+sigma_2)/t.
import sys, itertools, numpy as np
def bent(x, r):
    v = 0
    for i in range(r): v ^= ((x >> (2*i)) & 1) & ((x >> (2*i+1)) & 1)
    return v
def build(r):
    t = 2**(2*r+1)
    f = lambda z: bent(z >> 1, r) ^ (z & 1)
    B = np.array([[f(u ^ v) for v in range(t)] for u in range(t)], dtype=np.int64)
    A = np.zeros((2*t, 2*t), dtype=np.int64)
    A[:t, :t] = 1 - np.eye(t, dtype=np.int64); A[:t, t:] = B; A[t:, :t] = B.T
    return t, B, A
def es_primo(A):
    n = A.shape[0]; rows = [int("".join(map(str, A[i][::-1])), 2) for i in range(n)]
    full = (1 << n) - 1
    for a in range(n):
        for b in range(a+1, n):
            M = (1 << a) | (1 << b)
            while True:   # clausura: agregar todo x fuera de M que distingue dos vértices de M
                ins = [i for i in range(n) if (M >> i) & 1]
                r0 = rows[ins[0]]; dif = 0
                for i in ins[1:]: dif |= (rows[i] ^ r0)
                dif &= ~M & full
                if dif == 0: break
                M |= dif
            if M != full: return False, (a, b, bin(M).count("1"))
    return True, None
def h_bruto(A):
    n = A.shape[0]; rows = [int("".join(map(str, A[i][::-1])), 2) for i in range(n)]
    s = int(A.sum(1).max() - A.sum(1).min()); D = s // 2; best = 0; F = 0
    for S in range(1, 1 << n):
        k = S.bit_count()
        if k <= best and k <= F: continue
        ds = [(rows[v] & S).bit_count() for v in range(n) if (S >> v) & 1]
        sp = max(ds) - min(ds)
        if sp <= D and k > best: best = k
        if sp == 0 and k > F: F = k
    return s, D, best, F
def h_cpsat(A, k, tl=240):
    from ortools.sat.python import cp_model
    n = A.shape[0]; s = int(A.sum(1).max() - A.sum(1).min()); D = s // 2
    mdl = cp_model.CpModel(); x = [mdl.NewBoolVar(f"x{i}") for i in range(n)]; c = mdl.NewIntVar(0, n, "c")
    for v in range(n):
        dv = sum(x[u] for u in range(n) if A[v, u])
        mdl.Add(dv >= c).OnlyEnforceIf(x[v]); mdl.Add(dv <= c + D).OnlyEnforceIf(x[v])
    mdl.Add(sum(x) >= k)
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = tl; sol.parameters.num_search_workers = 4
    return sol.StatusName(sol.Solve(mdl))
if __name__ == "__main__":
    for r in (1, 2, 3):
        t, B, A = build(r)
        sv = np.linalg.svd(B.astype(float), compute_uv=False)
        d = A.sum(1); s = int(d.max() - d.min())
        pr, w = es_primo(A)
        gem = any((np.array_equal(np.delete(A[i], [i, j]), np.delete(A[j], [i, j]))) for i in range(2*t) for j in range(i+1, 2*t))
        cota = 2*t*(0.5 + (2 + sv[1])/t)
        print(f"t={t} m={2*t} cruce regular={set(B.sum(0))|set(B.sum(1))} sigma1={sv[0]:.3f} sigma2={sv[1]:.3f} spread={s} primo={pr} {w} gemelos={gem} cota_lema |S|<{cota:.2f} (ret<{cota/(2*t):.4f})"); sys.stdout.flush()
        if r == 1:
            print("  fuerza bruta (s, D, h, F) =", h_bruto(A)); sys.stdout.flush()
        if r == 2 and len(sys.argv) > 1:
            for k in map(int, sys.argv[1:]):
                print(f"  CP-SAT decisión |S|>={k}: {h_cpsat(A, k)}"); sys.stdout.flush()
