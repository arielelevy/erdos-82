# -*- coding: utf-8 -*-
"""verificar_EB_cola.py -- (E2) rehecho con la estadistica que el enunciado pide: LA COLA.

POR QUE SE REHACE, y por que NO es mover la barra.
`verificar_EB.py` fijo (E2) como "el contraejemplo debe dar R >= 5x el del sano", y lo
evaluo con la MEDIA de R sobre 40 cores. Fallo a omega=32 (3.0x). La autopsia quedo escrita
el 2026-08-10 en `EB_Psi_2026-08-10.md` §5, ANTES de esta nota:

    "a omega=32 la MEDIA de R es 3.0 con spread [0.07, 62.9]: los cores malos son COLA,
     no tipico -- y (EB-Psi) dice <<para todos salvo m^-delta de los F>>, justamente la
     cola: la media era la estadistica equivocada (barra mal calibrada)."

O sea: el enunciado es sobre la cola y se midio el centro. Ademas se midio con 40 cores,
con los que una cola no se puede resolver. Se rehace con (a) la estadistica correcta y
(b) muestra suficiente. La barra vieja NO se toca: (E2) queda registrado como fallado.

LA VARA NO ES AD HOC. (EB-Psi) pide eps2(F) <= 2*2^l/m para todos salvo m^-delta de los F.
En unidades de R := eps2*M/(2^l - 1) con M = m - l ~ m, eso es exactamente

    R <= 2

que es el mismo 2.0 que (E1) ya usaba como tope. No hay eleccion nueva.

CRITERIOS PREFIJADOS (escritos ANTES de correr):

  (V)   CONTROL. Reproducir los numeros de verificar_EB.py con su misma configuracion
        (m=512, l=8, 40 cores, misma semilla): R medio ~0.96 / ~0.99 en los sanos y
        ~34.8 / ~3.0 en cliques w=8 / w=32. Sin esto no se lee nada.

  (T1)  SANO, LA COLA DECAE EN m. T(m) := P_F[ R(F) > 2 ] es DECRECIENTE en
        m = 256, 512, 1024, 2048 (l fijo), en G(m,1/2) y G(m,0.52).
        Es la forma medible de "todos salvo m^-delta".

  (T2)  DISCRIMINACION QUE NO SE DESVANECE EN omega. Para todo omega en {8,16,32,64}:
            T_cliques(m_max, omega)  >=  5 * max( T_sano(m_max), 1/ncores )
        Es (E2) con la estadistica correcta. Si CUMPLE, la separacion del contraejemplo
        estaba ahi y la media la borraba. Si FALLA, la separacion se desvanece de verdad
        al crecer omega y ESE es el resultado.

  (T3)  DESCRIPTIVO, sin criterio: Q_0.99(R) y max(R) en cada familia.

Uso:  python verificar_EB_cola.py [ncores]
"""
import math
import sys

import numpy as np


def host_gnp(rng, m, p):
    A = (rng.random((m, m)) < p).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def host_cliques(m, omega):
    k = m // omega
    lab = np.repeat(np.arange(omega), k)
    if len(lab) < m:                      # resto, si omega no divide a m
        lab = np.concatenate([lab, np.full(m - len(lab), omega - 1)])
    A = (lab[:, None] == lab[None, :]).astype(np.int8)
    np.fill_diagonal(A, 0)
    return A


def erres(rng, A, l, ncores, lote=200):
    """Devuelve el vector de R = eps2*M/(2^l-1) sobre `ncores` cores aleatorios."""
    m = A.shape[0]
    q = A.sum(1) / m
    P = 1 << l
    pats = ((np.arange(P)[:, None] >> np.arange(l)) & 1).astype(np.int8)
    pot = (1 << np.arange(l))
    out = np.empty(ncores)
    hechos = 0
    while hechos < ncores:
        n = min(lote, ncores - hechos)
        for i in range(n):
            F = rng.choice(m, size=l, replace=False)
            mask = np.ones(m, bool); mask[F] = False
            M = int(mask.sum())
            tr = A[np.ix_(np.nonzero(mask)[0], F)]
            idx = tr.dot(pot)
            N = np.bincount(idx, minlength=P).astype(float)
            qF = q[F]
            mu = np.prod(np.where(pats == 1, qF, 1 - qF), axis=1)
            e = N / (M * mu) - 1.0
            eps2 = float((mu * e * e).sum())
            out[hechos + i] = eps2 * M / (P - 1)
        hechos += n
    return out


