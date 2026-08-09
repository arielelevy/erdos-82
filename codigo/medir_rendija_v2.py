# Rendija Poisson, v2 — tras la FALLA de CR2 en medir_rendija.py (ratio 8.8):
# la autopsia dio el marco correcto (conteo de patrones regulares, no producto por
# coordenada): P(Phi=0) = sum_r |H(y,r)| p^{yr/2} (1-p)^{C(y,2)-yr/2}.
# |H(8,r)| = 1, 105, 3507, 19355, 19355, 3507, 105, 1 (r = 0..7; simetria complemento).
#
# CRITERIO (fijado ANTES de esta corrida, semilla fresca 83, muestra independiente):
#   CR2': P(Phi=0) empirico / prediccion-H en [0.8, 1.25].
import numpy as np, math, json, time

m, y, lam = 4096, 8, 1.02
p = lam / (y - 1)
rng = np.random.default_rng(83)

A = np.triu(rng.random((m, m)) < p, 1)
A = (A | A.T).astype(np.int8)
p_emp = A.sum(1).mean() / (m - 1)

NH = [1, 105, 3507, 19355, 19355, 3507, 105, 1]
pred = sum(NH[r] * p_emp**(y * r // 2) * (1 - p_emp)**(math.comb(y, 2) - y * r // 2)
           for r in range(y))

muestras = 300_000
phi0 = 0
t0 = time.time()
for _ in range(muestras):
    S = rng.choice(m, y, replace=False)
    degs = A[np.ix_(S, S)].sum(1)
    if (degs == degs[0]).all():
        phi0 += 1
pphi = phi0 / muestras
ratio = pphi / pred
ok = 0.8 <= ratio <= 1.25
print(f"p_emp={p_emp:.5f}  P(Phi=0)={pphi:.5f} ({phi0} hits)  pred-H={pred:.5f}  "
      f"ratio={ratio:.3f}  ({time.time()-t0:.0f}s)")
print("CR2' [0.8, 1.25]:", "CUMPLE" if ok else "FALLA")
json.dump({'m': m, 'y': y, 'p': p, 'muestras': muestras, 'P_phi0': pphi,
           'pred_H': float(pred), 'ratio': float(ratio), 'CR2p': bool(ok)},
          open('resultados_funsearch/medir_rendija_v2.json', 'w'), indent=1)
