"""AUDITORIA ESCEPTICA de B8: el «⟺» entre (M4-j3) y el blanco Sum_{|W|=4} f_W^3.

OBJETOS (todos exactos, enteros):
  x[i,v] = (-1)^{A_iv},  A_ii = 0  ⟹  x[i,i] = +1
  m*f_W  = sum_v prod_{i in W} x[i,v]   (= m - 2*wt(xor de filas), la familia F2)
  T3(i,j,k) = sum_v x_iv x_jv x_kv     (ordenado, todas las m^3 tripletas)

  S4  = sum_{i,j,k in [m]^3} T3^4              <- el objeto de la cadena de B8 / Lema C
  S2  = sum_{i,j,k} T3^2
  M4  = promedio de f_W^4 sobre 3-CONJUNTOS    <- el objeto del Markov de casi-gemelos j=3
                                                  (R1_momentos_j.py: itertools.combinations)
  DEG = (3m-2) * sum_v (m*c_v)^4  con c_v = 1-2deg_v/m   <- tripletas DEGENERADAS (i=j)
        [derivado: T3(i,i,k) = sum_v x_kv = m*c_k, y hay 3(m-1)+1 patrones por k]
  D   = S4 - (3m-2)m^4 - (6m-8)(S2 - m^4)      <- Lema C, = 24*m^3*Sum_{|W|=4} f_W^3

IDENTIDADES A VERIFICAR (exactas):
  (I1) S4 = 6*sum_{|W|=3}(m f_W)^4 + DEG          [particion de tripletas]
  (I2) S4/m^5 = m^2*M4*(C(m,3)*6/m^3) + DEG/m^5   [de donde sale la brecha]
  (I3) D/(24 m^3) = Sum_{|W|=4} f_W^3   (fuerza bruta a m<=128)

LEYES PREDICHAS (densidad p, eps = 1-2p):
  m^2*M4      ~= 3 + 6*eps^6*m          (solo el termino distinto)
  Sum f^3     ~= (eps^4/8)*m^3          (3*mu*sigma^2 con mu=eps^4, sigma^2=1/m)
  DEG/m^5     ~= 3*eps^4*m              (= el termino que S4 tiene y m^2*M4 NO)
"""
import itertools
import json
import math
import sys
import time

import numpy as np


# ---------------------------------------------------------------- hosts
def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.zeros((m, m), dtype=np.int8)
    for i in range(m):
        A[i] = np.frombuffer(ls[1 + i].encode(), dtype=np.uint8) == ord("1")
    return A


def gnp_p(m, seed, p=0.5):
    r = np.random.default_rng(seed)
    A = (r.random((m, m)) < p)
    A = np.triu(A, 1)
    return (A | A.T).astype(np.int8)


def aks(m, seed):
    r = np.random.default_rng(seed)
    p = 0.25 + np.arange(m) / (2.0 * m)
    A = r.random((m, m)) < (p[:, None] + p[None, :]) / 2.0
    A = np.triu(A, 1)
    return (A | A.T).astype(np.int8)


# ---------------------------------------------------------------- nucleo
def momentos(A):
    """S2, S4 (ordenadas), suma sobre 3-CONJUNTOS, DEG, D, Sum_{|W|=4}f^3.  Exacto."""
    m = A.shape[0]
    assert (A == A.T).all() and np.diag(A).sum() == 0
    x = (1 - 2 * A.astype(np.int32)).astype(np.float32)   # +-1, x[i,i]=+1
    S2 = 0
    S4 = 0
    for i in range(m):
        y = x * x[i][None, :]                # y[j,v] = x_jv * x_iv
        P = y @ x.T                          # P[j,k] = T3(i,j,k), exacto en float32 (|.|<=m)
        Pi = np.rint(P).astype(np.int64)
        assert np.abs(P - Pi).max() == 0.0
        S2 += int((Pi * Pi).sum(dtype=np.int64))
        S4 += int(((Pi * Pi) ** 2).sum(dtype=np.int64))
    # tripletas degeneradas: T3(i,i,k) = m*c_k
    mc = (m - 2 * A.sum(axis=1)).astype(np.int64)          # m*c_k = m - 2 deg_k
    DEG = int((3 * m - 2) * int((mc ** 4).sum(dtype=object)))
    conj3 = (S4 - DEG) // 6                                # sum_{|W|=3} (m f_W)^4
    assert (S4 - DEG) % 6 == 0
    C3 = math.comb(m, 3)
    M4m2 = conj3 / (m ** 2 * C3)                           # m^2 * M4  (3-conjuntos)
    D = S4 - (3 * m - 2) * m ** 4 - (6 * m - 8) * (S2 - m ** 4)
    sumf3 = D / (24.0 * m ** 3)                            # Sum_{|W|=4} f_W^3
    matricial = (3 * m - 2) * m ** 4 + (6 * m - 8) * (S2 - m ** 4)
    eps = float(mc.sum()) / (m * m)                        # 1-2p promedio
    return dict(m=m, S2_m3=S2 / m ** 3, S4_m5=S4 / m ** 5, M4m2=M4m2,
                DEG_m5=DEG / m ** 5, D_m5=D / m ** 5,
                matricial_m5=matricial / m ** 5,
                sumf3_m2=sumf3 / m ** 2, sumf3_m3=sumf3 / m ** 3,
                eps=eps, sumc4_m=float((mc ** 4).sum()) / m ** 5)


