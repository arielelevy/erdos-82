# -*- coding: utf-8 -*-
"""Lambda_w = E[s^2] es LA cantidad que cierra (TD). ¿Decae con k, o es Theta(1)?

CONTEXTO. TD_cierre §3.1: la condicion de cierre es Sigma = sum_w C(k,w) sqrt(Lambda_w)
con Lambda_w = E_nu[ rho^{2(k-w)} ] y rho = (|C_J| / C_J^tri)^{1/(k-w)}. El s de P1
(= |num|/den, con den la cota triangular) ES |C_J|/C_J^tri, o sea Lambda_1 = E[s^2].

Si Lambda_w ~ lambda constante en k, entonces Sigma = sqrt(lambda) 2^k y
Sigma^{1/k} = 2 lambda^{1/(2k)} -> 2, que cruza la vara 1.947 en k ~ 44:

    lambda=0.1:  k=5 -> 1.589   k=8 -> 1.732   k=20 -> 1.888   k=44 -> 1.947  (CRUCE)

y lo medido en 7 hosts duros fue 1.678-1.787 "plano en k". O sea: la planitud es
CONSISTENTE con Lambda = Theta(1), que es el caso malo.

LA EXPLICACION ALTERNATIVA A DESCARTAR: s ~ 1 sale gratis cuando el estrato tiene pocos
cores (piso de fluctuacion 1/den). Si la masa de zona alta (s > 0.947^{k-w}) vive toda en
den chico, es artefacto de tamano finito.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  A1  ARTEFACTO: la masa de zona alta debe CAER al restringir a den grande:
      q(den >= 300) <= q(todos)/3.  Si no cae, la zona alta es real.
  A2  DECAIMIENTO: E[s^2 | den >= 300] debe decaer con k:
      E[s^2](k=7) / E[s^2](k=4) <= 0.5.  Si no decae, Lambda_1 = Theta(1) y (TD) no
      cierra asintoticamente por esta via.
  A3  CORRELACION: coef. de correlacion entre log(den) y s^2 debe ser negativo si el
      fenomeno es de tamano finito.
  A4  CONTROL: en twin, la zona alta debe ser mayor que en sanos a igual den.

Uso:  python3.13 verificar_TD_lambda.py
"""
import itertools
import math
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, pc

W = 1
MINC = 20


def dato(adj, m, a, b, c, rng, K):
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) in (0, len(U0)):
        return None
    u0 = rng.choice(U0)
    Om = [v for v in U0 if v != u0]
    estr = {}
    for resto in itertools.combinations(Om, K - W):
        Fm = 1 << u0
        for u in resto:
            Fm |= 1 << u
        F = (u0,) + resto
        Pi = perfiles(adj, F, Fm, a, b)
        if not Pi:
            continue
        estr.setdefault(pc(Fm & Dm), []).append((F, Pi))
    if not estr:
        return None
    cor = estr[max(estr, key=lambda z: len(estr[z]))]
    if len(cor) < MINC:
        return None
    num = den = 0
    for (F, Pi) in cor:
        i0 = F.index(u0)
        for (pis, pa, pb, q) in Pi:
            num += (-1) ** pis[i0]
            den += 1
    return (abs(num) / den) ** 2, den


def corrida(nombre, adj, m, seed, K, nacc, npl=3000):
    rng = random.Random(seed * 100 + K)
    ds = []
    for _ in range(npl):
        if len(ds) >= nacc:
            break
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        r = dato(adj, m, pl[0], pl[1], pl[2], rng, K)
        if r is not None:
            ds.append(r)
    if len(ds) < 10:
        print(f"  {nombre:11s} m={m} k={K} n={len(ds)} insuficiente", flush=True)
        return None
    alta = 0.947 ** (2 * (K - W))
    tot = len(ds)
    E_all = sum(s for s, _ in ds) / tot
    q_all = sum(1 for s, _ in ds if s > alta) / tot
    gr = [(s, d) for s, d in ds if d >= 300]
    if gr:
        E_gr = sum(s for s, _ in gr) / len(gr)
        q_gr = sum(1 for s, _ in gr if s > alta) / len(gr)
    else:
        E_gr = q_gr = float("nan")
    # correlacion log(den) vs s^2
    xs = [math.log(d) for _, d in ds]
    ys = [s for s, _ in ds]
    mx = sum(xs) / tot
    my = sum(ys) / tot
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    rho = sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else 0.0
    dmed = sorted(d for _, d in ds)[tot // 2]
    print(f"  {nombre:11s} k={K} n={tot:3d} den_med={dmed:5d} | E[s2]={E_all:.4f} "
          f"q_alta={100*q_all:5.1f}% || den>=300: n={len(gr):3d} E[s2]={E_gr:.4f} "
          f"q={100*q_gr:5.1f}% | corr(log den,s2)={rho:+.3f}", flush=True)
    return E_all, q_all, E_gr, q_gr, len(gr)


if __name__ == "__main__":
    print("A1 artefacto (q cae 3x con den>=300) - A2 decaimiento en k - A3 corr<0 - "
          "A4 control\n", flush=True)
    NACC = {4: 60, 5: 40, 6: 24, 7: 12}
    for (nom, adj, m, sd) in [("G(36,1/2)", gnp(36, 736), 36, 736),
                              ("G(40,1/2)", gnp(40, 740), 40, 740),
                              ("spread(36)", spread_host(36, 11), 36, 811)]:
        print(f"--- {nom}", flush=True)
        out = {}
        for K in (4, 5, 6, 7):
            r = corrida(nom, adj, m, sd, K, NACC[K])
            if r:
                out[K] = r
        if 4 in out and 7 in out and out[4][2] == out[4][2] and out[7][2] == out[7][2]:
            rat = out[7][2] / out[4][2] if out[4][2] > 0 else float("inf")
            print(f"  >> A2 {nom}: E[s2|den>=300] k=7/k=4 = {rat:.2f}  "
                  f"{'A2 OK (decae)' if rat <= 0.5 else 'A2 FALLA (no decae)'}\n", flush=True)
    print("--- A4 CONTROL (gemelos)", flush=True)
    adjt = twin_host(36, 13)
    for K in (4, 5, 6, 7):
        corrida("twin(36)", adjt, 36, 913, K, NACC[K])
