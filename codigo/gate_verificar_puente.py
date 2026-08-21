"""VERIFICACION del bloqueante central del gate: el puente §6<->§7 confunde q GLOBAL con h de BLOQUE?

EL CARGO (referee hostil, 22/08)
-------------------------------
  «Remark 6.3 (la forma cerrada) usa q = densidad GLOBAL. Lemma 7.1 (el rincon) usa h =
   densidad de BLOQUE. El rincon tiene densidad global -> 1/2, o sea CUMPLE el pinning que
   supuestamente viola, y su parte matricial es Theta(m^5), no Theta(m^6). El host que SI
   rompe el pinning es el de UN BLOQUE G(m, 1-h), y ese tiene kappa ~ 0,03, muy por DEBAJO
   de kappa* = 0,2372, asi que no sirve para el Corolario 7.2. Hacen falta DOS hosts
   distintos y ninguno lleva las dos cosas.»

Si el cargo es cierto, «las dos obstrucciones son UNA» es falso como esta escrito.

Y DOS CARGOS MAS, que se verifican con el mismo instrumento:
  (B) prob:M4 no es abierto: es FALSO. G(m, 1-h) es C-Ramsey y tiene |1-2q| = 2h-1
      CONSTANTE => Sum f_W^3 ~ C(m,4) eps^12 = Theta(m^4), no O(m^2 polylog).
  (C) «los DOS UMBRALES» (m^{-1/6} para (M4-j3) y m^{-1/4} para el blanco, con ventana que
      se ENSANCHA) es falso: D/m^5 = m^2 eps^12 + 3m eps^4, o sea D tambien pide
      eps = O(m^{-1/4}). Los dos lados se caen JUNTOS y la ventana es VACIA.
      ⚠ Esto refuta documentos/R1_b8_dos_umbrales_2026-08-22.md, que es MIO de esta sesion.
  (D) el Lema E1 es falso sin casi-regularidad: la estrella K_{1,m-1} tiene (B^2)_uu >> m.

CRITERIOS, FIJADOS ANTES
  (V-1) el rincon: si |1-2q_global| = O(m^{-1/2}) y matricial/m^5 ~ 3, el cargo (A) es
        CIERTO y hay que reescribir el puente.
  (V-2) un bloque G(m,1-h): si |1-2q| = 2h-1 (constante) y kappa << kappa*, entonces los
        dos hosts son necesariamente distintos y hay que separar los dos enunciados.
  (V-3) si Sum f_W^3 / m^2 CRECE con m en G(m,1-h) estando en clase, prob:M4 es FALSO.
  (V-4) si a eps = m^{-1/5} (dentro de la «ventana») D/m^5 crece como 3m eps^4 = 3m^{1/5},
        la ventana es vacia y R1_b8_dos_umbrales esta mal.
  (V-5) la estrella: si max_u (B^2)_uu > m, el Lema E1 necesita hipotesis.

USO
    python gate_verificar_puente.py
"""

import math

import numpy as np

RNG = np.random.default_rng(82)


def sign_matrix(A):
    X = np.where(A == 1, -1.0, 1.0).astype(np.float64)
    np.fill_diagonal(X, 1.0)
    return X


def dens(A):
    m = A.shape[0]
    return A.sum() / (m * (m - 1))


def kappa(A):
    m = A.shape[0]
    d = A.sum(axis=1).astype(float)
    B = A.astype(float) - np.outer(d, d) / d.sum()
    ev = np.linalg.eigvalsh(B)
    return max(abs(ev[0]), abs(ev[-1])) / m


def sum_rho3_off(A):
    """Sum_{v != v'} rho^3, exacto, O(m^3) por matmul."""
    m = A.shape[0]
    X = sign_matrix(A)
    R = (X @ X.T) / m
    return float((R ** 3).sum() - np.trace(R ** 3))


def matricial_sobre_m5(A):
    """(3m-2)m^4 + (6m-8)(SumT3^2 - m^4), con SumT3^2 = m^3 Sum_{v,v'} rho^3."""
    m = A.shape[0]
    s3 = sum_rho3_off(A) + m          # + la diagonal (rho=1)
    sT32 = m ** 3 * s3
    mat = (3 * m - 2) * m ** 4 + (6 * m - 8) * (sT32 - m ** 4)
    return mat / m ** 5


def sum_f4_cubo(A, muestras=200000):
    """Sum_{|W|=4} f_W^3 estimado: promedio sobre W muestreados x C(m,4)."""
    m = A.shape[0]
    X = sign_matrix(A)
    idx = RNG.integers(0, m, size=(muestras, 4))
    ok = (idx[:, 0] != idx[:, 1]) & (idx[:, 0] != idx[:, 2]) & (idx[:, 0] != idx[:, 3]) \
        & (idx[:, 1] != idx[:, 2]) & (idx[:, 1] != idx[:, 3]) & (idx[:, 2] != idx[:, 3])
    idx = idx[ok]
    P = X[idx[:, 0]] * X[idx[:, 1]] * X[idx[:, 2]] * X[idx[:, 3]]
    f = P.mean(axis=1)
    return math.comb(m, 4) * float((f ** 3).mean()), float(f.mean())


def greedy_alpha_omega(A):
    m = A.shape[0]
    out = []
    for clique in (True, False):
        M = A if clique else (1 - A - np.eye(m, dtype=A.dtype))
        orden = np.argsort(-M.sum(axis=1))
        S = []
        for v in orden:
            if all(M[v, u] for u in S):
                S.append(int(v))
        out.append(len(S))
    return out[0], out[1]


def rincon(m, C):
    h = 2.0 ** (-2.0 / C)
    P = np.full((m, m), 1.0 - h)
    mit = m // 2
    P[:mit, mit:] = h
    P[mit:, :mit] = h
    U = RNG.random((m, m))
    A = (U < P).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def un_bloque(m, p):
    U = RNG.random((m, m))
    A = (U < p).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


