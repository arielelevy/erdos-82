"""(B) MEDIDA A ESCALA DE BANDA, sobre hosts adversariales con hom CERTIFICADO por CP-SAT.

(B) es el UNICO ingrediente de host de la ruta de switchings, y NUNCA enfrento un adversario:
todos los ataques del repo fueron contra otros enunciados (el conteo a escala fija, Q(hom), los
duales). Aca se mide directo, DENTRO de la banda, sobre hosts cuyo hom ya esta certificado en
optimo (j3_m128_d9: hom=13 <= 17,5 · j3_m256_d11: hom=20 <= 20, los dos EN CLASE).

EL OBSERVABLE. Por el lema de sumas de columna con k=1: T = S - v + w es r-regular  <=>
    A_uw = r - d'_u   para todo u en S\\{v},   con d'_u = |N(u) cap (S\\{v})|
⟹ (i) FACTIBILIDAD: spread(d') <= 1. Es una condicion sobre (S,v), NO sobre w.
   (ii) el patron de w queda PRESCRITO (y-1 bits), y su condicion de grado es
        popcount(req) == r, que tambien es un chequeo sobre (S,v,r) y no sobre w.
Prediccion generica por terna (S,v,r) factible:  (m-y) * 2^{-(y-1)}.
    rho_B  =  sum(medido) / sum(prediccion)          ← generico 1

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (X-1) CONTROL DE VERDAD: gnp tiene que dar rho_B ~ 1 dentro de un factor 2. Si no, la
       prediccion o el estimador estan mal y no se lee nada mas.
 (X-2) DIENTES: 2cliques (degenerado, hom=m/2) tiene que dar rho_B LEJOS de 1. Si un
       degenerado no mueve el observable, el observable no discrimina y no sirve.
 (X-3) VEREDICTO: rho_B en los adversariales con hom certificado EN CLASE.
       rho_B ~ 1  ⟹ (B) SOBREVIVE su primer contacto adversarial.
       rho_B << 1 ⟹ (B) es falsa en su forma cuantitativa y la ruta de switchings MUERE.
 (X-4) ESCALADO, no constante: comparar m=128 (y=15) contra m=256 (y=17). Un rho_B chico a
       un solo m no decide nada — regla del repo.
 (X-5) PODER: >= 200 ternas factibles y suma de prediccion >= 20 por celda. Si no, SIN PODER.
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
        fila = ls[1 + i]
        A[i] = np.frombuffer(fila.encode(), dtype=np.uint8) == ord("1")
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


def medir(A, m, y, N, seed, lote=200000, spread_pre=3):
    rng = np.random.default_rng(seed)
    Ai = A.astype(np.int8)
    npre = nfact = medido = 0
    pred = 0.0
    hecho = 0
    perm = np.empty((lote, m), dtype=np.int16)
    ar = np.arange(m, dtype=np.int16)
    fil = np.arange(lote)
    while hecho < N:
        b = min(lote, N - hecho)
        perm[:b] = ar
        for i in range(y):                       # Fisher-Yates parcial vectorizado
            j = rng.integers(i, m, size=b)
            a1 = perm[fil[:b], i].copy()
            perm[fil[:b], i] = perm[fil[:b], j]
            perm[fil[:b], j] = a1
        idx = perm[:b, :y].astype(np.intp)
        sub = Ai[idx[:, :, None], idx[:, None, :]]        # b x y x y
        deg = sub.sum(axis=2)                            # b x y
        sp = deg.max(axis=1) - deg.min(axis=1)
        sel = np.nonzero(sp <= spread_pre)[0]
        npre += len(sel)
        for q in sel:
            S = idx[q]
            dS = deg[q]
            for iv in range(y):
                v = S[iv]
                dp = dS - Ai[S, v]                       # d'_u = deg_S(u) - A_uv
                otros = [i for i in range(y) if i != iv]
                l2 = min(dp[i] for i in otros)
                h2 = max(dp[i] for i in otros)
                if h2 - l2 > 1:                          # FACTIBILIDAD
                    continue
                for r in range(h2, l2 + 2):
                    if (y * r) % 2:
                        continue
                    req = np.zeros(m, dtype=bool)
                    ok = True
                    pc = 0
                    for i in otros:
                        bb = r - dp[i]
                        if bb == 1:
                            req[S[i]] = True
                            pc += 1
                        elif bb != 0:
                            ok = False
                            break
                    if not ok:
                        continue
                    nfact += 1
                    if pc != r:
                        continue
                    pred += (m - y) * 2.0 ** (-(y - 1))
                    maskR = np.zeros(m, dtype=bool)
                    maskR[S] = True
                    maskR[v] = False
                    dentro = np.zeros(m, dtype=bool)
                    dentro[S] = True
                    cand = ~dentro
                    igual = np.all(A[:, maskR] == req[maskR], axis=1) & cand
                    medido += int(igual.sum())
        hecho += b
    return dict(npre=npre, nfact=nfact, medido=medido, pred=pred,
                rho=(medido / pred) if pred > 0 else float("nan"))


def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 10000000
    salida = sys.argv[2] if len(sys.argv) > 2 else "B_adversario.json"
    casos = [
        ("gnp", 128, 15, lambda: gnp(128, 82)),
        ("2cliques", 128, 15, lambda: dos_cliques(128)),
        ("explotado", 128, 15, lambda: explotado(128, 82)),
        ("j3_m128_d9", 128, 15, lambda: leer("j3_m128_d9.txt")),
        ("j3_m128_d19", 128, 15, lambda: leer("j3_m128_d19.txt")),
        ("gnp", 256, 17, lambda: gnp(256, 82)),
        ("2cliques", 256, 17, lambda: dos_cliques(256)),
        ("j3_m256_d11", 256, 17, lambda: leer("j3_m256_d11.txt")),
        ("advb_p5000", 256, 17, lambda: leer("advb_j3_m256_piso5000.txt")),
        ("advb_p3000", 256, 17, lambda: leer("advb_j3_m256_piso3000.txt")),
    ]
    print(f"N = {N} muestras por celda")
    print(f"{'host':>13} {'m':>5} {'y':>3} {'pre(sp<=3)':>11} {'factib':>8} {'medido':>7} "
          f"{'pred':>9} {'rho_B':>9}  poder")
    res = []
    for (nb, m, y, f) in casos:
        A = f()
        t0 = time.time()
        r = medir(A, m, y, N, 4242)
        pod = "" if (r["nfact"] >= 200 and r["pred"] >= 20) else "<< SIN PODER (X-5)"
        r.update(host=nb, m=m, y=y, N=N, seg=time.time() - t0)
        res.append(r)
        print(f"{nb:>13} {m:>5} {y:>3} {r['npre']:>11} {r['nfact']:>8} {r['medido']:>7} "
              f"{r['pred']:>9.2f} {r['rho']:>9.4f}  {pod}  ({r['seg']:.0f}s)")
        with open(salida, "w") as fh:
            json.dump(res, fh, indent=1)
        sys.stdout.flush()
    print("\n(X-1) gnp ~ 1 · (X-2) 2cliques lejos de 1 · (X-3) j3/advb = adversariales con hom")
    print("      certificado EN CLASE · (X-4) comparar m=128 contra m=256")


if __name__ == "__main__":
    main()
