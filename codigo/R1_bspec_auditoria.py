"""AUDITORIA de B_spec en R1: el centrado por FILAS no alcanza, y aks lo muestra.

POR QUE. (P-3) cuantitativo esta etiquetado "condicional a B_spec", apoyandose en que (H2)
se cerro el 16/08 porque "el corte la entrega POR CONSTRUCCION". Pero eso es de (RAM), donde
el host lo PRODUCE el corte. En R1 el host esta DADO y es adversarial: no hay corte. Si
B_spec no es gratis en R1, R1 tiene DOS abiertos y no uno.

LA PREDICCION, DERIVADA Y DECLARADA ANTES DE MEDIR. Para aks (p_i = 1/4 + i/2m, arista con
prob (p_i+p_j)/2) se tiene E[M_ij] = 1 - p_i - p_j = f(i) + f(j) con f = 1/2 - p, o sea
E[M] es de RANGO 2. Entonces:

    centrado por FILAS   X1 = M - c 1^T      quita f*1^T y deja  1*(f-fbar)^T  = RANGO 1
                         ⟹ sigma_max(X1) >= sqrt(m)*||f-fbar|| = m*sd(f) = m/sqrt(48)
                         ⟹ lambda^2/m^2 -> 1/48 = 0,020833   ⟹  B_spec FALLA
    DOBLE centrado       X2 = M - c1^T - 1c^T + g 11^T       quita el rango 2 completo
                         ⟹ lambda^2/m = O(polylog)           ⟹  B_spec VALE

⚠ Y el "Sigma rho~^2/m = 1,13 plano" que la nota de casi-gemelos leyo para aks a m <= 384:
la parte estructural vale ahi ~0,17 contra un ruido de 1,0 — invisible por TAMANO y
creciendo LINEAL en m. Es la trampa del m chico, y hay que verla a m = 4096.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (S-1) CONTROL DE CENTRADO: densa (p=3/4) tiene lambda_raw^2/m^2 -> (1-2p)^2 = 0,25 y con
       CUALQUIER centrado debe caer a O(polylog)/m. Si el centrado no lo arregla, el codigo
       esta mal y no se lee nada mas.
 (S-2) DIENTES: 2cliques (degenerado, hom = m/2) NO debe ser rescatado por el centrado:
       lambda_2^2/m tiene que crecer como m. Si el centrado lo rescata, el observable no
       discrimina y no sirve.
 (S-3) VEREDICTO, la prediccion de arriba: para aks, lambda_1^2/m^2 -> 1/48 = 0,0208 (FALLA)
       y lambda_2^2/m plano (VALE). Si aks diera lambda_1 plano, mi derivacion esta mal.
 (S-4) LOS DE LA CLASE con doble centrado: gnp, aks, clique3log, indep_sqrt deben dar
       lambda_2^2/m PLANO en m = 256..4096. Si alguno crece como m^delta con delta > 0
       medible, B_spec NO es gratis en R1 ni con doble centrado, y (P-3) cuantitativo
       se reabre. Se reporta delta por regresion log-log sobre los cinco tamanos.
 (S-5) Sigma rho~^2/m con los dos centrados: para aks el de filas debe CRECER lineal en m
       (la parte estructural) y el doble quedarse plano.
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
        P = (p[:, None] + p[None, :]) / 2.0
        A = (rng.random((m, m)) < P)
    elif nb == "clique3log":
        A = (rng.random((m, m)) < 0.5)
        k = int(round(3 * math.log2(m)))
        A[:k, :k] = True
    elif nb == "indep_sqrt":
        A = (rng.random((m, m)) < 0.5)
        k = int(round(math.sqrt(m)))
        A[:k, :k] = False
    elif nb == "2cliques":
        A = np.zeros((m, m), dtype=bool)
        h = m // 2
        A[:h, :h] = True
        A[h:, h:] = True
    elif nb == "umbral":
        i = np.arange(m)
        A = (i[:, None] + i[None, :]) > m
    elif nb == "explotado":                    # gemelos plantados: m/2 pares
        h = m // 2
        B = (rng.random((h, h)) < 0.5)
        B = np.triu(B, 1)
        B = B | B.T
        A = np.kron(B, np.ones((2, 2), dtype=bool))
    else:
        raise ValueError(nb)
    A = np.triu(A, 1)
    A = A | A.T
    return A


def smax(matvec, rmatvec, m, it=400):
    """⚠ El arranque NO puede ser 1: las filas de la matriz centrada suman cero, o sea que
    1 esta EXACTAMENTE en el nucleo y la iteracion devuelve 0 (o lo que el redondeo deje).
    Arranque aleatorio con semilla fija, y dos reinicios para no quedar en un subespacio."""
    mejor = 0.0
    for sem in (1, 2):
        r = np.random.default_rng(sem)
        v = r.standard_normal(m)
        v /= np.linalg.norm(v)
        lam = 0.0
        for _ in range(it):
            w = rmatvec(matvec(v))
            n = np.linalg.norm(w)
            if n == 0:
                break
            v = w / n
            lam = math.sqrt(n)
        mejor = max(mejor, lam)
    return mejor


def medir(nb, m, rng):
    A = host(nb, m, rng)
    M = (1.0 - 2.0 * A).astype(np.float64)     # +-1, diagonal = +1
    c = M.mean(axis=1)
    g = M.mean()
    one = np.ones(m)

    l_raw = smax(lambda v: M @ v, lambda u: M.T @ u, m)
    l1 = smax(lambda v: M @ v - c * v.sum(),
              lambda u: M.T @ u - one * (c @ u), m)

    def x2(v):
        s = v.sum()
        return M @ v - c * s - one * (c @ v) + g * one * s
    l2 = smax(x2, x2, m)

    X1 = M - np.outer(c, one)
    X2 = X1 - np.outer(one, c) + g * np.outer(one, one)
    G1 = (X1 @ X1.T) / m
    G2 = (X2 @ X2.T) / m
    s1 = (np.sum(G1 ** 2) - np.sum(np.diag(G1) ** 2)) / m
    s2 = (np.sum(G2 ** 2) - np.sum(np.diag(G2) ** 2)) / m
    return dict(host=nb, m=m, l_raw2_m2=l_raw ** 2 / m ** 2, l1_2_m2=l1 ** 2 / m ** 2,
                l1_2_m=l1 ** 2 / m, l2_2_m=l2 ** 2 / m, s1=s1, s2=s2)


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "bspec_auditoria.json"
    tam = [256, 512, 1024, 2048, 4096]
    hosts = ["gnp", "aks", "clique3log", "indep_sqrt", "densa", "2cliques", "umbral",
             "explotado"]
    res = []
    print(f"{'host':>11} {'m':>5} {'lraw^2/m^2':>11} {'l1^2/m^2':>10} {'l1^2/m':>10} "
          f"{'l2^2/m':>10} {'Srho1/m':>9} {'Srho2/m':>9}")
    for nb in hosts:
        for m in tam:
            t0 = time.time()
            rng = np.random.default_rng(82 + m)
            r = medir(nb, m, rng)
            r["seg"] = time.time() - t0
            res.append(r)
            print(f"{nb:>11} {m:>5} {r['l_raw2_m2']:>11.6f} {r['l1_2_m2']:>10.6f} "
                  f"{r['l1_2_m']:>10.2f} {r['l2_2_m']:>10.2f} {r['s1']:>9.2f} "
                  f"{r['s2']:>9.2f}   ({r['seg']:.0f}s)")
            with open(salida, "w") as f:
                json.dump(res, f, indent=1)
            sys.stdout.flush()

    print(f"\n--- (S-4) exponente delta: l2^2/m ~ m^delta  (plano <=> delta ~ 0) ---")
    print(f"    prediccion (S-3): aks l1^2/m^2 -> 1/48 = {1/48:.6f}")
    for nb in hosts:
        pts = [(r["m"], r["l2_2_m"]) for r in res if r["host"] == nb and r["l2_2_m"] > 0]
        if len(pts) >= 3:
            xs = [math.log(p[0]) for p in pts]
            ys = [math.log(p[1]) for p in pts]
            n = len(xs)
            mx, my = sum(xs) / n, sum(ys) / n
            d = (sum((x - mx) * (y - my) for x, y in zip(xs, ys))
                 / sum((x - mx) ** 2 for x in xs))
            print(f"    {nb:>11}: delta = {d:+.4f}")
    print(f"\nlisto -> {salida}")


if __name__ == "__main__":
    main()
