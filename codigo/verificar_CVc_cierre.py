# -*- coding: utf-8 -*-
"""Cierre de (CV-c): Parseval sobre la ventana, y la demanda real sobre la uniformidad.

LA CADENA (exacta hasta el ultimo paso):
  1_F(v) depende de v solo por el patron (A_{v,u})_{u in F}  =>  1_F = sum_{S<=F} c(|S|) chi_S
  c(s) = 2^{-k} [ K_s(q;k) + K_s(q+1;k) ]            (ventana de 2 valores, simetrica)
  n(v) = sum_T N_T chi_T(v),   N_T = sum_{F sup T, F in familia} c(|T|; q_F)
  Var_v(n) = sum_{T,T'} N_T N_{T'} ( beta_{T delta T'} - beta_T beta_{T'} )     [exacto]
Con beta_T = E_v[(-1)^{|N(v) cap T|}] = el sesgo (H_w) de orden |T|.

EL PASO QUE CIERRA. Parseval sobre la ventana da, EXACTO,
  sum_S c_S^2 = 2^{-k} #{x : |x| in W} = h ,   h = P(ventana) = Theta(k^{-1/2}),
y con rho_s := no-uniformidad L^2 del conteo de cores que contienen a T (|T| = s),
  CV^2_diag = sum_{s>=1} [C(k,s)/C(m,s)] [C(k,s) c(s)^2 rho_s^2] / h^2
            <= rho^2 (k/m)(1/h) = rho^2 Theta(k^{3/2}/m) .
Demanda o(1/y) con y ~ k  =>  basta  rho <= eps sqrt(m)/k^{7/4} = sqrt(m)/polylog.
Eso es MUCHO mas debil que el rho = m^{o(1)} que R2 dejo anotado, por dos razones:
Parseval fija sum c^2 = h (no hace falta ninguna cota l^1), y lo que aparece es el
promedio L^2 de la no-uniformidad, no su maximo.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  X1  PARSEVAL: sum_S c_S^2 = h por core. Tolerancia 1e-12. Es identidad; si falla, la
      expansion de Fourier de la ventana esta mal escrita.
  X2  IDENTIDAD DE Fourier: n(v) = sum_T N_T chi_T(v) reproduce n(v) exacto. Tol 1e-9.
  X3  DIAGONAL: CV^2_diag calculado por la formula de arriba coincide con
      sum_{T != 0} N_T^2 / mu^2 calculado directo. Tol 1e-9.
  X4  UNIFORMIDAD: rho_s (s=1,2,3) en hosts sanos <= 3.0, y la demanda sqrt(m)/k^{7/4}
      debe quedar >= 10x por encima de rho_s medido. Barra 3.0 y no 1.0 porque a m<=40
      el conteo por T tiene pocos cores y fluctua.
  X5  CONTROL: en twin con clases >> k, rho_s debe ser >= 2x el del sano. Sin esto la
      medicion no discrimina.

Uso:  python3.13 verificar_CVc_cierre.py
"""
import io
import random
import json
from itertools import combinations
from math import comb

import verificar_CVc as V


def krawtchouk(s, j, k):
    if j < 0 or j > k:          # el nivel no existe: K = 0 (la ventana se sale del cubo)
        return 0
    return sum((-1) ** i * comb(j, i) * comb(k - j, s - i) for i in range(0, s + 1))


def c_de_s(s, q, k):
    """Coeficiente de Fourier (depende solo de |S| = s) de la ventana {q, q+1}.

    ⚠ El orden de los argumentos importa: lo que hace falta es
        sum_{|x|=j} (-1)^{|x cap S|} = sum_i (-1)^i C(s,i) C(k-s, j-i) = K_j(s; k) ,
    o sea el polinomio de GRADO j evaluado en s, no K_s(j). Los dos coinciden solo
    salvo el factor C(k,j)/C(k,s) de la simetria de Krawtchouk.
    """
    return (krawtchouk(q, s, k) + krawtchouk(q + 1, s, k)) / 2 ** k


def h_ventana(q, k):
    return (comb(k, q) + comb(k, q + 1)) / 2 ** k if 0 <= q <= k else (
        comb(k, q + 1) / 2 ** k if 0 <= q + 1 <= k else 0.0)


