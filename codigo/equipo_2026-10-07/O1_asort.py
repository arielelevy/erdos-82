"""O1 — asortatividad de grados A(G) = Σ_{uv∈E} f_u f_v / Σ_v f_v², f = d − d̄ (estadístico (★) de COORD 22:00).
Predicciones escritas ANTES de correr (O1_literatura_rutas §5quinquies):
  G(n,½): O(1) · G⊔Ḡ (G balanceado): ≈ −1/4 · H2 = H1⊔co(H1), H1 = G⊔Ḡ: ≈ +N/8 · co(H2): ≈ −N/8
  G(n,¼)⊔G(n,¾) (ejemplo KSSS): ≈ +n_lado/4 · modelo aditivo AKS/DM p_ij=(a_i+a_j)/2: O(1)
  logístico DM σ(x_i+x_j) centrado en densidad ≠ ½: signo de σ''(c) (asortativo si densidad < ½).
"""
import numpy as np
rng = np.random.default_rng(2200)

def A_stat(M):
    d = M.sum(1).astype(float); f = d - d.mean()
    return float(f @ M @ f / 2) / float(f @ f)

def gnp(n, p):
    U = np.triu(rng.random((n, n)) < p, 1); M = (U | U.T).astype(np.int64); return M

def comp(M):
    n = M.shape[0]; return (1 - M - np.eye(n, dtype=np.int64))

def du(M1, M2):
    n1, n2 = M1.shape[0], M2.shape[0]
    M = np.zeros((n1 + n2, n1 + n2), dtype=np.int64); M[:n1, :n1] = M1; M[n1:, n1:] = M2; return M

def modelo(n, P):
    U = np.triu(rng.random((n, n)) < P, 1); return (U | U.T).astype(np.int64)

for n in (200, 400, 800):
    G = gnp(n, 0.5); H1 = du(G, comp(G)); H2 = du(H1, comp(H1))
    K = du(gnp(n, 0.25), gnp(n, 0.75))
    a = rng.uniform(0.2, 0.8, n); Padd = (a[:, None] + a[None, :]) / 2
    x = rng.normal(0, 1, n); c = -1.0  # densidad ≈ σ(−1) ≈ 0,27
    Plog = 1 / (1 + np.exp(-(c + x[:, None] + x[None, :])))
    Plog2 = 1 / (1 + np.exp(-(+1.0 + x[:, None] + x[None, :])))
    print(f"n={n}: G(n,½) {A_stat(G):+.3f} | G⊔Ḡ {A_stat(H1):+.3f} | H2 {A_stat(H2):+.1f} (N/8={4*n/8:.0f})"
          f" | co(H2) {A_stat(comp(H2)):+.1f} | G¼⊔G¾ {A_stat(K):+.1f} (n/4={n/4:.0f})"
          f" | aditivo {A_stat(modelo(n, Padd)):+.3f} | logíst c=−1 {A_stat(modelo(n, Plog)):+.2f}"
          f" | logíst c=+1 {A_stat(modelo(n, Plog2)):+.2f}", flush=True)
