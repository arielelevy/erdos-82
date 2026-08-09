"""Cierre del residuo de C1 por RESTRICCION A BLOQUE (el ultimo asterisco de (RAM)).

Residuo (C1_energia_TD seccion 5): masa Theta(1) de pares a escala constante t < 0.134.
Por el Lema C1-E eso fuerza mu_max(S) = Theta(m) con S = 2A-J, y por tr(SS^T) = m^2
hay a lo sumo O(1) direcciones a esa escala: el host tiene estructura de bloques a
escala graphon.

TESIS A TESTEAR: particionar por el patron de signos de los R autovectores grandes y
restringirse al bloque mas grande devuelve un host con B_spec = O(1) (la rama principal),
perdiendo solo O(1) aditivo en log2 del orden. Como F es monotona bajo inducidos,
F(H) >= F(H[W]) >= (1/2+delta)(log2 m - O(1)): el -O(1) del enunciado lo absorbe.
Si ademas hace falta iterar, la profundidad esta acotada por R = O(1).

CRITERIO FIJADO ANTES DE MEDIR (2026-08-09):
  B1  tras <= 3 restricciones, B_spec(W) <= 2.0   (linea de base G(m,1/2) = 1.00)
  B2  |W| >= m / 12                                (perdida <= log2(12) = 3.6 aditivo)
  B3  control: en G(m,1/2) la primera restriccion NO debe hacer falta (B_spec ya <= 2)
      y si se aplica igual, no debe degradar |W| por debajo de m/4 (no hay bloques).
Si B1+B2+B3 cumplen: el residuo cierra por restriccion y (RAM) queda sin asteriscos
salvo bookkeeping declarado.
"""
import numpy as np

rng = np.random.default_rng(82)


def G(m, p=0.5):
    U = rng.random((m, m)) < p
    A = np.triu(U, 1)
    return (A + A.T).astype(int)


def union_cliques(m, k):
    A = np.zeros((m, m), int)
    b = m // k
    for i in range(k):
        A[i*b:(i+1)*b, i*b:(i+1)*b] = 1
    np.fill_diagonal(A, 0)
    return A


def blowup(base_m, g, p=0.5):
    A = np.kron(G(base_m, p), np.ones((g, g), int))
    np.fill_diagonal(A, 0)
    return A


def bipartito_sesgado(m, beta):
    """Dos mitades con densidad 1/2+beta dentro y 1/2-beta entre: bloque puro."""
    A = np.zeros((m, m), int)
    h = m // 2
    for i in range(m):
        for j in range(i+1, m):
            p = 0.5 + beta if (i < h) == (j < h) else 0.5 - beta
            if rng.random() < p:
                A[i, j] = A[j, i] = 1
    return A


def bspec(A):
    """B_spec = ||A - p*11^T||_op^2 / m  (el parametro unificado, molienda seccion 2)."""
    m = len(A)
    p = A.sum() / (m*(m-1)) if m > 1 else 0.0
    B = A.astype(float) - p
    np.fill_diagonal(B, 0.0)
    s = np.linalg.svd(B, compute_uv=False)
    return s[0]**2 / m, p


def direcciones_grandes(A, gamma=0.25):
    """Autovalores de S = 2A-J con |mu| >= gamma*m; devuelve sus autovectores."""
    m = len(A)
    S = (2*A - 1).astype(float)
    np.fill_diagonal(S, 0.0)
    w, V = np.linalg.eigh(S)
    idx = [i for i in range(m) if abs(w[i]) >= gamma*m]
    idx.sort(key=lambda i: -abs(w[i]))
    return [(w[i], V[:, i]) for i in idx[:4]], w


def restringir(A, gamma=0.25):
    """Una restriccion: parte por signos de los autovectores grandes, toma el mayor."""
    dirs, _ = direcciones_grandes(A, gamma)
    if not dirs:
        return None, 0
    m = len(A)
    firma = np.zeros(m, dtype=int)
    for k, (_, v) in enumerate(dirs):
        firma |= (v > 0).astype(int) << k
    partes = [np.where(firma == s)[0] for s in set(firma.tolist())]
    W = max(partes, key=len)
    return A[np.ix_(W, W)], len(dirs)


def correr(nombre, A, esperado_bloques):
    m0 = len(A)
    b, p = bspec(A)
    print(f"{nombre:24s} m={m0:4d} p={p:.3f} B_spec={b:8.2f}", end="")
    pasos, m_act = 0, m0
    Aw = A
    while b > 2.0 and pasos < 3:
        res, nd = restringir(Aw)
        if res is None or len(res) < 8:
            break
        Aw = res
        pasos += 1
        b, p = bspec(Aw)
        m_act = len(Aw)
        print(f"  -> [{pasos}] m={m_act:4d} p={p:.3f} B={b:6.2f}", end="")
    frac = m_act / m0
    ok1 = "OK" if b <= 2.0 else "FALLA"
    ok2 = "OK" if frac >= 1/12 else "FALLA"
    print(f"   | B1={ok1} B2={ok2} (|W|/m={frac:.3f}, {pasos} pasos, "
          f"perdida={np.log2(1/frac):.1f} bits)")
    return b, frac, pasos


print("== B1/B2: restriccion a bloque sobre hosts con estructura ==")
correr("union-5-cliques m=200", union_cliques(200, 5), 5)
correr("union-3-cliques m=210", union_cliques(210, 3), 3)
correr("blowup-gemelos 20x10", blowup(20, 10), 20)
correr("blowup-gemelos 10x20", blowup(10, 20), 10)
correr("bipartito beta=0.25", bipartito_sesgado(200, 0.25), 2)
correr("bipartito beta=0.15", bipartito_sesgado(200, 0.15), 2)
print("\n== B3: control, hosts sin bloques ==")
correr("G(200,1/2)", G(200, .5), 1)
correr("G(200,0.3)", G(200, .3), 1)
correr("G(400,1/2)", G(400, .5), 1)
