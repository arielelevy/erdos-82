import numpy as np

B0 = 0.20  # el exponente que voy a bautizar b0

def host_plantado(m, seed=3, q=0.5):
    """host gnp con un bloque plantado de tamano 3*sqrt(m) — el adversario del gate."""
    r = np.random.default_rng(seed)
    U = r.random((m, m))
    X = np.where(U < q, 1.0, -1.0)
    X = np.triu(X, 1); X = X + X.T; np.fill_diagonal(X, 0.0)
    b = int(3*np.sqrt(m))
    idx = np.arange(b)
    X[np.ix_(idx, idx)] = 1.0          # bloque plantado (clique de signos +)
    np.fill_diagonal(X, 0.0)
    return X

def bspec(X):
    m = X.shape[0]
    return np.abs(np.linalg.eigvalsh(X)).max()**2 / m

def corte(X, b0):
    """corte espectral: saca los autovalores con lambda^2 >= m^{1+b0}. Devuelve residual y rank."""
    m = X.shape[0]
    w, V = np.linalg.eigh(X)
    umbral = m**(1.0 + b0)
    malos = (w**2) >= umbral
    Xr = (V[:, ~malos] * w[~malos]) @ V[:, ~malos].T
    return Xr, int(malos.sum())

print(f"ADVERSARIO PLANTADO — (H2) por escala, con y sin re-aplicar el corte   (b0 = {B0})")
print(f"{'m':>6} {'B_spec crudo':>13} {'tope m^b0':>10} {'crudo pasa?':>12} | "
      f"{'rank cortado':>12} {'B_spec residual':>16} {'residual pasa?':>15}")
m0 = 2048
X0 = host_plantado(m0)
r = np.random.default_rng(99)
orden = r.permutation(m0)
for m in [2048, 1091, 613, 374, 254]:
    sub = np.sort(orden[:m])
    X = X0[np.ix_(sub, sub)]
    B = bspec(X)
    tope = m**B0
    Xr, k = corte(X, B0)
    Br = bspec(Xr)
    print(f"{m:>6} {B:>13.2f} {tope:>10.2f} {'SI' if B<=tope else 'NO':>12} | "
          f"{k:>12} {Br:>16.3f} {'SI' if Br<=tope else 'NO':>15}")

print()
print("La banda de b0, con las dos restricciones de la cadena:")
d_star = 0.0356
print(f"  inferior: delta < kappa = b0/4  y hace falta delta hasta delta* = {d_star}")
print(f"            => b0 > 4*delta* = {4*d_star:.4f}")
print(f"  superior: el adversario de Hbar tiene B_spec = Omega(m^0.45) y debe quedar FUERA")
print(f"            => b0 < 0.45")
print(f"  banda = ({4*d_star:.4f}, 0.45)   ancho {0.45-4*d_star:.4f}   NO VACIA")
print(f"  eleccion b0 = {B0}: kappa = {B0/4} > delta* = {d_star}  (margen {B0/4/d_star:.2f}x)")
print(f"                      y {B0} < 0.45 con margen {0.45/B0:.2f}x")
print()
print(f"  ATENCION: el eps0 de gemelos vive en [0.0440, 0.068]. Si se identificara con b0:")
print(f"            kappa = 0.068/4 = {0.068/4:.4f} < delta* = {d_star}  y  < g-1/2 = 0.01929")
print(f"            => matarian los dos teoremas. Por eso hay que separar los nombres.")
