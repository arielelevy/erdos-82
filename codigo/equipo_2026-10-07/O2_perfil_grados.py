# O2_perfil_grados.py — perfil de grados de los minimizadores vs AKS (p_i = 1/4 + i/(2n)) y ajuste del
# modelo de rango 1 / logistico. O2, sin gate. uso: python O2_perfil_grados.py archivos...
import sys, numpy as np
sys.path.insert(0, ".")
from O2_estructura import leer
for p in sys.argv[1:]:
    A = leer(p); n = len(A); d = np.sort(A.sum(1)); x = (np.arange(n) + 0.5) / n
    q = d / (n - 1)
    pend, ord0 = np.polyfit(x, q, 1); res = q - (pend * x + ord0)
    # modelo AKS: p_ij = p_i p_j con p_i^2 ~ ... ; ajuste: E[A_ij] = s_i s_j, s por iteracion de punto fijo
    s = np.sqrt(A.sum(1) / n + 1e-9)
    for _ in range(200):
        s = (A @ s) / (np.dot(s, s) - s * s); s = np.clip(s, 1e-6, None)
    Pm = np.clip(np.outer(s, s), 1e-6, 1 - 1e-6); m = ~np.eye(n, dtype=bool)
    ll1 = (A * np.log(Pm) + (1 - A) * np.log(1 - Pm))[m].sum() / 2
    p0 = A[m].mean(); ll0 = (A * np.log(p0) + (1 - A) * np.log(1 - p0))[m].sum() / 2
    # correlacion: arista entre i,j vs d_i + d_j (aditivo) y d_i d_j (multiplicativo)
    dd = A.sum(1); iu = np.triu_indices(n, 1)
    c_add = np.corrcoef(A[iu], (dd[:, None] + dd[None, :])[iu])[0, 1]
    print(f"{p.split('/')[-1]:40s} q_sorted: pendiente={pend:.3f} (AKS: 0.5) ordenada={ord0:.3f} (AKS: 0.25) rms_res={res.std():.3f} | "
          f"logL rango1-gnp = {ll1-ll0:.1f} ({n} params) | corr(A_ij, d_i+d_j)={c_add:.3f}")