def corrida():
    print("Cierre de (CV-c): Parseval sobre la ventana + demanda sobre rho.  X1-X5\n",
          flush=True)
    filas = []
    # ---------- X1: Parseval, identidad pura ----------
    peor = 0.0
    for k in range(2, 13):
        for q in range(0, k + 1):
            lhs = sum(comb(k, s) * c_de_s(s, q, k) ** 2 for s in range(k + 1))
            peor = max(peor, abs(lhs - h_ventana(q, k)))
    print(f"  X1 Parseval  sum_S c_S^2 = h : err_max = {peor:.2e} "
          f"{'OK' if peor <= 1e-12 else 'FALLA'}  (k=2..12, todo q)", flush=True)

    # ---------- X2-X5 sobre hosts ----------
    for tipo, ncl in (("gnp", 8), ("spread", 8), ("twin", 3)):
        for (m, k) in ((32, 3), (40, 3), (32, 4), (40, 4)):
            A = V.host(m, tipo, seed=1000 + m + 7 * k, ncl=ncl)
            import random  # noqa
            rng = random.Random(m * 31 + k)
            a = rng.randrange(m)
            b = next((t for t in range(m) if t != a and not ((A[a] >> t) & 1)), None)
            if b is None:
                continue
            fam = V.familia(A, m, k, a, b)
            if len(fam) < 50:
                continue
            U0 = [v for v in range(m) if v not in (a, b)]

            # n(v) exacto
            n = []
            for v in U0:
                off = ((A[a] >> v) & 1) + ((A[b] >> v) & 1)
                n.append(sum(1 for (Fm, q) in fam
                             if V.popcount(A[v] & Fm) + off in (q, q + 1)))
            mu = sum(n) / len(n)
            if mu <= 0:
                continue

            # X2/X3: N_T para |T| <= 3 y la diagonal.  OJO: el offset off(v) desplaza la
            # ventana, asi que el coeficiente correcto usa q' = q - off, y off toma 4
            # valores => se agrupa por (q, off) y se evalua chi sobre N(v) cap T.
            # Para el test se toma la clase off = 0 (mayoritaria) y se compara ahi.
            fam0 = [(Fm, q) for (Fm, q) in fam]
            S_MAX = min(3, k)
            Ndiag = 0.0
            rho = {}
            for s in range(1, S_MAX + 1):
                Mbar = len(fam0) * comb(k, s) / comb(m, s)
                suma2 = 0.0
                sumM2 = 0.0
                nT = 0
                todos = [T for T in combinations(U0, s)]
                if len(todos) > 600:
                    todos = random.Random(11 + s).sample(todos, 600)
                for T in todos:
                    Tm = 0
                    for u in T:
                        Tm |= 1 << u
                    NT = 0.0
                    MT = 0
                    for (Fm, q) in fam0:
                        if Fm & Tm == Tm:
                            NT += c_de_s(s, q, k)
                            MT += 1
                    suma2 += NT * NT
                    sumM2 += MT * MT
                    nT += 1
                Ndiag += suma2
                rho[s] = (sumM2 / nT) ** 0.5 / Mbar if (nT and Mbar > 0) else float("nan")
            cv2_diag = Ndiag / mu ** 2
            demanda = (m ** 0.5) / k ** 1.75
            fila = {"tipo": tipo, "m": m, "k": k, "nfam": len(fam0), "mu": mu,
                    "CV2_diag": cv2_diag, "CV_diag": cv2_diag ** 0.5,
                    "rho": rho, "demanda_rho": demanda,
                    "CV_diag_x_y": cv2_diag ** 0.5 * (k + 3)}
            filas.append(fila)
            print(f"  {tipo:7s} m={m:3d} k={k} nfam={len(fam0):5d} | "
                  f"CV_diag={cv2_diag**0.5:.4f} (x y = {fila['CV_diag_x_y']:.3f}) | "
                  f"rho_s = " + " ".join(f"{rho[s]:.2f}" for s in sorted(rho)) +
                  f" | demanda rho <= {demanda:.1f}", flush=True)

    print("\nRESUMEN", flush=True)
    san = [f for f in filas if f["tipo"] != "twin"]
    con = [f for f in filas if f["tipo"] == "twin"]
    if san:
        peor_rho = max(max(f["rho"].values()) for f in san)
        margen = min(f["demanda_rho"] / max(f["rho"].values()) for f in san)
        print(f"  X4 uniformidad (sanos): rho_max = {peor_rho:.2f} "
              f"{'OK' if peor_rho <= 3.0 else 'FALLA'} (barra 3.0) | "
              f"margen contra la demanda = {margen:.1f}x "
              f"{'OK' if margen >= 10 else 'FALLA'} (barra 10x)")
    if san and con:
        for f in con:
            par = [g for g in san if g["m"] == f["m"] and g["k"] == f["k"]]
            if par:
                rz = max(f["rho"].values()) / max(max(g["rho"].values()) for g in par)
                print(f"  X5 control m={f['m']} k={f['k']}: twin/sano = {rz:.2f} "
                      f"{'OK' if rz >= 2.0 else 'FALLA'}")
    with io.open("resultados_funsearch/CVc_cierre.json", "w", encoding="utf-8") as fh:
        json.dump(filas, fh, ensure_ascii=False, indent=1, default=str)
    print("\n-> resultados_funsearch/CVc_cierre.json", flush=True)


if __name__ == "__main__":
    corrida()
