# Rendija Poisson (banda_rala 2026-08-09 §3): validacion del marco producto-Poisson
# en el regimen lambda ~ 1, que es donde vive la rendija (m/y < d < m ln y/(2y)).
# A escala finita la rendija es un filo del 4% (existe recien en y >= 8, o sea
# m >~ 6700 en la ventana); aca se valida el MARCO en lambda = 1.02 con y = 8,
# m = 4096 (c = 0.667, apenas sobre la ventana: es test de marco, no de teorema).
#
# CRITERIOS (fijados ANTES de correr):
#   CR1 (atomo por coordenada): TV(dist empirica de deg_S(v), Bin(y-1, p)) <= 0.02.
#   CR2 (producto + paridad):   P(Phi = 0) empirico / [2 * sum_r q_r^y] en [1/3, 3],
#       con q_r = P(Bin(y-1, p) = r). El factor 2 es la duplicacion de paridad
#       (probada en denso, nunca medida en ralo; y = 8 par => todo r factible).
import numpy as np, math, json, time

m, y, lam = 4096, 8, 1.02
p = lam / (y - 1)          # d = p*(m-1) ~ 596: dentro de la escala de la rendija
rng = np.random.default_rng(82)

t0 = time.time()
A = np.triu(rng.random((m, m)) < p, 1)
A = (A | A.T).astype(np.int8)
d_med = A.sum(1).mean()
p_emp = d_med / (m - 1)
print(f"G({m}, p={p:.4f}): d_medio={d_med:.1f}  lambda_emp={(y-1)*p_emp:.3f}  ({time.time()-t0:.0f}s)")

muestras = 300_000
cuentas = np.zeros(y * 2, dtype=np.int64)
phi0 = 0
t0 = time.time()
for _ in range(muestras):
    S = rng.choice(m, y, replace=False)
    degs = A[np.ix_(S, S)].sum(1)
    for dg in degs:
        cuentas[dg] += 1
    if (degs == degs[0]).all():
        phi0 += 1
dt = time.time() - t0

emp = cuentas / cuentas.sum()
binq = np.array([math.comb(y - 1, r) * p_emp**r * (1 - p_emp)**(y - 1 - r) for r in range(y * 2)])
tv = 0.5 * np.abs(emp - binq).sum()
pred = 2 * sum(q**y for q in binq)
pphi = phi0 / muestras
ratio = pphi / pred
print(f"TV(deg, Bin({y-1},p)) = {tv:.4f}   (CR1: <= 0.02)")
print(f"P(Phi=0) = {pphi:.5f} ({phi0} hits)  pred producto*2 = {pred:.5f}  ratio = {ratio:.3f}   (CR2: [1/3, 3])")
print(f"({dt:.0f}s)")
ok1, ok2 = tv <= 0.02, (1/3 <= ratio <= 3)
print("VEREDICTO:", "CR1", "CUMPLE" if ok1 else "FALLA", "| CR2", "CUMPLE" if ok2 else "FALLA")
json.dump({'m': m, 'y': y, 'p': p, 'lambda': lam, 'muestras': muestras, 'TV': float(tv),
           'P_phi0': pphi, 'pred': float(pred), 'ratio': float(ratio),
           'CR1': bool(ok1), 'CR2': bool(ok2)},
          open('resultados_funsearch/medir_rendija.json', 'w'), indent=1)
