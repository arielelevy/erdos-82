# WM1: el maximo de |w_bar| de L2.2-apretado, medido sobre host adversarial construido.
# 2026-08-15. Documento: DIC_B1B2_2026-08-15.md (la pasada de la ventana).
#
# CRITERIO PREFIJADO (WM1) — se corre PRIMERO sobre el caso probado (ventana del repo):
#   (i)  CONTROL SOBRE LA VERDAD: en gnp(1/2) sin estructura, w_bar de pares tipicos
#        debe estar en el ruido (|w_bar| = O(m^{-1/2})). Si falla, el medidor esta mal.
#   (ii) REFUTACION: si algun par casi-gemelo REAL (acuerdo >= 1-2e0) da
#        |w_bar| > 1 - 2e0, el enunciado de L2.2-apretado ("|<z_u,z_u'>|/n <= 1-2e0
#        para TODO par") es FALSO como esta escrito.
#   (iii) La formula LP propuesta debe ACOTAR lo medido:
#        wmax = max(r1*A11 + r0*A00) - 2e0,  r1 = (1-q-)/q-,  r0 = q+/(1-q+),
#        A11 <= q+, A00 <= 1-q-, A11 + A00 = 1 - 2e0.
# Si (ii) no dispara, el enunciado se sostiene y la alarma es mia.
import numpy as np, math

def build_host(m, qA, qB, e0, seed):
    """Host de dos bloques con deg(v)/m = f(v), mas un par gemelo adversarial:
    u adyacente a TODO A (grado bajo) y a NADA de B (grado alto) => los acuerdos-11
    caen en columnas de q chico (r1 grande) y los acuerdos-00 en q grande (r0 grande)."""
    rng = np.random.default_rng(seed)
    f = np.where(np.arange(m) < m // 2, qA, qB).astype(float)
    P = np.outer(f, f) / f.mean()
    P = np.clip(P, 0.0, 1.0)
    A = (rng.random((m, m)) < P).astype(np.int8)
    A = np.triu(A, 1); A = A + A.T
    u, v = 0, 1                      # u en A; se sobreescriben sus filas
    row = np.zeros(m, dtype=np.int8)
    row[: m // 2] = 1                # adyacente a todo A, a nada de B
    A[u, :] = row; A[:, u] = row
    row2 = row.copy()
    ndis = int(round(2 * e0 * m))
    flips = rng.choice(m, size=ndis, replace=False)
    row2[flips] = 1 - row2[flips]
    A[v, :] = row2; A[:, v] = row2
    for x in (u, v):
        A[x, x] = 0
    A[u, v] = row[v]; A[v, u] = A[u, v]
    return A, u, v

def wbar(A, u, v, m):
    """w_bar = <z_u, z_v>/n con z_w(x) = (1[x~w] - q_w)/sqrt(q_w(1-q_w)),
    q_w = deg(w)/m el centrado por COLUMNA (el del rebanado)."""
    deg = A.sum(axis=0).astype(float)
    q = np.clip(deg / m, 1e-6, 1 - 1e-6)
    s = np.sqrt(q * (1 - q))
    zu = (A[u].astype(float) - q) / s
    zv = (A[v].astype(float) - q) / s
    keep = np.ones(m, dtype=bool); keep[[u, v]] = False
    return float(np.dot(zu[keep], zv[keep]) / keep.sum()), q[keep].min(), q[keep].max()

def formula(qm, qp, e0):
    r1, r0 = (1 - qm) / qm, qp / (1 - qp)
    tot = 1 - 2 * e0
    if r0 >= r1:
        A00 = min(1 - qm, tot); A11 = tot - A00
    else:
        A11 = min(qp, tot); A00 = tot - A11
    return A11 * r1 + A00 * r0 - 2 * e0

m = 2048
print("== WM1(i) CONTROL sobre la verdad: gnp(1/2), pares tipicos ==")
rng = np.random.default_rng(7)
A0 = (rng.random((m, m)) < 0.5).astype(np.int8); A0 = np.triu(A0, 1); A0 = A0 + A0.T
peor = max(abs(wbar(A0, a, b, m)[0]) for a, b in [(0,1),(2,3),(4,5),(6,7),(8,9)])
print(f"   max |w_bar| tipico = {peor:.4f}   (ruido ~ 1/sqrt(m) = {1/math.sqrt(m):.4f})",
      "OK" if peor < 5 / math.sqrt(m) else "MEDIDOR MAL")

print("\n== WM1(ii)/(iii): par casi-gemelo adversarial ==")
print(" ventana        e0     w_bar medido   enunciado 1-2e0   formula LP   veredicto")
for (qA, qB) in [(0.46, 0.54), (0.50, 0.544)]:
    for e0 in [0.02, 0.03, 0.045, 0.06]:
        A, u, v = build_host(m, qA, qB, e0, 11)
        w, qmin, qmax = wbar(A, u, v, m)
        enun = 1 - 2 * e0
        f = formula(qA, qB, e0)
        viola = w > enun + 1e-3
        acota = w <= f + 0.02
        print(f" [{qA},{qB}]   {e0:.3f}   {w:+.4f}        {enun:.4f}"
              f"           {f:.4f}     "
              f"{'VIOLA el enunciado' if viola else 'ok'}"
              f"{'' if acota else '  /  FORMULA NO ACOTA'}")

print("\n== Consecuencia: umbral de e0 para que el APRETON sobreviva (wmax < 1) ==")
for (qA, qB) in [(0.46, 0.54), (0.50, 0.544)]:
    lo, hi = 0.0, 0.3
    for _ in range(60):
        mid = (lo + hi) / 2
        if formula(qA, qB, mid) < 1: hi = mid
        else: lo = mid
    print(f" ventana [{qA},{qB}]: apreton sobrevive sii e0 > {hi:.4f}")
# lo que delta* ya EXIGE de e0 (layercake 2(v): delta <= 2*gamma0 = c*kappa/2)
for delta, c in [(0.0356, 0.5356), (0.0202, 0.5202)]:
    kap = 4 * delta / c            # kappa_tilde = log2(1/(1-2e0))
    e0min = (1 - 2 ** (-kap)) / 2
    print(f" delta*={delta} (c={c}) EXIGE e0 >= {e0min:.4f}")
