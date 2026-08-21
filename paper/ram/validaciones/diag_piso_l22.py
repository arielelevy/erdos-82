# DIAG: el piso diagonal de E_L[Q]. Documento: L22_ventana_2026-08-15.md. 2026-08-15.
# DIAG: de donde sale el piso 2^l/m de E_L[Q]. La identidad L2.1 dice
#   sum_{S<=L} T_S^2 = sum_{u,u'} prod_v (1 + z_v(u) z_v(u')).
# Termino DIAGONAL (u = u'): prod_v (1 + z_v(u)^2) = prod_v 1/(q_v o 1-q_v) -- porque
#   1 + z^2 = 1 + (1-q)^2/(q(1-q)) = 1/q   (adyacente),   = 1/(1-q)  (no adyacente).
# En q = 1/2 eso es 2^l EXACTO por vertice => diagonal = n * 2^l => Q_diag = 2^l/n.
# El gap de gemelos NO toca la diagonal (u=u' no es un par de gemelos: w_v = z_v(u)^2,
# media 1 exacta). => el apreton (2(1-e0))^l es imposible: esta DEBAJO del piso.
import numpy as np
rng = np.random.default_rng(3)
m = 2048
A = (rng.random((m, m)) < 0.5).astype(np.int8); A = np.triu(A, 1); A = A + A.T
deg = A.sum(axis=0).astype(float); q = np.clip(deg / m, 1e-6, 1 - 1e-6)
print(" ell   Q_total    Q_diag(pred 2^l/n)   Q_offdiag   diag/total")
for ell in [6, 8, 10]:
    tots, digs = [], []
    for _ in range(30):
        L = rng.choice(m, size=ell, replace=False)
        mask = np.ones(m, bool); mask[L] = False
        n = mask.sum()
        Z = (A[np.ix_(mask, L)].astype(float) - q[L]) / np.sqrt(q[L] * (1 - q[L]))
        M = 1.0 + Z[:, None, :] * Z[None, :, :] if False else None
        # producto sobre v de (1+z_v(u)z_v(u')) via log-free: acumular
        P = np.ones((n, n))
        for j in range(ell):
            P *= 1.0 + np.outer(Z[:, j], Z[:, j])
        d = np.trace(P) / n ** 2
        t = P.sum() / n ** 2 - 1
        digs.append(d); tots.append(t)
    d, t = np.mean(digs), np.mean(tots)
    print(f" {ell:3d}  {t:.4e}   {d:.4e} ({2**ell/(m-ell):.4e})  {t-d:+.3e}   {d/t:.3f}")
