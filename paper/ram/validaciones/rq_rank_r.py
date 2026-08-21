"""RQ para referencia de rank r (el corte espectral) en vez de rank 1 (el estimador).

La maquinaria de P1 es parametrica en q: lo que pide no es una FORMA de referencia sino
que  q_uv quede EN BANDA.  Asi que la carga "re-derivar RQ1/RQ2 para rank O(log^3 m)"
tiene una precondicion medible: la referencia del corte, es en banda?

Mide, por host y por m:  rank del corte · fraccion de pares fuera de banda ·
max|q-qbar| · y el control de que la rank-1 (estimador) es un caso particular.
"""
import numpy as np

B0 = 0.20                     # exponente de clase bautizado
ETA = 0.05                    # banda [eta, 1-eta]


def host(tipo, m, seed):
    r = np.random.default_rng(seed)
    if tipo == "gnp":
        P = np.full((m, m), 0.5)
    elif tipo == "spread":                     # perfil de densidad por vertice
        d = np.linspace(0.35, 0.65, m); r.shuffle(d)
        P = np.outer(d, d) / np.mean(d)        # producto, en banda
        P = np.clip(P, 0.05, 0.95)
    elif tipo == "twin":                       # bloque de gemelos
        P = np.full((m, m), 0.5)
        b = m // 8
        P[:b, :] = 0.80; P[:, :b] = 0.80
    elif tipo == "plantado":                   # bloque denso chico (el adversario)
        P = np.full((m, m), 0.5)
        b = int(3 * np.sqrt(m))
        P[:b, :b] = 0.97
    A = (r.random((m, m)) < P).astype(float)
    A = np.triu(A, 1); A = A + A.T
    return A


def referencia_corte(A, b0=B0):
    """q_uv = qbar + suma de los rank-1 que el corte remueve.  Devuelve (Q, rank)."""
    m = A.shape[0]
    qbar = A.sum() / (m * (m - 1))
    Ab = A - qbar * (np.ones((m, m)) - np.eye(m))
    w, V = np.linalg.eigh(Ab)
    fuera = (w ** 2) >= m ** (1 + b0)
    r = int(fuera.sum())
    Q = qbar + (V[:, fuera] * w[fuera]) @ V[:, fuera].T
    np.fill_diagonal(Q, qbar)
    return Q, r, qbar


print("REFERENCIA DEL CORTE (rank r): esta EN BANDA?")
print(f"banda = [{ETA}, {1-ETA}]   b0 = {B0}")
print(f"{'host':>10} {'m':>6} {'rank r':>7} {'log^3 m':>8} | {'fuera banda':>12} "
      f"{'max|q-qb|':>10} {'q min':>7} {'q max':>7}")
for tipo in ("gnp", "spread", "twin", "plantado"):
    for m in (256, 512, 1024):
        A = host(tipo, m, 11)
        Q, r, qbar = referencia_corte(A)
        off = ~np.eye(m, dtype=bool)
        q = Q[off]
        fuera = np.mean((q < ETA) | (q > 1 - ETA))
        print(f"{tipo:>10} {m:>6} {r:>7} {np.log(m)**3:>8.0f} | {fuera*100:>11.3f}% "
              f"{np.abs(q-qbar).max():>10.4f} {q.min():>7.3f} {q.max():>7.3f}")

print()
print("CONTROL: la rank-1 (estimador de perfil) debe ser un CASO PARTICULAR del corte")
for tipo in ("spread", "twin"):
    A = host(tipo, 512, 11)
    Q, r, qbar = referencia_corte(A)
    m = 512
    Ab = A - qbar * (np.ones((m, m)) - np.eye(m))
    w, V = np.linalg.eigh(Ab)
    i1 = np.argmax(np.abs(w))
    Q1 = qbar + w[i1] * np.outer(V[:, i1], V[:, i1])
    off = ~np.eye(m, dtype=bool)
    # si r == 1 las dos referencias coinciden; si r > 1 el corte es estrictamente mas fino
    d = np.abs(Q - Q1)[off].max()
    print(f"  {tipo:>8}: rank del corte = {r};  max|Q_corte - Q_rank1| = {d:.4f}  "
          + ("IDENTICAS (r=1)" if r == 1 else f"el corte agrega {r-1} direccion(es)"))

print()
print("Y CUANTO BAJA LA ENERGIA CADA UNA (el punto de todo el ejercicio)")
print(f"{'host':>10} {'B_spec crudo':>13} {'tras rank-1':>12} {'tras corte':>11} {'tope m^b0':>10}")
for tipo in ("gnp", "spread", "twin", "plantado"):
    m = 512
    A = host(tipo, m, 11)
    qbar = A.sum() / (m * (m - 1))
    Ab = A - qbar * (np.ones((m, m)) - np.eye(m)); np.fill_diagonal(Ab, 0)
    lam = lambda M: np.abs(np.linalg.eigvalsh(M)).max() ** 2 / m
    w, V = np.linalg.eigh(Ab)
    i1 = np.argmax(np.abs(w))
    R1 = Ab - w[i1] * np.outer(V[:, i1], V[:, i1])
    fuera = (w ** 2) >= m ** (1 + B0)
    RC = (V[:, ~fuera] * w[~fuera]) @ V[:, ~fuera].T
    print(f"{tipo:>10} {lam(Ab):>13.2f} {lam(R1):>12.2f} {lam(RC):>11.2f} {m**B0:>10.2f}")
