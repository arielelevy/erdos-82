# DIC-B4 (bancado de pares gemelos): verificacion del lema both-sides. 2026-08-15.
# LEMA (2 lineas, exacto): si acuerdo(u,v) >= (1-2e0)*m y deg_c(w) <= q_max*m para
# w in {u,v} y ambos colores, entonces |N_c(u) & N_c(v)| >= (1 - 2e0 - q_max)*m - 2
# EN LOS DOS COLORES (both-red y both-blue).
# CRITERIO PREFIJADO (BS1): host gnp(1024, 1/2) con 200 pares gemelos plantados
# (flip 2e0 = 0.04): para TODOS los pares plantados con grados en ventana [0.44, 0.56],
# min(both_red, both_blue) >= (1 - 0.04 - 0.56)*m - 2 = 0.40*m - 2, y el crossover con
# costo = log2(m/both_min) por 2 vertices da tasa > 0.
import numpy as np, math

rng = np.random.default_rng(82)
m, npairs, e0x2 = 1024, 200, 0.04
A = (rng.random((m, m)) < 0.5).astype(np.int8)
A = np.triu(A, 1); A = A + A.T
# plantar matching: fila 2i+1 = copia de 2i con fraccion e0x2 de flips
for i in range(npairs):
    u, v = 2 * i, 2 * i + 1
    A[v, :] = A[u, :]
    flips = rng.random(m) < e0x2
    A[v, flips] = 1 - A[v, flips]
    A[:, v] = A[v, :]; A[v, v] = 0; A[v, u] = A[u, v]

deg = A.sum(axis=1)
enventana = lambda w: 0.44 * m <= deg[w] <= 0.56 * m
peor, fallas, probados = 1e9, 0, 0
vara = (1 - e0x2 - 0.56) * m - 2
for i in range(npairs):
    u, v = 2 * i, 2 * i + 1
    if not (enventana(u) and enventana(v)):
        continue
    probados += 1
    br = int(np.sum((A[u] == 1) & (A[v] == 1))) - 0  # both-red
    bb = int(np.sum((A[u] == 0) & (A[v] == 0))) - 2  # both-blue (excluye u,v)
    bmin = min(br, bb)
    peor = min(peor, bmin)
    if bmin < vara:
        fallas += 1
print(f"BS1: {probados} pares en ventana; vara = {vara:.0f} = 0.40m-2")
print(f"     peor both-side = {peor}  ({peor/m:.3f}m)   fallas: {fallas}")
g = 1 / math.log2(3.799202739615937)
costo_v = math.log2(m / peor) / 2
tasa = 0.5 - g * costo_v
sigma = (0.5 + 0.0356 - g) / (tasa + (0.5 + 0.0356) * costo_v)
dprime = g + tasa * sigma - 0.5
print(f"     costo/vertice = {costo_v:.4f} bits  tasa = {tasa:+.4f}  delta' = {dprime:.4f}")
print("BS1", "OK" if (fallas == 0 and tasa > 0 and dprime > 0.021) else "FALLA")
