# -*- coding: utf-8 -*-
"""verificar_EB_cond.py -- (K1)-(K3): la clausura del perfil bajo REBANADO, medida.

CRITERIO PREFIJADO: documentos/EB_cond_2026-08-13.md §6 (escrito ANTES que este archivo).

Objeto. L aleatorio con |L| = Lj; pi* = traza de un vertice u* al azar (asi P no es
vacio); P = {u fuera de L : traza(u,L) = pi*}. Dentro de P se recalcula la base
(q_v = deg_P(v)/|P|, el re-centrado que (EB-cond) pide) y se mide la MISMA energia de
verificar_EB_cola:  R_cond := eps2(F;P) * (|P|-l) / (2^l - 1),  vara R <= 2.

  (V)  Lj = 0 debe reproducir verificar_EB_cola: sanos con mediana ~0.96 y cola 0.
  (K1) gnp: la MEDIANA de R_cond no crece con Lj (dentro de +-15 % del valor a Lj=0) y
       la cola P[R_cond > 2] sigue en 0. Es la prediccion EXACTA de la disjuncion de
       aristas (G[P] ~ G(|P|,1/2)): si falla, la Observacion de EB_cond §3 esta MAL.
  (K2) contraejemplo (cliques): P[R_cond > 2] crece con Lj o ya esta saturada.
  (K3) spread (dos bloques 0.30/0.50/0.70): DESCRIPTIVO, sin vara — es el que dice si el
       perfil sobrevive al rebanado, el contenido de (EB-cond).

Degenerados: cores con algun q_v en {0,1} dentro de P (mu = 0). Se descartan y se
REPORTAN — en si mismos son senal de estructura seleccionada por el rebanado.

Uso:  python verificar_EB_cond.py [npop] [ncores_por_pop]
"""
import sys

import numpy as np


def host_gnp(rng, m, p):
    A = (rng.random((m, m)) < p).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def host_cliques(m, omega):
    k = m // omega
    lab = np.repeat(np.arange(omega), k)
    if len(lab) < m:
        lab = np.concatenate([lab, np.full(m - len(lab), omega - 1)])
    A = (lab[:, None] == lab[None, :]).astype(np.int8)
    np.fill_diagonal(A, 0)
    return A


def host_spread(rng, m):
    """p_u = 0.30 mitad baja, 0.70 mitad alta; P(uv) = (p_u+p_v)/2 (como sigma_core)."""
    p = np.where(np.arange(m) < m // 2, 0.30, 0.70)
    pm = (p[:, None] + p[None, :]) / 2.0
    A = (rng.random((m, m)) < pm).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def erres_cond(rng, A, l, Lj, npop, ncpp):
    """R_cond sobre npop poblaciones rebanadas x ncpp cores. (Rs, degenerados, |P| medio)."""
    m = A.shape[0]
    P8 = 1 << l
    pats = ((np.arange(P8)[:, None] >> np.arange(l)) & 1).astype(np.int8)
    pot = (1 << np.arange(l))
    out, degen, sizes = [], 0, []
    intentos = 0
    while len(sizes) < npop and intentos < npop * 20:
        intentos += 1
        idx = rng.permutation(m)
        L, ustar = idx[:Lj], idx[Lj]
        if Lj > 0:
            pi = A[ustar, L]
            mask = (A[:, L] == pi).all(1)
            mask[L] = False
            P = np.nonzero(mask)[0]
        else:
            P = np.arange(m)
        if len(P) < 8 * l:                      # poblacion demasiado chica
            continue
        sizes.append(len(P))
        sub = A[np.ix_(P, P)]
        q = sub.sum(1) / len(P)
        for _ in range(ncpp):
            Fi = rng.choice(len(P), size=l, replace=False)
            qF = q[Fi]
            if (qF <= 0).any() or (qF >= 1).any():
                degen += 1
                continue
            rmask = np.ones(len(P), bool); rmask[Fi] = False
            M = int(rmask.sum())
            tr = sub[np.ix_(np.nonzero(rmask)[0], Fi)]
            NN = np.bincount(tr.dot(pot), minlength=P8).astype(float)
            mu = np.prod(np.where(pats == 1, qF, 1 - qF), axis=1)
            e = NN / (M * mu) - 1.0
            eps2 = float((mu * e * e).sum())
            out.append(eps2 * M / (P8 - 1))
    return np.array(out), degen, (np.mean(sizes) if sizes else 0.0)


def resumen(v):
    if len(v) == 0:
        return None
    return dict(med=float(np.median(v)), q99=float(np.quantile(v, 0.99)),
                mx=float(v.max()), cola=float((v > 2.0).mean()), n=len(v))


def main():
    npop = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    ncpp = int(sys.argv[2]) if len(sys.argv) > 2 else 25
    m, l = 4096, 8
    LJS = (0, 1, 2, 3, 4)
    rng0 = np.random.default_rng(20260813)
    hosts = [("gnp     ", host_gnp(rng0, m, 0.5)),
             ("spread  ", host_spread(rng0, m)),
             ("cliques ", host_cliques(m, 32))]

    print("== (K1)-(K3): R_cond sobre poblaciones rebanadas  (m=%d, l=%d, %d pob x %d cores) =="
          % (m, l, npop, ncpp))
    print("   host      Lj   |P|medio   mediana    Q99       max      cola P[R>2]   degen")
    med = {}
    for nm, A in hosts:
        for Lj in LJS:
            rng = np.random.default_rng(9000 + 17 * Lj + hash(nm) % 1000)
            v, dg, sz = erres_cond(rng, A, l, Lj, npop, ncpp)
            s = resumen(v)
            med[(nm.strip(), Lj)] = s
            if s is None:
                print("   %s %3d   (sin poblaciones utiles)" % (nm, Lj))
                continue
            print("   %s %3d   %7.0f   %7.3f  %8.2f  %8.2f     %.4f       %d"
                  % (nm, Lj, sz, s["med"], s["q99"], s["mx"], s["cola"], dg))
            sys.stdout.flush()
        print()

    print("=" * 84)
    print("VEREDICTO (criterio prefijado, EB_cond_2026-08-13.md §6)")
    g0 = med[("gnp", 0)]["med"]
    k1a = all(med[("gnp", L)] and abs(med[("gnp", L)]["med"] - g0) <= 0.15 * g0 for L in LJS)
    k1b = all(med[("gnp", L)] and med[("gnp", L)]["cola"] == 0.0 for L in LJS)
    print("  (V/K1) gnp mediana plana en Lj (+-15%% de %.3f): %s   [%s]"
          % (g0, "CUMPLE" if k1a else "FALLA",
             " ".join("%.3f" % med[("gnp", L)]["med"] for L in LJS)))
    print("         gnp cola = 0 en todo Lj: %s   [%s]"
          % ("CUMPLE" if k1b else "FALLA",
             " ".join("%.4f" % med[("gnp", L)]["cola"] for L in LJS)))
    colas = [med[("cliques", L)]["cola"] if med[("cliques", L)] else float("nan") for L in LJS]
    k2 = (colas[0] >= 0.5) or all(colas[i] <= colas[i + 1] + 0.05 for i in range(len(colas) - 1))
    print("  (K2) cliques: cola crece con Lj o ya saturada: %s   [%s]"
          % ("CUMPLE" if k2 else "FALLA", " ".join("%.4f" % c for c in colas)))
    print("  (K3) spread, descriptivo: medianas [%s]  colas [%s]"
          % (" ".join("%.3f" % med[("spread", L)]["med"] for L in LJS),
             " ".join("%.4f" % med[("spread", L)]["cola"] for L in LJS)))


if __name__ == "__main__":
    main()
