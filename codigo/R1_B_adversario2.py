"""(B) a escala de banda, v2: el conteo exacto NO tiene poder — la DISTANCIA MINIMA si.

DE DONDE VIENE. v1 (R1_B_adversario.py) midio (B) directo y confirmo los dientes (2cliques da
rho_B = 7104 y 30437, lejisimos de 1) pero (X-5) fallo: pred crece 0,01 por cada 200k muestras,
asi que el conteo EXACTO pediria ~4e8 muestras por host.

EL INSTRUMENTO NUEVO, y es el que da poder. Para cada terna factible (S,v,r) el patron de w
esta PRESCRITO en los y-1 bits de R = S\\{v}. En vez de preguntar "existe w exacto" (evento de
probabilidad 2^{-(y-1)}) se mide
    d_min(S,v,r)  =  min sobre w fuera de S de  Hamming( A_w|_R , req )
que es un ENTERO chico y se estima con cientos de ternas, no con 1e5.
  · generico: m-y candidatos, y-1 bits ⟹ d_min ~ el minimo de (m-y) Binomial(y-1,1/2)
  · si un adversario ALEJA los patrones prescritos de todas las filas realizadas, d_min SUBE
    y el conteo exacto se derrumba — pero d_min lo detecta mucho antes.
  · el conteo exacto es el caso d_min = 0, asi que los dos observables son consistentes por
    construccion y el barato es cota superior de poder del caro.

Se reportan LOS DOS: el exacto (fidelidad) y d_min (poder).

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (Y-1) CONTROL DE VERDAD: gnp tiene que dar mean(d_min) igual al generico predicho por
       P(d_min >= t) = (P(Bin(y-1,1/2) >= t))^{m-y} dentro de 0,3. Si no, el estimador o la
       prediccion estan mal y no se lee nada mas.
 (Y-2) DIENTES: 2cliques tiene que dar mean(d_min) LEJOS del de gnp. Si un degenerado no mueve
       d_min, el observable no discrimina.
 (Y-3) VEREDICTO: mean(d_min) en los adversariales con hom CERTIFICADO en clase (j3_m128_d9:
       hom=13<=17,5 · j3_m256_d11: hom=20<=20) contra gnp. Criterio fijado ACA:
         diferencia < 0,3 bits  ⟹ (B) SOBREVIVE el contacto adversarial
         diferencia > 1,0 bits  ⟹ (B) esta bajo ataque real (el conteo cae >= 2^1 = 2x por bit)
         entre 0,3 y 1,0        ⟹ indeciso, hace falta mas m
 (Y-4) ESCALADO: comparar m=128 (y=15) contra m=256 (y=17). Una diferencia a un solo m no
       decide nada.
 (Y-5) PODER: >= 300 ternas factibles por celda; si no, SIN PODER.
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
    A = np.zeros((m, m), dtype=bool)
    for i in range(m):
        A[i] = np.frombuffer(ls[1 + i].encode(), dtype=np.uint8) == ord("1")
    return A


def gnp(m, seed):
    r = np.random.default_rng(seed)
    A = r.random((m, m)) < 0.5
    A = np.triu(A, 1)
    return A | A.T


def dos_cliques(m):
    h = m // 2
    A = np.zeros((m, m), dtype=bool)
    A[:h, :h] = True
    A[h:, h:] = True
    np.fill_diagonal(A, False)
    return A


def explotado(m, seed):
    r = np.random.default_rng(seed)
    h = m // 2
    B = r.random((h, h)) < 0.5
    B = np.triu(B, 1)
    B = B | B.T
    A = np.kron(B, np.ones((2, 2), dtype=bool))
    np.fill_diagonal(A, False)
    return A


def aks(m, seed):
    r = np.random.default_rng(seed)
    p = 0.25 + np.arange(m) / (2.0 * m)
    A = r.random((m, m)) < (p[:, None] + p[None, :]) / 2.0
    A = np.triu(A, 1)
    return A | A.T


def clique_plantado(m, seed):
    A = gnp(m, seed)
    k = int(round(3 * math.log2(m)))
    A[:k, :k] = True
    np.fill_diagonal(A, False)
    return A


HOSTS = {
    "gnp": lambda m: gnp(m, 82),
    "aks": lambda m: aks(m, 82),
    "clique3log": lambda m: clique_plantado(m, 82),
    "2cliques": lambda m: dos_cliques(m),
    "explotado": lambda m: explotado(m, 82),
    "j3_m128_d9": lambda m: leer("j3_m128_d9.txt"),
    "j3_m128_d19": lambda m: leer("j3_m128_d19.txt"),
    "j3_m256_d11": lambda m: leer("j3_m256_d11.txt"),
    "advb_p5000": lambda m: leer("advb_j3_m256_piso5000.txt"),
    "advb_p3000": lambda m: leer("advb_j3_m256_piso3000.txt"),
}


def generico_dmin(m, y):
    """E[d_min] con m-y candidatos independientes y y-1 bits."""
    n = y - 1
    pmf = np.array([math.comb(n, k) for k in range(n + 1)], dtype=float) / 2.0 ** n
    cola = np.concatenate(([1.0], 1.0 - np.cumsum(pmf)))       # P(X >= t)
    P = np.clip(cola, 0.0, 1.0) ** (m - y)                     # P(d_min >= t)
    return float(P[1:].sum()), P


def medir(A, m, y, N, seed, lote=200000, spread_pre=3, tope_pre=400000):
    rng = np.random.default_rng(seed)
    Ai = A.astype(np.int8)
    npre = nfact = medido = 0
    pred = 0.0
    dmins = []
    hecho = 0
    perm = np.empty((lote, m), dtype=np.int16)
    ar = np.arange(m, dtype=np.int16)
    fil = np.arange(lote)
    while hecho < N and npre < tope_pre:
        b = min(lote, N - hecho)
        perm[:b] = ar
        for i in range(y):
            j = rng.integers(i, m, size=b)
            t = perm[fil[:b], i].copy()
            perm[fil[:b], i] = perm[fil[:b], j]
            perm[fil[:b], j] = t
        idx = perm[:b, :y].astype(np.intp)
        deg = Ai[idx[:, :, None], idx[:, None, :]].sum(axis=2)
        sp = deg.max(axis=1) - deg.min(axis=1)
        sel = np.nonzero(sp <= spread_pre)[0]
        npre += len(sel)
        for q in sel:
            S = idx[q]
            dS = deg[q]
            dentro = np.zeros(m, dtype=bool)
            dentro[S] = True
            for iv in range(y):
                v = S[iv]
                dp = dS - Ai[S, v]
                otros = np.array([i for i in range(y) if i != iv])
                if dp[otros].max() - dp[otros].min() > 1:
                    continue
                for r in range(int(dp[otros].max()), int(dp[otros].min()) + 2):
                    if (y * r) % 2:
                        continue
                    bb = r - dp[otros]
                    if bb.min() < 0 or bb.max() > 1:
                        continue
                    nfact += 1
                    Ridx = S[otros]
                    reqv = bb.astype(bool)
                    cand = ~dentro
                    dist = (A[np.ix_(cand, Ridx)] != reqv).sum(axis=1)
                    dm = int(dist.min())
                    dmins.append(dm)
                    if int(reqv.sum()) == r:
                        pred += (m - y) * 2.0 ** (-(y - 1))
                        medido += int((dist == 0).sum())
        hecho += b
    dmins = np.array(dmins)
    gen, _ = generico_dmin(m, y)
    return dict(npre=npre, nfact=nfact, medido=medido, pred=pred,
                rho=(medido / pred) if pred > 0 else float("nan"),
                dmin_mean=float(dmins.mean()) if len(dmins) else float("nan"),
                dmin_sd=float(dmins.std()) if len(dmins) else float("nan"),
                dmin_gen=gen, muestras=hecho)


def main():
    nb = sys.argv[1]
    m = int(sys.argv[2])
    y = int(sys.argv[3])
    N = int(sys.argv[4])
    salida = sys.argv[5]
    A = HOSTS[nb](m)
    assert A.shape[0] == m, f"{nb} tiene m={A.shape[0]}, se pidio {m}"
    t0 = time.time()
    r = medir(A, m, y, N, 4242)
    r.update(host=nb, m=m, y=y, N=N, seg=time.time() - t0)
    print(f"{nb:>13} m={m} y={y}  ternas={r['nfact']:>7}  dmin={r['dmin_mean']:.4f}"
          f" (sd {r['dmin_sd']:.3f})  generico={r['dmin_gen']:.4f}"
          f"  delta={r['dmin_mean']-r['dmin_gen']:+.4f}"
          f"  |  exacto: medido={r['medido']} pred={r['pred']:.2f}"
          f" rho={r['rho']:.3f}   ({r['seg']:.0f}s)")
    with open(salida, "w") as fh:
        json.dump(r, fh, indent=1)


if __name__ == "__main__":
    main()
