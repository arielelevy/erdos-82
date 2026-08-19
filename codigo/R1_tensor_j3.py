"""j=3 ES UN TENSOR: la identidad M4(j=3)*m^2 = (1/m^5) sum_{ijk} T3(i,j,k)^4, verificada.

EL ALGEBRA (derivada). Con x_v(i) = (-1)^{A_iv} y t(v1..v4) = (1/m) sum_i prod_a x_{v_a}(i):
    sum_{v1..v4} t^3  =  (1/m^3) sum_{i,j,k} T3(i,j,k)^4      con  T3(i,j,k) = sum_v x_v(i)x_v(j)x_v(k)
y como Khat_3(wt) = t^3 + O(1/m):
    M4(j=3) * m^2  ~=  (1/m^5) sum_{i,j,k} T3(i,j,k)^4

GENERICO: T3 ~ N(0,m) para i,j,k distintos ⟹ E[T3^4] = 3m^2, por m^3 tripletas ⟹ 3m^5
⟹ M4*m^2 = 3, que es exactamente lo medido para gnp (3,002 a m=256).

★ Y LA COMPARACION QUE IMPORTA:
    j=2:  T2(i,j) = sum_v x_v(i)x_v(j)      es una MATRIZ ⟹ sum T2^4 = tr(X^4), y hay teoria
                                             espectral: tr(X^4) <= lambda^2 m^2, PROBADO en RAM
    j=3:  T3(i,j,k)                          es un TENSOR de orden 3 ⟹ no hay teoria espectral
⟹ el hueco j >= 3 es el salto MATRIZ -> TENSOR. Eso explica por que toda herramienta espectral
  se detiene en j=2, y dice que lo que falta es una cota de CUARTO MOMENTO para un 3-tensor
  (un promedio, no una norma: las normas de tensores son NP-duras, los momentos no).

Y hay una jerarquia dentro del propio tensor:
    sum_{ijk} T3(i,j,k)^2  =  m^3 * sum_{v,v'} rho(v,v')^3       ← TERCER momento de rho, calculable
    sum_{ijk} T3(i,j,k)^4  =  el abierto

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (T-1) LA IDENTIDAD: (1/m^5) sum T3^4 tiene que coincidir con el M4(j=3)*m^2 ya medido
       (gnp 3,002 · aks 3,041 · j3_m256_d11 68,126 · explotado 12,031 a m=256) dentro de un
       10 % (la diferencia es el O(1/m) de Khat_3 contra t^3). Si no coincide, la derivacion
       esta mal y no se lee nada mas.
 (T-2) CONTROL DE VERDAD: para gnp, (1/m^5) sum T3^4 ~ 3 y (1/m^3) sum T3^2 ~ 1.
 (T-3) LA JERARQUIA: sum T3^2 / m^3 debe igualar sum_{v,v'} rho^3 / 1 (identidad exacta).
 (T-4) DIENTES: los hosts adversariales j3_* tienen que inflar sum T3^4 y NO sum T3^2 — si
       inflaran los dos, el segundo momento ya los detectaria y j=3 no seria un abierto nuevo.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import sys
import time

import numpy as np


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.zeros((m, m), dtype=np.int8)
    for i in range(m):
        A[i] = np.frombuffer(ls[1 + i].encode(), dtype=np.uint8) == ord("1")
    return A


def gnp(m, seed):
    r = np.random.default_rng(seed)
    A = (r.random((m, m)) < 0.5)
    A = np.triu(A, 1)
    return (A | A.T).astype(np.int8)


def aks(m, seed):
    r = np.random.default_rng(seed)
    p = 0.25 + np.arange(m) / (2.0 * m)
    A = r.random((m, m)) < (p[:, None] + p[None, :]) / 2.0
    A = np.triu(A, 1)
    return (A | A.T).astype(np.int8)


def explotado(m, seed):
    r = np.random.default_rng(seed)
    h = m // 2
    B = r.random((h, h)) < 0.5
    B = np.triu(B, 1)
    B = (B | B.T)
    A = np.kron(B, np.ones((2, 2), dtype=bool))
    np.fill_diagonal(A, False)
    return A.astype(np.int8)


def analizar(A, m):
    x = (1.0 - 2.0 * A).astype(np.float32)          # x[v,i] = (-1)^{A_iv};  A simetrica
    T3 = np.einsum("vi,vj,vk->ijk", x, x, x, optimize=True)
    s2 = float((T3.astype(np.float64) ** 2).sum())
    s4 = float((T3.astype(np.float64) ** 4).sum())
    # (T-3) identidad: sum T3^2 = m^3 * mean_{v,v'} rho^3  con rho = <x_v, x_v'>/m
    G = (x @ x.T) / m
    rho3 = float((G.astype(np.float64) ** 3).sum())
    return dict(m=m, sT2=s2, sT2_m3=s2 / m ** 3, sT4=s4, sT4_m5=s4 / m ** 5,
                rho3=rho3, ident_T2=s2 / (m ** 3 * rho3) if rho3 else float("nan"))


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "tensor_j3.json"
    casos = [("gnp", 128, lambda: gnp(128, 82)), ("gnp", 256, lambda: gnp(256, 82)),
             ("aks", 256, lambda: aks(256, 82)),
             ("explotado", 256, lambda: explotado(256, 82)),
             ("j3_m128_d9", 128, lambda: leer("j3_m128_d9.txt")),
             ("j3_m256_d11", 256, lambda: leer("j3_m256_d11.txt")),
             ("B_adv_m256", 256, lambda: leer("rec2_256_clase.txt"))]
    esperado = {("gnp", 128): 3.004, ("gnp", 256): 3.002, ("aks", 256): 3.041,
                ("explotado", 256): 12.031, ("j3_m128_d9", 128): 65.862,
                ("j3_m256_d11", 256): 68.126, ("B_adv_m256", 256): 6.977}
    res = []
    print(f"{'host':>13} {'m':>5} {'sT3^2/m^3':>10} {'sT3^4/m^5':>11} "
          f"{'M4*m^2 medido':>13} {'razon':>7} {'ident T2':>9}")
    for (nb, m, f) in casos:
        t0 = time.time()
        r = analizar(f(), m)
        e = esperado.get((nb, m), float("nan"))
        r.update(host=nb, M4m2_medido=e, razon=r["sT4_m5"] / e if e == e else float("nan"),
                 seg=time.time() - t0)
        res.append(r)
        print(f"{nb:>13} {m:>5} {r['sT2_m3']:>10.4f} {r['sT4_m5']:>11.4f} {e:>13.3f} "
              f"{r['razon']:>7.4f} {r['ident_T2']:>9.6f}   ({r['seg']:.0f}s)")
        with open(salida, "w") as fh:
            json.dump(res, fh, indent=1)
        sys.stdout.flush()
    print("\n(T-1) razon ~ 1 (dentro de 10 %) ⟹ la identidad del tensor vale")
    print("(T-2) gnp: sT3^4/m^5 ~ 3 y sT3^2/m^3 ~ 1")
    print("(T-3) ident T2 = sT3^2/(m^3 * sum rho^3) tiene que ser 1 EXACTO")
    print("(T-4) los j3_* deben inflar sT3^4 y NO sT3^2")


if __name__ == "__main__":
    main()
