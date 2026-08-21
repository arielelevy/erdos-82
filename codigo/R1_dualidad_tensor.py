"""DUALIDAD DE MOMENTOS del tensor: sum T_j^p = sum T_p^j, y el aislamiento de (M4-j3).

EL ALGEBRA (derivada hoy, 3 lineas). Con x simetrica +-1 (x_{iv} = (-1)^{A_iv}, diagonal +1)
y T_j(i_1..i_j) = sum_v prod_a x_{i_a v}:

  LEMA D (dualidad, exacta):   sum_{i vec en [m]^j} T_j^p  =  sum_{v vec en [m]^p} T_p^j
     (expandir: ambos lados son sum_{i vec, v vec} prod_{a,t} x_{i_a v_t}, que factoriza
      en las dos direcciones). El caso (3,2) es la identidad ya verificada del repo
      (sum T3^2 = m^3 sum rho^3). El caso (3,4) es NUEVO:
          sum T3^4  =  sum_{v1..v4} T4(v1..v4)^3
      el CUARTO momento del 3-tensor ES el TERCER momento del 4-tensor.

  LEMA C (descomposicion por coincidencias, exacta; x^2 = 1 colapsa pares repetidos):
      sum T3^4 = (3m-2)m^4 + (6m-8)(sum T3^2 - m^4) + D
      con  D = sum_{v1..v4 DISTINTOS} T4^3 = 24 sum_{W: |W|=4} (m f_W)^3
      y f_W = 1 - 2 wt(xor_{i in W} r_i)/m  (la familia F2 del repo, nivel j=4).
      ⟹ TODO salvo D es maquinaria j=2: |sum T3^2 - m^4| = m^3|sum' rho^3| <= m^3 sigma_max^2
      ⟹ (M4-j3)  <==  D = O(m^5 polylog)  <=>  sum_{|W|=4} f_W^3 = O(m^2 polylog)  [CON SIGNO]
        (el 2o <=> es identidad exacta por el Lema C; el 1o es solo <== -- gate B8, y la
         razon son dos umbrales de densidad distintos: m^{-1/4} contra m^{-1/6})

  LEMA S (Schur nivel 2): H = matriz m x m(m-1) de columnas x_v o x_w (Hadamard, v != w)
      ⟹ H H^T = T2 o T2 - m J  ⟹  sigma_max(H)^2 <= m^2 lambda_max(R o R) <= m sigma_max(M)^2
      (Schur: lambda_max(R o R) <= lambda_max(R) max R_ii, R = M^2/m PSD diag 1)
      ⟹ la B_spec del nivel 2 sale GRATIS de la del nivel 1.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (U-1) DUALIDAD exacta (int64): a m=64, sum T3^4 == sum_{v vec} T4^3, error CERO, 3 hosts.
 (U-2) DESCOMPOSICION exacta: a m=64 y m=128, el D residual de la formula == 24 sum_{i<j<k<l} T4^3
       computado directo, error CERO.
 (U-3) CONTROL gnp: |D|/m^5 <= 0,5 a m = 128 y 256 (generico: momento impar, ~0).
 (U-4) DIENTES: en j3_m128_d9 y j3_m256_d11 la inflacion vive en D:
       D/m^5 >= 0,9 * (sumT3^4/m^5 - 3).
 (U-5) explotado (gemelos): PREDICHO ANTES: parte matricial 8,97 y D/m^5 en [2,5, 3,5]
       (el 2o momento "lo ve" porque su masa es matricial; criterio: matricial en [8,5, 9,5]).
 (U-6) LEMA S: lambda_max(HH^T) <= m sigma_max(M)^2 en todos (teorema: el chequeo caza bugs).
 (U-7) SIGNO: reportar sum f^3 vs sum |f|^3 (cuanta cancelacion hay de verdad, por host).
─────────────────────────────────────────────────────────────────────────────────
"""
import json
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


def dos_com(m, seed):
    """el contraejemplo del 19/08: mitad con densidad interna 3/4, el resto 1/2."""
    r = np.random.default_rng(seed)
    h = m // 2
    P = np.full((m, m), 0.5)
    P[:h, :h] = 0.75
    A = r.random((m, m)) < P
    A = np.triu(A, 1)
    return (A | A.T).astype(np.int8)


def tensor_T3(x):
    """T3 exacto: einsum en float32 es exacto (enteros <= m < 2^24), cast a int64."""
    T3 = np.einsum("vi,vj,vk->ijk", x, x, x, optimize=True)
    return np.rint(T3).astype(np.int64)


