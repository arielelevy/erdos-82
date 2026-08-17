"""La cadena de CASI-GEMELOS re-derivada con DOBLE centrado — y verificada.

POR QUE. R1_bspec_no_es_gratis mostro que el centrado por FILAS es falso para aks
(lambda^2 = Theta(m^2), constante 1/48) y que el doble centrado lo arregla. Pero la cadena
del lema estaba escrita en la convencion por filas, asi que hay que re-derivarla.

LA SIMPLIFICACION QUE ORDENA TODO. Con P = I - J/m:
        P M P = P(J - 2A)P = -2 P A P            (J se anula por los dos lados)
o sea que el doble centrado de M es, salvo el -2, el doble centrado de la ADYACENCIA. Con
X := P A P se tiene rho^(u,v) := <X_u, X_v> * 4/m = (4/m)(X^2)_{uv}, y ahi tr(X^4) tiene el
sentido que la nota le daba. ⟹ la FORMULA de la nota (16 tr(X^4)/(eta^2 m^2)) era la del
doble centrado y su IDENTIDAD (ii) la del centrado por filas: estaban en convenciones
distintas, y eso es lo que "empalmar con (F-recentrado) F.4" queria decir.

LA IDENTIDAD NUEVA (derivada; con D_u = sum_{w in N(u)}(deg_w - dbar) y V = Var(deg)):
   rho^(u,v) = (4/m)[ codeg(u,v) - deg_u deg_v/m - (D_u + D_v)/m + V/m ]
             = rho~ + (2/m)[(Xa)_u + (Xa)_v] - ||a||^2/m      con a_w = c_w - g
y como |(Xa)_u| <= lambda ||a||  y  ||a|| = 2 sqrt(V/m):
   eta^ >= 1 - 2delta - max c^2 - 8 lambda sqrt(V) / m^{3/2} - 4V/m^2
⟹ los terminos nuevos los controla B_spec MISMA.

LA CADENA:
   #{pares con d <= delta m}  <=  sum rho^^2 / eta^^2  =  (16/(m^2 eta^^2)) tr(X^4)
                              <=  (16/(m^2 eta^^2)) lambda^2 ||X||_F^2
                              <=  16 lambda^2 dbar / (m eta^^2)   =  O(m)  bajo B_spec

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (V-1) IDENTIDAD 1, tolerancia de maquina (< 1e-10 relativo): rho^ por (X^2)_{uv} contra la
       formula con codeg, D_u y V. Si falla, la derivacion esta mal y no se lee nada mas.
 (V-2) IDENTIDAD 2, misma tolerancia: rho^ = rho~ + (2/m)[(Xa)_u+(Xa)_v] - ||a||^2/m.
 (V-3) CONSISTENCIA con la auditoria: sigma_max(PMP) = 2 sigma_max(PAP), y lambda_M^2/m
       tiene que reproducir los ~3,9-4,1 medidos. Si no, uno de los dos scripts miente.
 (V-4) LA CADENA: la desigualdad tiene que valer SIEMPRE (es una desigualdad). Y para los
       hosts EN CLASE la cota/m debe ser PLANA en m (O(m)); se reporta ademas eta^ exacto
       contra la cota inferior derivada, para ver cuanto pierde el acotamiento.
 (V-5) DIENTES: umbral y 2cliques (que la hipotesis excluye) NO deben dar O(m) — su cota/m
       tiene que crecer. Y explotado (m gemelos exactos) tiene que ser ADMITIDO: cota >= m.
       Si la cota excluyera a explotado, seria falsa.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import sys
import time

import numpy as np


def host(nb, m, rng):
    if nb == "gnp":
        A = (rng.random((m, m)) < 0.5)
    elif nb == "densa":
        A = (rng.random((m, m)) < 0.75)
    elif nb == "aks":
        p = 0.25 + np.arange(m) / (2.0 * m)
        A = (rng.random((m, m)) < (p[:, None] + p[None, :]) / 2.0)
    elif nb == "clique3log":
        A = (rng.random((m, m)) < 0.5)
        k = int(round(3 * math.log2(m)))
        A[:k, :k] = True
    elif nb == "2cliques":
        A = np.zeros((m, m), dtype=bool)
        h = m // 2
        A[:h, :h] = True
        A[h:, h:] = True
    elif nb == "umbral":
        i = np.arange(m)
        A = (i[:, None] + i[None, :]) > m
    elif nb == "explotado":
        h = m // 2
        B = (rng.random((h, h)) < 0.5)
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
    dbar = deg.mean()
    V = deg.var()
    c = 1.0 - 2.0 * deg / m
    g = c.mean()
    a = c - g
    M = 1.0 - 2.0 * A

    X = A - np.outer(deg, one) / m - np.outer(one, deg) / m + dbar / m     # P A P
    XM = M - np.outer(c, one) - np.outer(one, c) + g                        # P M P
    X2 = X @ X
    rho_h = 4.0 * X2 / m

    codeg = A @ A
    D = A @ (deg - dbar)
    f1 = (4.0 / m) * (codeg - np.outer(deg, deg) / m
                      - (D[:, None] + D[None, :]) / m + V / m)
    e1 = np.abs(rho_h - f1).max() / max(1e-300, np.abs(rho_h).max())

    rho = (M @ M) / m
    rho_t = rho - np.outer(c, c)
    Xa = X @ a
    f2 = rho_t + (2.0 / m) * (Xa[:, None] + Xa[None, :]) - (a @ a) / m
    e2 = np.abs(rho_h - f2).max() / max(1e-300, np.abs(rho_h).max())

    lamA = smax(X)
    lamM = smax(XM)
    e3 = abs(lamM - 2 * lamA) / max(1e-300, lamM)

    delta = 1.0 / math.log2(m)
    dist = deg[:, None] + deg[None, :] - 2 * codeg
    np.fill_diagonal(dist, m)
    cerca = dist <= delta * m
    ncerca = int(cerca.sum())

    off = ~np.eye(m, dtype=bool)
    S = float((rho_h[off] ** 2).sum())
    eta_ex = float(rho_h[cerca].min()) if ncerca else float('nan')
    eta_co = (1 - 2 * delta - float((c ** 2).max())
              - 8 * lamA * math.sqrt(V) / m ** 1.5 - 4 * V / m ** 2)
    cota = S / eta_ex ** 2 if ncerca and eta_ex > 0 else float('nan')
    cota_co = S / eta_co ** 2 if eta_co > 0 else float('inf')
    trX4 = float((X2 ** 2).sum())
    frob = float((X ** 2).sum())
    ok4 = trX4 <= lamA ** 2 * frob * (1 + 1e-9)
    return dict(host=nb, m=m, e1=e1, e2=e2, e3=e3, lamA2_m=lamA ** 2 / m,
                lamM2_m=lamM ** 2 / m, S=S, S_m=S / m, ncerca=ncerca,
                eta_ex=eta_ex, eta_co=eta_co, cota_m=cota / m if cota == cota else None,
                cota_co_m=cota_co / m, trX4_ok=ok4,
                vale=(ncerca <= cota + 1e-6) if cota == cota else None)


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "casigem_doble.json"
    res = []
    print(f"{'host':>11} {'m':>5} {'e1':>9} {'e2':>9} {'e3':>9} {'lamA2/m':>8} "
          f"{'lamM2/m':>8} {'S/m':>8} {'#cerca':>7} {'eta_ex':>7} {'eta_co':>7} "
          f"{'cota/m':>9} {'cotaCO/m':>9} {'vale':>5}")
    for nb in ("gnp", "aks", "clique3log", "explotado", "densa", "umbral", "2cliques"):
        for m in (256, 512, 1024):
            t0 = time.time()
            r = medir(nb, m, np.random.default_rng(82 + m))
            res.append(r)
            print(f"{nb:>11} {m:>5} {r['e1']:>9.2e} {r['e2']:>9.2e} {r['e3']:>9.2e} "
                  f"{r['lamA2_m']:>8.3f} {r['lamM2_m']:>8.3f} {r['S_m']:>8.3f} "
                  f"{r['ncerca']:>7} {r['eta_ex']:>7.3f} {r['eta_co']:>7.3f} "
                  f"{(r['cota_m'] if r['cota_m'] is not None else float('nan')):>9.2f} "
                  f"{r['cota_co_m']:>9.2f} {str(r['vale']):>5}   "
                  f"({time.time()-t0:.0f}s)")
            with open(salida, "w") as f:
                json.dump(res, f, indent=1)
            sys.stdout.flush()
    print(f"\n(V-1) max error identidad 1 = {max(r['e1'] for r in res):.2e}")
    print(f"(V-2) max error identidad 2 = {max(r['e2'] for r in res):.2e}")
    print(f"(V-3) max error |lamM - 2 lamA|/lamM = {max(r['e3'] for r in res):.2e}")
    print(f"(V-4) tr(X^4) <= lam^2 ||X||_F^2 en todos: "
          f"{all(r['trX4_ok'] for r in res)}")
    print(f"      la desigualdad vale en todos: "
          f"{all(r['vale'] for r in res if r['vale'] is not None)}")
    print("\n(V-5) dientes: cota/m por host (tiene que ser plana EN CLASE y crecer en los "
          "excluidos)")
    for nb in ("gnp", "aks", "clique3log", "explotado", "densa", "umbral", "2cliques"):
        v = [r['cota_m'] for r in res if r['host'] == nb]
        print(f"      {nb:>11}: " + " · ".join(f"{x:.1f}" if x else "  -  " for x in v))
    print(f"\nlisto -> {salida}")


if __name__ == "__main__":
    main()
