"""La cadena de CASI-GEMELOS en la convencion de PRODUCTO — la que (RAM) usa.

DE DONDE VIENE. R1_empalme_producto mostro que el doble centrado (aditivo) FALLA para un host
multiplicativo en clase (m=4096: doble/m = 5,576 y creciendo, contra producto/m = 3,811 plano),
y que la convencion correcta es la de (RAM): el residuo sobre el modelo PRODUCTO. Asi que la
identidad de R1_casigem_doble seccion 2 —que esta en la convencion ADITIVA— hay que reescribirla.

EL OBJETO. Con Q_{uv} = 1 - 2 deg_u deg_v/(2E) el modelo producto en +-1 y M = J - 2A:
    Y := M - Q = -2 [ A - d d^T/(2E) ] = -2 X_c
o sea que el centrado por producto ES LA MATRIZ DE MODULARIDAD X_c = A - d d^T/(2E).

LA IDENTIDAD NUEVA (derivada). Con s_u = sum_{w in N(u)} deg_w  y  S2 = sum_w deg_w^2:
    (X_c^2)_{uv} = codeg(u,v) - (deg_v s_u + deg_u s_v)/(2E) + deg_u deg_v S2/(2E)^2
y  rho_check(u,v) := <Y_u, Y_v>/m = 4 (X_c^2)_{uv}/m.

LA CADENA (misma estructura que en la convencion aditiva):
    #{d(u,v) <= delta m}  <=  sum rho_check^2 / eta^2  =  (16/(m^2 eta^2)) tr(X_c^4)
                          <=  (16/(m^2 eta^2)) lambda_c^2 ||X_c||_F^2   =  O(m) bajo B_spec

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (P-1) LA IDENTIDAD, tolerancia de maquina: rho_check por (X_c^2) contra la formula de codeg.
       Si falla, la derivacion esta mal y no se lee nada mas.
 (P-2) CONTROL: tr(X_c^4) <= lambda_c^2 ||X_c||_F^2 tiene que valer siempre (es Cauchy-Schwarz
       sobre los valores singulares).
 (P-3) LA CADENA: la desigualdad #casigem <= sum rho_check^2/eta^2 tiene que valer siempre, y
       para los hosts EN CLASE la cota/m debe ser PLANA en m.
 (P-4) DIENTES: umbral y 2cliques (fuera de clase) tienen que dar cota/m CRECIENDO como m. Y
       explotado (m casi-gemelos reales) tiene que ser ADMITIDO: cota >= m.
 (P-5) COMPARACION con la convencion aditiva: se reportan las dos cotas. En el host
       multiplicativo la aditiva tiene que ser PEOR (es el resultado de R1_empalme_producto).
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import sys

import numpy as np


def host(nb, m, rng):
    if nb == "gnp":
        A = rng.random((m, m)) < 0.5
    elif nb == "aks":
        p = 0.25 + np.arange(m) / (2.0 * m)
        A = rng.random((m, m)) < (p[:, None] + p[None, :]) / 2.0
    elif nb == "mult2":
        p = 0.35 + 0.30 * np.arange(m) / m
        A = rng.random((m, m)) < np.clip(p[:, None] * p[None, :] / p.mean(), 0, 1)
    elif nb == "densa":
        A = rng.random((m, m)) < 0.75
    elif nb == "umbral":
        i = np.arange(m)
        A = (i[:, None] + i[None, :]) > m
    elif nb == "2cliques":
        h = m // 2
        A = np.zeros((m, m), dtype=bool)
        A[:h, :h] = True
        A[h:, h:] = True
    elif nb == "explotado":
        h = m // 2
        B = rng.random((h, h)) < 0.5
        B = np.triu(B, 1)
        B = B | B.T
        A = np.kron(B, np.ones((2, 2), dtype=bool))
    else:
        raise ValueError(nb)
    A = np.triu(A, 1)
    return (A | A.T).astype(np.float64)


def smax(Y, it=300):
    r = np.random.default_rng(5)
    v = r.standard_normal(Y.shape[0])
    v /= np.linalg.norm(v)
    lam = 0.0
    for _ in range(it):
        w = Y @ (Y @ v)
        n = np.linalg.norm(w)
        if n == 0:
            return 0.0
        v = w / n
        lam = math.sqrt(n)
    return lam


def medir(nb, m, rng):
    A = host(nb, m, rng)
    one = np.ones(m)
    deg = A @ one
    dosE = deg.sum()
    dbar = deg.mean()

    Xc = A - np.outer(deg, deg) / dosE               # matriz de MODULARIDAD
    Xc2 = Xc @ Xc
    rho_c = 4.0 * Xc2 / m

    codeg = A @ A
    s = A @ deg                                      # s_u = suma de grados de los vecinos
    S2 = float((deg ** 2).sum())
    form = (4.0 / m) * (codeg
                        - (np.outer(one, deg) * s[:, None]
                           + np.outer(deg, one) * s[None, :]) / dosE
                        + np.outer(deg, deg) * S2 / dosE ** 2)
    e1 = float(np.abs(rho_c - form).max() / max(1e-300, np.abs(rho_c).max()))

    # convencion ADITIVA, para comparar
    Xa = A - np.outer(deg, one) / m - np.outer(one, deg) / m + dbar / m
    Xa2 = Xa @ Xa
    rho_a = 4.0 * Xa2 / m

    lam_c = smax(Xc)
    lam_a = smax(Xa)
    frob_c = float((Xc ** 2).sum())
    trXc4 = float((Xc2 ** 2).sum())
    ok2 = trXc4 <= lam_c ** 2 * frob_c * (1 + 1e-9)

    delta = 1.0 / math.log2(m)
    dist = deg[:, None] + deg[None, :] - 2 * codeg
    np.fill_diagonal(dist, m)
    cerca = dist <= delta * m
    n_cerca = int(cerca.sum())
    off = ~np.eye(m, dtype=bool)
    Sc = float((rho_c[off] ** 2).sum())
    Sa = float((rho_a[off] ** 2).sum())
    eta_c = float(rho_c[cerca].min()) if n_cerca else float("nan")
    cota_c = Sc / eta_c ** 2 if n_cerca and eta_c > 0 else float("nan")
    return dict(host=nb, m=m, e1=e1, lam_c2_m=lam_c ** 2 / m, lam_a2_m=lam_a ** 2 / m,
                Sc_m=Sc / m, Sa_m=Sa / m, n_cerca=n_cerca, eta_c=eta_c,
                cota_c_m=cota_c / m if cota_c == cota_c else None, trXc4_ok=ok2,
                vale=(n_cerca <= cota_c + 1e-6) if cota_c == cota_c else None)


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "casigem_producto.json"
    res = []
    print(f"{'host':>11} {'m':>5} {'err ident':>10} {'lam_c2/m':>9} {'lam_a2/m':>9} "
          f"{'Sc/m':>8} {'Sa/m':>8} {'#cerca':>7} {'cota_c/m':>9} {'vale':>5}")
    for nb in ("gnp", "aks", "mult2", "explotado", "densa", "umbral", "2cliques"):
        for m in (256, 512, 1024):
            r = medir(nb, m, np.random.default_rng(82 + m))
            res.append(r)
            print(f"{nb:>11} {m:>5} {r['e1']:>10.2e} {r['lam_c2_m']:>9.3f} "
                  f"{r['lam_a2_m']:>9.3f} {r['Sc_m']:>8.3f} {r['Sa_m']:>8.3f} "
                  f"{r['n_cerca']:>7} "
                  f"{(r['cota_c_m'] if r['cota_c_m'] is not None else float('nan')):>9.2f} "
                  f"{str(r['vale']):>5}")
            with open(salida, "w") as fh:
                json.dump(res, fh, indent=1)
            sys.stdout.flush()
    print(f"\n(P-1) max error de la identidad = {max(r['e1'] for r in res):.2e}")
    print(f"(P-2) tr(Xc^4) <= lam^2 ||Xc||_F^2 en todos: {all(r['trXc4_ok'] for r in res)}")
    print(f"(P-3) la desigualdad vale en todos: "
          f"{all(r['vale'] for r in res if r['vale'] is not None)}")
    print("(P-5) lam_c2/m contra lam_a2/m: en mult2 la aditiva tiene que ser PEOR")


if __name__ == "__main__":
    main()
