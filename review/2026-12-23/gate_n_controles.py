"""Instrumento del gate de N (teorema-A-2). No importa n_controles.py ni k_controles.py.
Controla en el régimen lineal kappa = x*y: (a) piso (y-2k) de la forma cuadrática,
(b) segunda inclinación, |Xi-Xi'|*y/k y log-det*y/k^2, (c) álgebra de la suma de N sec. 4."""
import math
import numpy as np

rng = np.random.default_rng(12345)


def edges(y):
    return np.array([(u, v) for u in range(y) for v in range(u + 1, y)])


def incidence(y, E):
    Z = np.zeros((len(E), y))
    Z[np.arange(len(E)), E[:, 0]] = 1
    Z[np.arange(len(E)), E[:, 1]] = 1
    return Z


def xi(Z, p):
    v = p * (1 - p)
    Q = Z.T @ (v[:, None] * Z)
    C = Z @ np.linalg.solve(Q, Z.T)
    V = np.diag(C).copy()
    a, b = v * (1 - 6 * v) / 24, v * (1 - 2 * p) / 6
    bV = b * V
    value = 3 * np.sum(a * V * V) - 0.5 * (9 * bV @ C @ bV + 6 * b @ (C ** 3) @ b)
    return value, np.linalg.slogdet(Q)[1]


def tilt(Z, p, target):
    """inclina p por e^{-s_e} hasta que los grados medios sean target (Newton)."""
    eta = np.zeros(Z.shape[1])
    odds = p / (1 - p)
    for _ in range(60):
        o = odds * np.exp(-(Z @ eta))
        q = o / (1 + o)
        r = Z.T @ q - target
        if np.abs(r).max() < 1e-9:
            return q, eta
        eta += np.linalg.solve(Z.T @ ((q * (1 - q))[:, None] * Z), r)
    raise RuntimeError("Newton no converge")


print("y  k  piso(min autovalor - (y-2k))  |dXi|*y/k  dlogdet*y/k^2  max|eta_I|*y/k  max|eta_fuera|*y^2/k^2")
for y in (32, 64, 96):
    for k in (y // 32 + 1, y // 8, y // 4):
        if k < 2:
            continue
        E = edges(y)
        Zk = incidence(y, E)
        inner = (E[:, 0] < k) & (E[:, 1] < k)
        Zo = Zk[~inner]
        piso = np.linalg.eigvalsh(Zo.T @ Zo)[0] - (y - 2 * k)
        worst = [0.0, 0.0, 0.0, 0.0]
        for trial in range(6):
            p = rng.uniform(0.25, 0.75, len(E))
            base = Zo.T @ p[~inner]
            g = np.zeros(y)
            # H extremos (grado 0 o k-1 en I) y aleatorios; g = deg_H - sum p en I
            degH = {0: np.zeros(k), 1: np.full(k, k - 1.0)}.get(trial, rng.integers(0, k, k).astype(float))
            g[:k] = degH - (Zk[inner].T @ p[inner])[:k]
            q, eta = tilt(Zo, p[~inner], base - g)
            x1, l1 = xi(Zk, p)
            x2, l2 = xi(Zo, q)
            vals = [abs(x1 - x2) * y / k, (l1 - l2) * y / k**2,
                    np.abs(eta[:k]).max() * y / k, np.abs(eta[k:]).max() * y**2 / k**2]
            worst = [max(a, b) for a, b in zip(worst, vals)]
        print(y, k, round(piso, 6), *(round(w, 3) for w in worst))

# (c) álgebra de N sec. 4, en logaritmos y sin usar el redondeo de C2
bad = 0
for c0 in (1 / 32, 1 / 100, 1e-3):
    for C1 in (1.0, 5.0, 100.0):
        for om in (0.5, 0.05):
            g = 2 * om
            C2 = math.log(C1) + 0.5 * math.log(1 / c0) + 0.5 * math.log(2 * math.pi) + 0.1
            logc2 = math.log(c0 * g / (8 * math.e)) - (C2 + 1) / c0
            for y in (10**4, 10**6, 10**8):
                # n = y^2/c^2 ; w = om/sqrt(y) ; M = wn/2
                logn = 2 * math.log(y) - logc2
                logM = math.log(om / 2) - 0.5 * math.log(y) + logn
                logmu = 2 * math.log(y) - logM + math.log1p(2 * y * math.exp(-min(logM, 700)) * 2)
                for k in (int(c0 * y) + 1, int(2 * c0 * y), y // 2, y - 1, y):
                    lnh = k * (1 + logmu - math.log(k))
                    lnrho = math.log(y) + (y - k) * (math.log(C1) - 0.5 * math.log(k)) \
                        + (y - 1) / 2 * math.log(2 * math.pi * y)
                    bad += lnh + lnrho > -y
print("fallas en el rango c0*y < kappa <= y:", bad)
