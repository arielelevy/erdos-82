"""
RAMA B (estabilidad/containers a j=3): el ESCALADO del conteo de bajo peso, que faltaba.

CONTEXTO
--------
`R1_RAMAS_2026-08-17.md` recomienda la rama B como la mejor de las ocho: la unica sin
certificado de entierro, la unica con precedente de exito en este problema (Lemas 9/10) y la
unica que produce un teorema aunque #82 no cierre. `R1_cap_en_C_2026-08-21.md` §6 agrega que
es libre del cap en C. Y `R1_familia_unica_2026-08-17.md` §4 deja el proximo paso prescrito:

  «Lo que estos controles NO separan: los sanos dan 0 y los degenerados estan FUERA de la
   clase, asi que no dicen si j=3 es peor que j=2 DENTRO de la clase. Para eso hace falta un
   adversario en la clase que maximice el conteo a j=3 -- y ahora el objetivo es exacto y
   barato (contar pesos, sin CP-SAT; el hom si hay que certificarlo).»

Los hosts adversariales en clase YA EXISTEN y su hom YA ESTA CERTIFICADO por CP-SAT
(CLAUDE.md: «los j3/advb/B_adv ya estan certificados»). Lo que NO existe es el ESCALADO: la
tabla de R1_familia_unica §4 es a m=128 y nada mas, y la regla del repo dice que un criterio
por CONSTANTE no separa hipotesis asintoticas -- las separa el ESCALADO.

EL OBJETO, y como se computa barato
-----------------------------------
El conteo de (LOW-W) a j=3 es  #{ {a,b,c} : wt(r_a ^ r_b ^ r_c) <= umbral }.
Con x_iv = (-1)^{A_iv} y A_ii = 0 (o sea x_ii = +1):

    sum_v (-1)^{A_av ^ A_bv ^ A_cv}  =  T3(a,b,c)  =  m - 2*wt(r_a ^ r_b ^ r_c)

o sea  wt = (m - T3)/2,  y  wt <= u  <=>  T3 >= m - 2u.
T3 se computa por bloques sin materializar el tensor:  T3[i,:,:] = ((X * X[i]) @ X.T),
o sea un matmul m x m por cada i -- O(m^4) via BLAS, y O(m^2) de memoria.

CRITERIOS, FIJADOS ANTES DE CORRER
  (B-1) PODER. El host degenerado `umbral` (anidado, hom = m/2, FUERA de clase) tiene que dar
        conteos grandes y crecientes. Si no, el contador no discrimina y no se lee nada mas.
  (B-2) VERDAD. `gnp` y `aks` tienen que dar 0 (o casi) en los tres umbrales, reproduciendo
        la fila de R1_familia_unica §4 a m=128. Si la verdad no pasa, el criterio esta mal.
  (B-3) EL ESCALADO, que es lo que decide. Para los hosts adversariales EN CLASE, ajustar el
        exponente del conteo contra m. (LOW-W) a j=3 admite O(m polylog) => exponente ~ 1.
        Discriminante prefijado: exponente <= 1,15 sostiene (LOW-W); >= 1,35 la REFUTA en
        clase; en medio queda indeciso y pide mas tamanos.
  (B-4) UMBRALES. Los tres de la nota: m/15 (su y), m/log2(m), m/4. Se reportan los tres
        porque el enunciado de (LOW-W) lleva el umbral m/y con y en la banda.
  ⚠ (B-5) ALCANCE. Los hosts adversariales existen solo a m = 64/128/256, o sea UN doblaje
        util por familia. Se declara: esto NO es una asintotica, es el primer punto de
        escalado que el repo no tenia.

USO
    python R1_ramaB_j3_escalado.py
    python R1_ramaB_j3_escalado.py --ms 64 128 256
"""

import argparse
import math
import os

import numpy as np


