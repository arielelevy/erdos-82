import numpy as np

def sign_host(m, q, seed):
    r = np.random.default_rng(seed)
    U = r.random((m, m))
    X = np.where(U < q, 1.0, -1.0)
    X = np.triu(X, 1); X = X + X.T
    np.fill_diagonal(X, 0.0)
    return X

print("B_spec = lambda_max^2 / m  sobre la MATRIZ DE SIGNOS")
print(f"{'q':>6} | " + " ".join(f"{m:>8}" for m in [256,512,1024,2048]) + " |  (2q-1)^2 m  @m=2048")
for q in [0.500, 0.544, 0.570]:
    fila = []
    for m in [256,512,1024,2048]:
        X = sign_host(m, q, 7)
        lam = np.abs(np.linalg.eigvalsh(X)).max()
        fila.append(lam*lam/m)
    pred = (2*q-1)**2 * 2048
    print(f"{q:>6.3f} | " + " ".join(f"{v:8.3f}" for v in fila) + f" |  {pred:8.2f}")

print()
print("La identidad de la diagonal:  sum_{u!=v} <x_u,x_v>^2 = tr(X^4) - SUSTRAENDO")
m, q = 512, 0.544
X = sign_host(m, q, 11)
G = X @ X
lhs = (G**2).sum() - np.trace(G @ G.T).real*0 - np.sum(np.diag(G)**2)  # suma u!=v de <x_u,x_v>^2
tr4 = np.trace(np.linalg.matrix_power(X, 4))
diag_signos = m**3
diag_real = np.sum(np.diag(G)**2)
print(f"  matriz de SIGNOS      : ||x_u||^2 = {np.diag(G)[0]:.0f} para todo u  ->  sustraendo = m^3 = {diag_signos:.4e}")
print(f"                          tr(X^4) - m^3 = {tr4 - diag_signos:.6e}   vs   suma real = {lhs:.6e}   OK={np.isclose(tr4-diag_signos, lhs)}")

# ahora la matriz RE-CENTRADA por pares: x_uv - mu_uv, con perfil por grados
d = (X > 0).sum(1) / (m-1)
mu = np.outer(2*d-1, np.ones(m)); mu = (mu + mu.T)/2
Y = X - mu; np.fill_diagonal(Y, 0.0)
Gy = Y @ Y
lhs_y = (Gy**2).sum() - np.sum(np.diag(Gy)**2)
tr4_y = np.trace(np.linalg.matrix_power(Y, 4))
print(f"  matriz RE-CENTRADA    : ||y_u||^2 varia ({np.diag(Gy).min():.1f} a {np.diag(Gy).max():.1f})")
print(f"                          sustraendo correcto sum_u ||y_u||^4 = {np.sum(np.diag(Gy)**2):.6e}   vs   m^3 = {m**3:.6e}")
print(f"                          tr(Y^4) - m^3       = {tr4_y - m**3:.6e}  (error rel {abs((tr4_y-m**3)-lhs_y)/abs(lhs_y):.3e})")
print(f"                          tr(Y^4) - sum||y||^4= {tr4_y - np.sum(np.diag(Gy)**2):.6e}  OK={np.isclose(tr4_y-np.sum(np.diag(Gy)**2), lhs_y)}")
lam_y = np.abs(np.linalg.eigvalsh(Y)).max()
print(f"  y su B_spec re-centrado: {lam_y**2/m:.3f}   (contra {np.abs(np.linalg.eigvalsh(X)).max()**2/m:.1f} sin centrar)")
