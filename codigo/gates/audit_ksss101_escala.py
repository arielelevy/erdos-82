import numpy as np

def modularity(A):
    d = A.sum(1).astype(float); return A - np.outer(d, d) / d.sum()

def gnp(m, p=0.5, seed=1):
    r = np.random.default_rng(seed); U = (r.random((m, m)) < p).astype(np.int8)
    A = np.triu(U, 1); return A + A.T

def com2(m, seed=2):
    r = np.random.default_rng(seed); P = np.full((m, m), 0.5)
    P[:m//2, :m//2] = 0.75
    U = (r.random((m, m)) < P).astype(np.int8); A = np.triu(U, 1); return A + A.T

def f2_rank(A):
    m = A.shape[0]; rows = [int(''.join(map(str, r)), 2) for r in A.astype(int)]
    piv = []; rk = 0
    for v in rows:
        for p in piv:
            v = min(v, v ^ p) if (v ^ p) < v else v
        # eliminacion gaussiana estandar F2
        for p in piv:
            if v.bit_length() == p.bit_length(): v ^= p
        if v: piv.append(v); piv.sort(key=lambda x: -x.bit_length()); rk += 1
    return rk

print(" ESCALADO: sigma_1(modularidad) y cola de Frobenius")
print(f"{'m':>6} {'host':>6} {'sigma_1':>9} {'s1/m':>8} {'s1/sqrt(m)':>11} "
      f"{'cola_{i>0}/m^2':>14} {'cola_{i>8}/m^2':>14} {'rank_F2':>8}")
for m in (256, 512, 1024, 2048, 4096):
    for name, A in (("gnp", gnp(m)), ("2com", com2(m))):
        X = modularity(A); s = np.linalg.svd(X, compute_uv=False)
        print(f"{m:>6} {name:>6} {s[0]:9.2f} {s[0]/m:8.4f} {s[0]/np.sqrt(m):11.2f} "
              f"{(s**2).sum()/m**2:14.4f} {(s[8:]**2).sum()/m**2:14.4f} "
              f"{f2_rank(A) if m<=1024 else -1:>8}")