def leer_txt(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.zeros((m, m), dtype=np.int8)
    for i, ln in enumerate(ls[1:1 + m]):
        for j, ch in enumerate(ln[:m]):
            if ch == '1':
                A[i, j] = 1
    A = np.maximum(A, A.T)
    np.fill_diagonal(A, 0)
    return A


def gnp(m, q, seed):
    rng = np.random.default_rng(seed)
    U = rng.random((m, m))
    A = (U < q).astype(np.int8)
    A = np.triu(A, 1)
    A = A + A.T
    return A


def aks(m, seed):
    """el kernel de AKS: p_i = 1/4 + i/(2m), arista con prob (p_i+p_j)/2."""
    rng = np.random.default_rng(seed)
    p = 0.25 + np.arange(m) / (2.0 * m)
    P = (p[:, None] + p[None, :]) / 2.0
    U = rng.random((m, m))
    A = (U < P).astype(np.int8)
    A = np.triu(A, 1)
    A = A + A.T
    return A


def umbral_host(m):
    """grafo umbral / anidado: i~j si i+j < m. hom = m/2, FUERA de clase. Es el DIENTE."""
    idx = np.arange(m)
    A = ((idx[:, None] + idx[None, :]) < m).astype(np.int8)
    np.fill_diagonal(A, 0)
    return A


def contar_j3(A, umbrales):
    """#{ {a,b,c} : wt(r_a^r_b^r_c) <= u } para cada u, exacto, por bloques."""
    m = A.shape[0]
    X = np.where(A == 1, -1.0, 1.0).astype(np.float32)
    np.fill_diagonal(X, 1.0)
    # T3 >= m - 2u
    cortes = [m - 2.0 * u for u in umbrales]
    cuentas = [0] * len(umbrales)
    for i in range(m - 2):
        # T3[i,j,k] para j,k > i  ->  ((X * X[i]) @ X.T)
        B = (X[i + 1:] * X[i]) @ X[i + 1:].T   # (m-i-1) x (m-i-1), indices j,k > i
        iu = np.triu_indices(B.shape[0], k=1)  # j < k
        vals = B[iu]
        for t, c in enumerate(cortes):
            cuentas[t] += int(np.count_nonzero(vals >= c - 1e-6))
    return cuentas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ms", type=int, nargs="+", default=[64, 128, 256])
    a = ap.parse_args()
    aqui = os.path.dirname(os.path.abspath(__file__))

    print("RAMA B -- el conteo de (LOW-W) a j=3, con ESCALADO")
    print("=" * 96)
    print("umbrales: m/15 (el y de la nota) · m/log2(m) · m/4        conteo sobre C(m,3) 3-conjuntos")
    print()
    print(f"{'host':>22} {'m':>5} {'C(m,3)':>12} {'<=m/15':>10} {'<=m/log2m':>11} "
          f"{'<=m/4':>10} {'wt_min':>7}")
    print("-" * 96)

    filas = []

    def corre(nombre, A, clase):
        m = A.shape[0]
        u = [m / 15.0, m / math.log2(m), m / 4.0]
        c = contar_j3(A, u)
        # wt minimo = (m - max T3)/2, con el mismo recorrido
        X = np.where(A == 1, -1.0, 1.0).astype(np.float32)
        np.fill_diagonal(X, 1.0)
        mx = -m
        for i in range(m - 2):
            B = (X[i + 1:] * X[i]) @ X[i + 1:].T
            iu = np.triu_indices(B.shape[0], k=1)
            if iu[0].size:
                mx = max(mx, float(B[iu].max()))
        wtmin = (m - mx) / 2.0
        tot = math.comb(m, 3)
        filas.append((nombre, m, c, clase))
        print(f"{nombre:>22} {m:>5} {tot:>12} {c[0]:>10} {c[1]:>11} {c[2]:>10} {wtmin:>7.0f}")

    # --- (B-2) VERDAD: los sanos
    for m in a.ms:
        corre("gnp", gnp(m, 0.5, 82), "en clase")
    for m in a.ms:
        corre("aks", aks(m, 82), "en clase")
    # --- (B-1) PODER: el diente, fuera de clase
    for m in a.ms:
        corre("umbral (FUERA)", umbral_host(m), "fuera")
    # --- (B-3) los adversariales EN CLASE, con hom ya certificado
    for nb, f in [("j3_m128_d9", "j3_m128_d9.txt"),
                  ("j3_m128_d19", "j3_m128_d19.txt"),
                  ("j3_m256_d11", "j3_m256_d11.txt"),
                  ("B_adv_m128", "B_adv_m128_clase.txt"),
                  ("B_adv_m256", "B_adv_m256_clase.txt"),
                  ("advb_m256_p5000", "advb_j3_m256_piso5000.txt")]:
        p = os.path.join(aqui, f)
        if os.path.exists(p):
            corre(nb, leer_txt(p), "en clase (hom cert.)")

    print()
    # --- (B-1)
    umb = [(m, c) for (nb, m, c, _) in filas if nb.startswith("umbral")]
    ok_poder = all(c[2] > 0 for _, c in umb) and umb[-1][1][2] > umb[0][1][2]
    print(f"[B-1] PODER (el diente `umbral` crece): "
          f"{[c[2] for _, c in umb]}  -> {'OK' if ok_poder else 'FALLA: no se lee nada mas'}")
    if not ok_poder:
        return
    # --- (B-2)
    san = [(nb, m, c) for (nb, m, c, _) in filas if nb in ("gnp", "aks")]
    ok_verdad = all(c[0] == 0 for _, _, c in san)
    print(f"[B-2] VERDAD (gnp/aks dan 0 en <=m/15): "
          f"{[c[0] for _, _, c in san]}  -> {'OK' if ok_verdad else 'FALLA: criterio mal puesto'}")
    # --- (B-3) el escalado
    print("[B-3] ESCALADO del conteo contra m (exponente por minimos cuadrados en log):")
    fams = {}
    for (nb, m, c, cl) in filas:
        clave = nb.rstrip('0123456789').rstrip('_m').rstrip('_')
        fams.setdefault(clave, []).append((m, c, cl))
    for clave, pts in sorted(fams.items()):
        pts = sorted(pts)
        for t, tn in ((0, "m/15"), (1, "m/log2m"), (2, "m/4")):
            ser = [(m, c[t]) for m, c, _ in pts if c[t] > 0]
            if len(ser) < 2:
                continue
            lx = [math.log(m) for m, _ in ser]
            ly = [math.log(v) for _, v in ser]
            n = len(ser)
            mx, my = sum(lx) / n, sum(ly) / n
            den = sum((x - mx) ** 2 for x in lx)
            al = sum((x - mx) * (y - my) for x, y in zip(lx, ly)) / den if den else float('nan')
            ver = ("sostiene (LOW-W)" if al <= 1.15 else
                   "REFUTA (LOW-W) en clase" if al >= 1.35 else "INDECISO, pide mas tamanos")
            print(f"      {clave:>18} [{tn:>8}]  {[(m, v) for m, v in ser]}"
                  f"  exponente {al:+.2f}  -> {ver}")
    print()
    print("⚠ (B-5) ALCANCE: los hosts adversariales existen solo a m = 128/256 => UN doblaje.")
    print("   Esto NO es una asintotica; es el primer punto de escalado que el repo no tenia.")


if __name__ == "__main__":
    main()