print("VERIFICACION DEL BLOQUEANTE CENTRAL DEL GATE")
print("=" * 100)

# ---------------------------------------------------------------- (V-1)
print("\n[V-1] EL RINCON de dos bloques (el host del Lema 7.1): que densidad GLOBAL tiene?")
print(f"      {'C':>7} {'m':>6} {'h':>7} {'q_global':>9} {'|1-2q|':>9} {'m^-1/6':>8} "
      f"{'matricial/m^5':>14} {'kappa':>7}")
for C in (4.546, 6.0, 8.0):
    for m in (256, 1024):
        A = rincon(m, C)
        q = dens(A)
        print(f"      {C:>7.3f} {m:>6} {2.0**(-2.0/C):>7.4f} {q:>9.5f} {abs(1-2*q):>9.5f} "
              f"{m**-(1/6):>8.4f} {matricial_sobre_m5(A):>14.3f} {kappa(A):>7.4f}")
print("      => si |1-2q| << m^-1/6 y matricial/m^5 ~ 3, el rincon CUMPLE el pinning")
print("         y el puente tal como esta escrito es FALSO.")

# ---------------------------------------------------------------- (V-2)
print("\n[V-2] UN BLOQUE G(m, 1-h): rompe el pinning, pero sirve para el Corolario 7.2?")
print(f"      {'C':>7} {'m':>6} {'p=1-h':>7} {'|1-2q|':>9} {'matricial/m^5':>14} "
      f"{'kappa':>7} {'kappa*':>7} {'greedy w/a':>12} {'cap':>7}")
for C in (4.546, 6.0, 8.0):
    for m in (256, 1024):
        h = 2.0 ** (-2.0 / C)
        A = un_bloque(m, 1.0 - h)
        q = dens(A)
        w, al = greedy_alpha_omega(A)
        print(f"      {C:>7.3f} {m:>6} {1-h:>7.4f} {abs(1-2*q):>9.5f} "
              f"{matricial_sobre_m5(A):>14.3f} {kappa(A):>7.4f} {0.2372:>7.4f} "
              f"{str(w)+'/'+str(al):>12} {C*math.log2(m):>7.2f}")
print("      => si kappa << kappa* aca y |1-2q| ~ 0 en el rincon, hacen falta DOS hosts.")

# ---------------------------------------------------------------- (V-3)
print("\n[V-3] prob:M4 en G(m,1-h): Sum f_W^3 / m^2 crece?  (si crece, prob:M4 es FALSO)")
print(f"      {'C':>7} {'m':>6} {'E[f_W]':>9} {'eps^4':>9} {'Sum f^3/m^2':>13} "
      f"{'C(m,4)eps^12/m^2':>18}")
for C in (6.0, 8.0):
    for m in (256, 512, 1024):
        h = 2.0 ** (-2.0 / C)
        A = un_bloque(m, 1.0 - h)
        s, fbar = sum_f4_cubo(A)
        eps = abs(1 - 2 * (1 - h))
        print(f"      {C:>7.3f} {m:>6} {fbar:>9.4f} {eps**4:>9.4f} {s/m**2:>13.2f} "
              f"{math.comb(m,4)*eps**12/m**2:>18.2f}")

# ---------------------------------------------------------------- (V-4)
print("\n[V-4] LA VENTANA ENTRE LOS DOS UMBRALES: a eps = m^{-1/5} (adentro), que pasa?")
print("      ley: matricial/m^5 = 3 + 18eps^2 + 6m eps^6   |   D/m^5 = m^2 eps^12 + 3m eps^4")
print(f"      {'m':>6} {'m^-1/4':>8} {'eps=m^-1/5':>11} {'m^-1/6':>8} "
      f"{'matricial(ley)':>15} {'D/m^5 (ley)':>12} {'3m eps^4':>10}")
for m in (256, 512, 1024, 2048, 8192):
    eps = m ** -0.2
    mat = 3 + 18 * eps ** 2 + 6 * m * eps ** 6
    D = m ** 2 * eps ** 12 + 3 * m * eps ** 4
    print(f"      {m:>6} {m**-0.25:>8.4f} {eps:>11.4f} {m**-(1/6):>8.4f} "
          f"{mat:>15.2f} {D:>12.2f} {3*m*eps**4:>10.2f}")
print("      => si D/m^5 CRECE dentro de la ventana, la ventana no separa nada y")
print("         R1_b8_dos_umbrales_2026-08-22.md (mio, de esta sesion) esta MAL.")

# ---------------------------------------------------------------- (V-5)
print("\n[V-5] EL LEMA E1 en la ESTRELLA K_{1,m-1}:  (B^2)_uu <= m ?")
print(f"      {'m':>6} {'max (B^2)_uu':>14} {'m':>6} {'lambda':>9} {'max v(u)^2':>11} "
      f"{'m/lambda^2':>11} {'E1 vale?':>9}")
for m in (16, 64, 256):
    A = np.zeros((m, m), dtype=np.int8)
    A[0, 1:] = 1
    A[1:, 0] = 1
    d = A.sum(axis=1).astype(float)
    B = A.astype(float) - np.outer(d, d) / d.sum()
    B2 = B @ B
    ev, V = np.linalg.eigh(B)
    k = int(np.argmax(np.abs(ev)))
    lam = ev[k]
    mv = float((V[:, k] ** 2).max())
    print(f"      {m:>6} {float(np.diag(B2).max()):>14.1f} {m:>6} {lam:>9.2f} {mv:>11.4f} "
          f"{m/lam**2:>11.4f} {'SI' if mv <= m/lam**2 + 1e-9 else 'NO':>9}")