def resumen(v):
    return dict(media=float(v.mean()), med=float(np.median(v)),
                q99=float(np.quantile(v, 0.99)), mx=float(v.max()),
                cola=float((v > 2.0).mean()))


def main():
    ncores = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    L = 8

    # ---------------- (V) CONTROL contra verificar_EB.py ----------------
    print("== (V) CONTROL: reproducir verificar_EB.py (m=512, l=8, 40 cores) ==")
    print("   esperado:  G(512,1/2) ~0.96 | G(512,0.52) ~0.99 | w=8 ~34.8 | w=32 ~3.0")
    rng = np.random.default_rng(20260810)
    for nm, A in (("G(512,1/2) ", host_gnp(rng, 512, 0.5)),
                  ("G(512,0.52)", host_gnp(rng, 512, 0.52)),
                  ("cliques w=8 ", host_cliques(512, 8)),
                  ("cliques w=32", host_cliques(512, 32))):
        v = erres(rng, A, L, 40)
        print("   %s  R medio = %8.3f   [%.2f, %.2f]" % (nm, v.mean(), v.min(), v.max()))
        sys.stdout.flush()

    # ---------------- (T1) la cola del sano decae en m ----------------
    MS = (256, 512, 1024, 2048)
    print("\n== (T1) SANO: la COLA T(m) = P[R > 2] contra m  (l=%d, %d cores) ==" % (L, ncores))
    print("   host            m     media    mediana   Q_0.99     max     T(m)=P[R>2]")
    Tsano = {}
    for p, et in ((0.5, "G(m,1/2) "), (0.52, "G(m,0.52)")):
        fila = []
        for m in MS:
            rng = np.random.default_rng(82 * m + int(100 * p))
            v = erres(rng, host_gnp(rng, m, p), L, ncores)
            s = resumen(v)
            fila.append(s["cola"])
            print("   %s  %5d  %8.3f  %8.3f  %8.3f  %8.2f   %.5f"
                  % (et, m, s["media"], s["med"], s["q99"], s["mx"], s["cola"]))
            sys.stdout.flush()
        Tsano[et] = fila

    # ---------------- (T2) el contraejemplo, por omega ----------------
    mmax = MS[-1]
    print("\n== (T2) CONTRAEJEMPLO en m = %d: la cola por omega ==" % mmax)
    print("   omega    media    mediana   Q_0.99     max     T = P[R>2]")
    Tcl = {}
    for om in (8, 16, 32, 64):
        rng = np.random.default_rng(9000 + om)
        v = erres(rng, host_cliques(mmax, om), L, ncores)
        s = resumen(v)
        Tcl[om] = s["cola"]
        print("   %5d  %8.3f  %8.3f  %8.3f  %8.2f   %.5f"
              % (om, s["media"], s["med"], s["q99"], s["mx"], s["cola"]))
        sys.stdout.flush()

    # ---------------- veredicto ----------------
    print("\n" + "=" * 78)
    print("VEREDICTO (criterios prefijados en el docstring)")
    t1 = True
    for et, fila in Tsano.items():
        dec = all(fila[i] >= fila[i + 1] for i in range(len(fila) - 1))
        t1 &= dec
        print("  (T1) %s  T(m) = %s   %s"
              % (et, " ".join("%.5f" % x for x in fila), "decrece" if dec else "NO decrece"))
    print("       => (T1) %s" % ("CUMPLE" if t1 else "FALLA"))

    base = max(max(f[-1] for f in Tsano.values()), 1.0 / ncores)
    t2 = all(Tcl[om] >= 5 * base for om in Tcl)
    print("  (T2) base sana en m=%d: max(T_sano, 1/ncores) = %.5f ; se pide >= %.5f"
          % (mmax, base, 5 * base))
    for om in sorted(Tcl):
        print("       omega=%2d : T = %.5f  -> %s" % (om, Tcl[om],
              "OK" if Tcl[om] >= 5 * base else "FALLA"))
    print("       => (T2) %s" % ("CUMPLE" if t2 else "FALLA"))


if __name__ == "__main__":
    main()
