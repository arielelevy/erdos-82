# Frente B2. Traduccion del testigo T4 a grafos finitos (bloques aleatorios) y control de que no cambia el objeto.
#   (1) grados por parte y spread contra m*d, m*s;
#   (2) el halving del grafon (L = L1 u L2, y la mitad uniforme) en el grafo: tamano y spread;
#   (3) busqueda adversaria de un halving MAYOR que m/2 (pelado codicioso desde muchos arranques): cota inferior de h;
#   (4) busqueda adversaria de Y con |Y| >= 0.45 m y spread minimo (pelado hasta 0.45 m): cota superior del minimo.
# Las cotas del otro lado (h <= (1/2+o(1)) m; spread >= (17/40 - o(1)) s) son el lema de transferencia del informe.
# Uso: python B2_finito.py m semilla
import sys, numpy as np
m = int(sys.argv[1]); seed = int(sys.argv[2]); rng = np.random.default_rng(seed)
w = np.array([0.4, 0.1, 0.4, 0.1])
Qt = np.array([[-1.5, 0, 0, 1], [0, -1, -1, 0], [0, -1, 1.5, 0], [1, 0, 0, 1]]); P = 0.5 + Qt / 3
sizes = np.round(w * m).astype(int); m = int(sizes.sum()); part = np.repeat(np.arange(4), sizes)
R = rng.random((m, m)); A = (R < P[part][:, part]); A = np.triu(A, 1); A = (A | A.T).astype(np.int32)
deg = A.sum(1); sG = deg.max() - deg.min()
print(f"m={m} semilla={seed}  grados medios por parte/m = {[round(deg[part == i].mean() / m, 4) for i in range(4)]} (grafon 1/3,1/3,2/3,2/3)")
print(f"spread s_G = {sG}  s_G/m = {sG / m:.4f} (grafon 1/3)   ruido sqrt(m ln m) = {np.sqrt(m * np.log(m)):.0f}")

def spr(mask):
    d = A[mask][:, mask].sum(1); return d.max() - d.min()

def pelar(mask, parar):
    """quita de a uno el vertice de grado inducido mas alejado de la mediana hasta que parar(n, spread) sea cierto."""
    mask = mask.copy(); d = (A[:, mask].sum(1)).astype(np.int64); n = int(mask.sum())
    while True:
        dm = d[mask]; hi = dm.max(); lo = dm.min()
        if parar(n, hi - lo): return mask, n, hi - lo
        med = np.median(dm); idx = np.flatnonzero(mask)
        v = idx[np.argmax(dm)] if hi - med >= med - lo else idx[np.argmin(dm)]
        mask[v] = False; d -= A[:, v]; n -= 1

half = sG // 2
L = part <= 1
print(f"(2) L = L1 u L2: |L|/m = {L.sum() / m:.3f}, spr/s_G = {spr(L) / sG:.4f} (grafon 1/2);   H: spr/s_G = {spr(part >= 2) / sG:.4f}")
u = rng.random(m) < 0.5
print(f"    mitad uniforme: |S|/m = {u.sum() / m:.3f}, spr/s_G = {spr(u) / sG:.4f}")
for nm, x in (("L1", part == 0), ("H1", part == 2)):
    print(f"    parte {nm}: masa {x.sum() / m:.2f}, spr/s_G = {spr(x) / sG:.4f} (grafon 0; ruido)")

# (3) halving grande: arranques por fracciones de bloque (incluido V, mezclas aleatorias y el optimo del grafon inflado)
best = 0; arr = [np.ones(4), np.array([1, 1, 0.3, 0.3]), np.array([0.3, 0.3, 1, 1]), np.array([1, 1, 0.5, 0]), np.array([0.6, 1, 0.6, 1]),
                 np.array([1, 0, 1, 0]), np.array([1, 1, 1, 0]), np.array([1, 0, 1, 1])] + [rng.random(4) * 0.6 + 0.4 for _ in range(12)]
for fr in arr:
    mask = rng.random(m) < fr[part]
    _, n, sp = pelar(mask, lambda n, sp: sp <= half)
    best = max(best, n)
print(f"(3) mayor halving hallado (20 arranques, pelado): |S|/m = {best / m:.4f}   (grafon rho* = 1/2)")

# (4) spread minimo a |Y| >= 0.45 m
tgt = int(np.ceil(0.45 * m)); bsp = 10 ** 9
for fr in arr + [np.array([1, 1, 0, 0]), np.array([0, 0, 1, 1]), np.array([0.875, 1, 0, 0]), np.array([0, 0, 0.875, 1]), np.array([1, 1, 0.1, 0]), np.array([1, 0.5, 0.1, 0])]:
    mask = rng.random(m) < fr[part]
    if mask.sum() < tgt: continue
    _, n, sp = pelar(mask, lambda n, sp: n <= tgt)
    bsp = min(bsp, sp)
print(f"(4) menor spread hallado con |Y| = {tgt} (0.45 m): spr/s_G = {bsp / sG:.4f}   (grafon chi_0.45 = 17/40 = 0.425)")