def bruta_f3_f4(A):
    """Sum_{|W|=4} f_W^3 por fuerza bruta (para validar la ruta por D). m<=128."""
    m = A.shape[0]
    filas = [int("".join("1" if b else "0" for b in A[i]), 2) for i in range(m)]
    s = 0.0
    for W in itertools.combinations(range(m), 4):
        z = 0
        for i in W:
            z ^= filas[i]
        f = 1.0 - 2.0 * bin(z).count("1") / m
        s += f ** 3
    return s


def bruta_M4(A):
    """m^2 * M4 sobre 3-conjuntos, fuerza bruta (validacion cruzada)."""
    m = A.shape[0]
    filas = [int("".join("1" if b else "0" for b in A[i]), 2) for i in range(m)]
    s = 0.0
    n = 0
    for W in itertools.combinations(range(m), 3):
        z = filas[W[0]] ^ filas[W[1]] ^ filas[W[2]]
        f = 1.0 - 2.0 * bin(z).count("1") / m
        s += f ** 4
        n += 1
    return s / n * m * m


def main():
    casos = []
    for m in (128, 256, 512):
        casos.append((f"gnp_p50", m, lambda m=m: gnp_p(m, 82, 0.5)))
        casos.append((f"gnp_p45", m, lambda m=m: gnp_p(m, 82, 0.45)))
        casos.append((f"aks", m, lambda m=m: aks(m, 82)))
    # familia asintotica: eps = m^{-1/5}  (dentro de la ventana m^{-1/4} < eps < m^{-1/6})
    for m in (128, 256, 512, 1024):
        casos.append((f"gnp_eps_m15", m,
                      lambda m=m: gnp_p(m, 82, (1 - m ** (-0.2)) / 2)))
    res = []
    hdr = (f"{'host':>12} {'m':>5} {'eps':>8} {'S4/m^5':>9} {'m^2*M4':>9} "
           f"{'DEG/m^5':>9} {'D/m^5':>9} {'matr/m^5':>9} {'Sf3/m^2':>9} {'Sf3/m^3':>10}")
    print(hdr)
    for (nb, m, f) in casos:
        t0 = time.time()
        A = f()
        r = momentos(A)
        r["host"] = nb
        r["seg"] = time.time() - t0
        res.append(r)
        print(f"{nb:>12} {m:>5} {r['eps']:>8.4f} {r['S4_m5']:>9.4f} {r['M4m2']:>9.4f} "
              f"{r['DEG_m5']:>9.4f} {r['D_m5']:>9.4f} {r['matricial_m5']:>9.4f} "
              f"{r['sumf3_m2']:>9.4f} {r['sumf3_m3']:>10.3e}   ({r['seg']:.0f}s)")
        sys.stdout.flush()
        with open("audit_b8.json", "w") as fh:
            json.dump(res, fh, indent=1)
    print("\n-- validaciones exactas (m=64) --")
    for nb, A in (("gnp_p50", gnp_p(64, 7, 0.5)), ("gnp_p45", gnp_p(64, 7, 0.45)),
                  ("aks", aks(64, 7))):
        r = momentos(A)
        b3 = bruta_f3_f4(A)
        b4 = bruta_M4(A)
        print(f"{nb:>10} m=64  Sf3: ruta-D {r['sumf3_m2'] * 64 ** 2:>14.6f}  bruta {b3:>14.6f}"
              f"  |dif| {abs(b3 - r['sumf3_m2'] * 64 ** 2):.2e}")
        print(f"{nb:>10}       m^2M4: nucleo {r['M4m2']:.9f}  bruta {b4:.9f}"
              f"  |dif| {abs(b4 - r['M4m2']):.2e}")


if __name__ == "__main__":
    main()
