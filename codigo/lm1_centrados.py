# LM1 bajo TRES centrados: resuelve la contradiccion entre dos fuentes internas.
# 2026-08-16. Documento: la resuelve el gate del manuscrito (hallazgo #10).
#
# LA CONTRADICCION:
#   F_recentrado §3 (FR1b): "la identidad chi2 por-par (L2.1 con q_uv) verificada exacta (1e-9)"
#   RAM_simplificacion §2:  "la anulacion exige q uniforme en u dentro de la poblacion
#                            sumada (puede depender de v) ... por-par SIN PARTICION es falso"
# Las dos no pueden ser ciertas a la vez para el MISMO objeto.
#
# LA IDENTIDAD (LM1): sum_{S subset L} T_S(f)^2 = sum_tau (sum_{u en celda tau} f(u))^2 / p_tau
# Su motor es la anulacion 1 + z_v(1)*z_v(0) = 0, que necesita que z_v(u) tome DOS valores
# (uno para adyacente, otro para no) — o sea q_v uniforme en u.
#
# CRITERIO PREFIJADO:
#   (a) centrado por COLUMNA (q_v): la identidad debe ser EXACTA (<= 1e-12).
#   (b) centrado por PARES (q_uv distinto para cada u): si el error es >> 1e-12, entonces
#       RAM_simplificacion tiene razon y FR1b verificó OTRA COSA.
#   (c) centrado por CLASES de modulacion (q_uv constante DENTRO de cada clase de u):
#       si vuelve a ser exacta, esa es la reconciliacion — y es lo que hay que escribir.
import numpy as np

def host_perfil_pares(m, seed, eta):
    rng = np.random.default_rng(seed)
    f = 0.5 + eta*(2*np.arange(m)/(m-1) - 1)
    P = np.clip(np.outer(f, f)/f.mean(), 0.02, 0.98)
    A = (rng.random((m, m)) < P).astype(float)
    A = np.triu(A, 1); A = A + A.T
    return A, P

def lm1_error(A, Q, L, f):
    """Q[u,v] = centrado usado para la columna v en el vertice u. Devuelve error relativo."""
    m = A.shape[0]
    mask = np.ones(m, bool); mask[L] = False
    idx = np.where(mask)[0]; n = len(idx)
    ell = len(L)
    Z = np.zeros((n, ell))
    for a, v in enumerate(L):
        q = np.clip(Q[idx, v], 1e-6, 1-1e-6)
        Z[:, a] = (A[idx, v] - q)/np.sqrt(q*(1-q))
    # lado izquierdo: sum_S T_S(f)^2
    izq = 0.0
    for S in range(1 << ell):
        pr = np.ones(n)
        for a in range(ell):
            if (S >> a) & 1: pr = pr * Z[:, a]
        izq += (f[idx] @ pr)**2
    # lado derecho: sum_tau (sum_celda f)^2 / p_tau   (p con la q de referencia por columna)
    code = np.zeros(n, dtype=int)
    for a, v in enumerate(L):
        code += (A[idx, v] > 0.5).astype(int) << a
    der = 0.0
    qref = np.array([np.clip(Q[idx, v].mean(), 1e-6, 1-1e-6) for v in L])
    for tau in range(1 << ell):
        sel = code == tau
        if not sel.any(): continue
        p = 1.0
        for a in range(ell):
            p *= qref[a] if ((tau >> a) & 1) else (1 - qref[a])
        der += (f[idx][sel].sum())**2 / p
    return abs(izq - der)/max(abs(der), 1e-300)

def main():
    print("LM1 bajo tres centrados — resolviendo la contradiccion FR1b vs RAM_simplificacion §2\n")
    print("  m    eta    (a) COLUMNA      (b) PARES        (c) CLASES(4)")
    for m in [256, 512]:
        for eta in [0.05, 0.15]:
            A, P = host_perfil_pares(m, 7, eta)
            L = [0, 1, 2, 3, 4, 5]
            f = np.ones(m)
            # (a) columna: q_v = densidad empirica de la columna v (uniforme en u)
            Qcol = np.tile(A.mean(axis=0), (m, 1))
            ea = lm1_error(A, Qcol, L, f)
            # (b) pares: q_uv = la P verdadera (distinta para cada u)
            eb = lm1_error(A, P, L, f)
            # (c) clases: q_uv constante dentro de cada clase de u (4 clases por grado)
            deg = A.sum(axis=1); cls = np.argsort(np.argsort(deg))*4//m
            Qcls = np.zeros_like(P)
            for c in range(4):
                sel = cls == c
                Qcls[sel, :] = P[sel, :].mean(axis=0)
            ec = lm1_error(A, Qcls, L, f)
            print(f"  {m:4d}  {eta:.2f}   {ea:.3e}     {eb:.3e}     {ec:.3e}")
    print()
    print("  (a) <= 1e-12  => la identidad vale con centrado por COLUMNA")
    print("  (b) >> 1e-12  => RAM_simplificacion tiene razon: por-par sin particion ROMPE")
    print("  (c) ?          => si vale, la reconciliacion es 'por clases de modulacion'")

main()
