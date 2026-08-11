# -*- coding: utf-8 -*-
"""EL NUMERO QUE DECIDE P1: la tasa por vertice de E[s^2] como funcion de k.

POR QUE. P1-frac pide, via Markov, E[s^2] <= t^2 con t = 0.947^{k-w}. A k = 5 eso es
t^2 = 0.646 y el margen medido es 5x (E[s^2] = 0.081-0.134). PERO la vara DECAE
EXPONENCIALMENTE en k:

    k        t^2 = 0.947^{2(k-1)}
    5            0.647
    10           0.334
    20           0.126
    30           0.039
    40           0.014

y k = y-3 = Theta(log m), o sea k -> infinito. Un E[s^2] CONSTANTE (o ~1/k) cumple a k = 5
y FALLA asintoticamente. Todos los mecanismos caidos hasta ahora producen a lo sumo una
constante o 1/k. Antes de buscar el decimo, hay que saber si el objeto realmente decae
exponencialmente, o sea si la tasa por vertice

    r(k) := E[s^2]^{1/(2(k-w))}

se queda bajo 0.947 cuando k crece, o deriva hacia 1. Nadie lo midio: todas las
mediciones de P1 son a k = 5.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  K1  NIVEL: r(k) <= 0.947 para todo k medido en hosts sanos.
  K2  DERIVA: ajuste lineal r ~ r0 + p*k en hosts sanos; con p > 0 se extrapola a k = 30
      (el k tipico de la ventana (RAM), y ~ 33): r(30) <= 0.947 para que P1-frac sobreviva.
      Si r(30) > 0.947, P1-frac tal como esta enunciado es ASINTOTICAMENTE FALSO y hay que
      re-escopear (no buscar mecanismo).
  K3  CONTROL: en twin, r(k) debe quedar por encima de los sanos a cada k (discrimina).
  K4  ESCALA EN m: a k fijo, r no debe crecer con m.

Uso:  python3.13 verificar_P1_exponente.py
"""
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, pc

W = 1
MINC = 40


def s2_plantilla(adj, m, a, b, c, rng, K):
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
    return (abs(num) / den) ** 2


def corrida(nombre, adj, m, seed, K, nacc, npl=400):
    rng = random.Random(seed * 100 + K)
    ss = []
    for _ in range(npl):
        if len(ss) >= nacc:
            break
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        r = s2_plantilla(adj, m, pl[0], pl[1], pl[2], rng, K)
        if r is not None:
            ss.append(r)
    if len(ss) < 6:
        print(f"  {nombre:11s} m={m} k={K} n={len(ss)} insuficiente", flush=True)
        return None
    Es2 = sum(ss) / len(ss)
    r = Es2 ** (1.0 / (2 * (K - W))) if Es2 > 0 else 0.0
    vara = 0.947 ** (2 * (K - W))
    print(f"  {nombre:11s} m={m} k={K} n={len(ss):3d} | E[s2]={Es2:.4f} vara={vara:.4f} "
          f"| r={r:.4f} {'OK ' if r <= 0.947 else 'SOBRE'}", flush=True)
    return r


def ajuste(ks, rs):
    n = len(ks)
    mk = sum(ks) / n
    mr = sum(rs) / n
    sxx = sum((k - mk) ** 2 for k in ks)
    sxy = sum((k - mk) * (r - mr) for k, r in zip(ks, rs))
    p = sxy / sxx if sxx else 0.0
    return mr - p * mk, p


if __name__ == "__main__":
    print("K1 nivel r<=0.947 - K2 deriva a k=30 - K3 control - K4 escala en m\n", flush=True)
    # nacc decrece con k: el costo por plantilla es C(m-4, k-1)
    NACC = {3: 40, 4: 40, 5: 30, 6: 16, 7: 8, 8: 5}
    hosts = [("G(28,1/2)", gnp(28, 728), 28, 728), ("G(32,1/2)", gnp(32, 732), 32, 732),
             ("spread(32)", spread_host(32, 7), 32, 801)]
    KS = (3, 4, 5, 6, 7, 8)
    res = {}
    for (nom, adj, m, sd) in hosts:
        print(f"--- {nom}", flush=True)
        ks, rs = [], []
        for K in KS:
            if m > 28 and K > 7:
                continue
            r = corrida(nom, adj, m, sd, K, NACC[K])
            if r:
                ks.append(K); rs.append(r)
        if len(ks) >= 3:
            r0, p = ajuste(ks, rs)
            r30 = r0 + p * 30
            res[nom] = (p, r30)
            print(f"  >> {nom}: pendiente={p:+.4f}/k  r(30)={r30:.4f}  "
                  f"{'K2 OK' if r30 <= 0.947 else 'K2 FALLA'}\n", flush=True)
    print("--- K3 CONTROL (gemelos)", flush=True)
    adjt = twin_host(28, 13)
    kst, rst = [], []
    for K in KS:
        r = corrida("twin(28)", adjt, 28, 913, K, NACC[K])
        if r:
            kst.append(K); rst.append(r)
    if len(kst) >= 3:
        r0, p = ajuste(kst, rst)
        print(f"  >> twin(28): pendiente={p:+.4f}/k  r(30)={r0 + p * 30:.4f}", flush=True)
    print("\nRESUMEN", flush=True)
    for nom, (p, r30) in res.items():
        print(f"  {nom:11s} pendiente={p:+.4f}  r(30)={r30:.4f}  "
              f"{'K2 OK' if r30 <= 0.947 else 'K2 FALLA'}", flush=True)