def analizar(A, m, con_dualidad_bruta=False):
    x32 = (1.0 - 2.0 * A).astype(np.float32)     # x[v,i], simetrica, diagonal +1
    T3 = tensor_T3(x32)
    sT2 = int((T3.astype(object) ** 2).sum()) if m <= 64 else int((T3 ** 2).sum())
    sT4 = int((T3 ** 4).sum())                    # <= m^7 = 2^56 a m=256: entra en int64
    # espectro nivel 1 y nivel 2
    M = x32.astype(np.float64)
    sigma2 = float(np.linalg.eigvalsh(M)[[0, -1]].__abs__().max() ** 2)   # sigma_max(M)^2
    T2 = M @ M.T                                   # = m * R
    HHt = T2 * T2 - m                              # T2 o T2 - m J  (LEMA S)
    lam_HHt = float(np.linalg.eigvalsh(HHt)[-1])
    # descomposicion (LEMA C): D por residuo
    D = sT4 - (3 * m - 2) * m ** 4 - (6 * m - 8) * (sT2 - m ** 4)
    out = dict(m=m, sT2=sT2, sT4=sT4, sT4_m5=sT4 / m ** 5,
               matricial_m5=(sT4 - D) / m ** 5, D_m5=D / m ** 5,
               sigma2=sigma2, lamHHt=lam_HHt, schur_ok=bool(lam_HHt <= m * sigma2 * (1 + 1e-9)),
               schur_cociente=lam_HHt / (m * sigma2))
    if con_dualidad_bruta:
        # (U-1) dualidad bruta: sum_{v vec} T4^3 materializando T4 (solo m chico)
        T4 = np.einsum("vi,vj,vk,vl->ijkl", x32, x32, x32, x32, optimize=True)
        T4 = np.rint(T4).astype(np.int64)
        out["dual_bruta"] = int((T4 ** 3).sum())
        out["dualidad_error"] = out["dual_bruta"] - sT4
    return out


def D_directo_y_signo(A, m):
    """D = 24 sum_{i<j<k<l} T4^3 directo (loop sobre pares), y sum f^3 vs sum |f|^3."""
    x = (1.0 - 2.0 * A).astype(np.float32)
    s3 = 0.0
    s3abs = 0.0
    for i in range(m):
        for j in range(i + 1, m):
            q = x[i] * x[j]                        # (m,) sobre t
            Mkl = (x * q) @ x.T                    # (m,m): T4(i,j,k,l)
            sub = Mkl[i + 1:, i + 1:]              # k,l > i; excluir j y k>=l despues
            k_idx, l_idx = np.triu_indices(m - i - 1, k=1)
            vals = sub[k_idx, l_idx]
            keep = (k_idx + i + 1 != j) & (l_idx + i + 1 != j) & (k_idx + i + 1 > j)
            v = vals[keep].astype(np.float64)
            s3 += float((v ** 3).sum())
            s3abs += float((np.abs(v) ** 3).sum())
    return 24.0 * s3, s3, s3abs                    # D, sum_{W} (m f)^3, sum |.|^3


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "dualidad_tensor.json"
    res = []

    print("── (U-1)(U-2) exactitud a m chico ──")
    for nb, m, f in [("gnp", 64, lambda: gnp(64, 82)), ("aks", 64, lambda: aks(64, 82)),
                     ("explotado", 64, lambda: explotado(64, 82))]:
        A = f()
        r = analizar(A, m, con_dualidad_bruta=True)
        Ddir, s3, s3abs = D_directo_y_signo(A, m)
        r.update(host=nb, D_directo=Ddir, D_residuo_menos_directo=r["D_m5"] * m ** 5 - Ddir,
                 sf3=s3, sf3_abs=s3abs)
        res.append(r)
        print(f"{nb:>10} m={m}  dualidad_err={r['dualidad_error']}  "
              f"D_resid-D_directo={r['D_residuo_menos_directo']:.1f}  "
              f"(U-1 y U-2: los dos tienen que ser 0)")

    print("\n── la tabla principal ──")
    print(f"{'host':>13} {'m':>4} {'sT4/m^5':>9} {'matricial':>10} {'D/m^5':>9} "
          f"{'sf^3':>12} {'s|f|^3':>12} {'schur':>7} {'coc':>6}")
    casos = [("gnp", 128, lambda: gnp(128, 82)), ("gnp", 256, lambda: gnp(256, 82)),
             ("aks", 256, lambda: aks(256, 82)),
             ("explotado", 256, lambda: explotado(256, 82)),
             ("2com", 256, lambda: dos_com(256, 82)),
             ("j3_m128_d9", 128, lambda: leer("j3_m128_d9.txt")),
             ("j3_m256_d11", 256, lambda: leer("j3_m256_d11.txt")),
             ("B_adv_m128", 128, lambda: leer("B_adv_m128_clase.txt")),
             ("B_adv_m256", 256, lambda: leer("B_adv_m256_clase.txt")),
             ("advb_p5000", 256, lambda: leer("advb_j3_m256_piso5000.txt"))]
    for nb, m, f in casos:
        t0 = time.time()
        A = f()
        r = analizar(A, m)
        if m <= 128:
            Ddir, s3, s3abs = D_directo_y_signo(A, m)
            r.update(D_directo=Ddir, sf3=s3, sf3_abs=s3abs,
                     check_dir=abs(r["D_m5"] * m ** 5 - Ddir))
        else:
            _, s3, s3abs = 0, r["D_m5"] * m ** 5 / 24.0, float("nan")
            r.update(sf3=s3, sf3_abs=s3abs)
        r.update(host=nb, seg=time.time() - t0)
        res.append(r)
        print(f"{nb:>13} {m:>4} {r['sT4_m5']:>9.3f} {r['matricial_m5']:>10.3f} "
              f"{r['D_m5']:>9.3f} {r['sf3']:>12.3e} {r['sf3_abs']:>12.3e} "
              f"{str(r['schur_ok']):>7} {r['schur_cociente']:>6.3f}  ({r['seg']:.0f}s)")
        with open(salida, "w") as fh:
            json.dump(res, fh, indent=1, default=float)
        sys.stdout.flush()

    print("\n(U-3) gnp: |D|/m^5 <= 0,5 · (U-4) j3_*: D/m^5 >= 0,9(total-3) · "
          "(U-5) explotado: matricial en [8,5, 9,5] · (U-6) schur True en todos")


if __name__ == "__main__":
    main()
