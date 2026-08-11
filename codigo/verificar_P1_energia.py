# -*- coding: utf-8 -*-
"""E[s^2] = sesgo global^2 + piso: la descomposicion que reduce P1-frac a Psi.

ESTRUCTURA. s(a,c) es el sesgo normalizado del caracter (-1)^{pi_u0} sobre el estrato de
la plantilla (a,c). Pero pi_u0 = q+1-deg_F(u0)-u0a-u0b, asi que el CARACTER no depende de
c: c solo cambia que cores entran en el estrato. Promediar s^2 sobre plantillas es
promediar el sesgo del MISMO caracter sobre particiones distintas, y eso se descompone:

    E[s^2]  ~=  B^2  +  E[1/den]        (sesgo global al cuadrado + piso de fluctuacion)

con B = |suma de num sobre plantillas| / suma de den = el sesgo GLOBAL del caracter sobre
la familia ventana-1 agrupada — que es el objeto del Teorema Psi (probado condicional al
perfil graduado).

Si la descomposicion vale, P1-frac queda reducido a:  B^2 + piso  <  t^2 = 0.646,
o sea a Psi mas el piso — sin objeto nuevo.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-10):
  E1  DESCOMPOSICION: |E[s^2] - (B^2 + E[1/den])| <= 0.05 (absoluto) en hosts sanos.
  E2  MARGEN: B^2 + E[1/den] <= 0.646 (la vara t^2) en hosts sanos.
  E3  CONTROL: en twin la descomposicion debe seguir valiendo PERO con B^2 grande (el
      sesgo global es el que se dispara), no solo el piso.
  E4  ESCALA: el piso E[1/den] debe DECRECER con m; B^2 es el termino que manda asintotic.
Uso:  python3.13 verificar_P1_energia.py
"""
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, pc

K, W, MINC = 5, 1, 60


def datos_plantilla(adj, m, a, b, c, rng):
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) in (0, len(U0)):
        return None
    J0 = tuple(rng.sample(U0, W))
    u0 = J0[0]
    J0m = 1 << u0
    Om = [v for v in U0 if v not in J0]
    estr = {}
    for resto in itertools.combinations(Om, K - W):
        Fm = J0m
        for u in resto:
            Fm |= 1 << u
        F = J0 + resto
        Pi = perfiles(adj, F, Fm, a, b)
        if not Pi:
            continue
        estr.setdefault(pc(Fm & Dm), []).append((F, Fm, Pi))
    if not estr:
        return None
    cor = estr[max(estr, key=lambda z: len(estr[z]))]
    if len(cor) < MINC:
        return None
    num = 0
    den = 0
    for (F, Fm, Pi) in cor:
        idx = {u: i for i, u in enumerate(F)}
        for (pis, pa, pb, q) in Pi:
            num += (-1) ** pis[idx[u0]]
            den += 1
    return num, den


def corrida(nombre, adj, m, seed, NPL=400):
    rng = random.Random(seed)
    ss, dens, nums = [], [], []
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        r = datos_plantilla(adj, m, pl[0], pl[1], pl[2], rng)
        if r:
            n_, d_ = r
            ss.append((abs(n_) / d_) ** 2); dens.append(d_); nums.append(n_)
    if len(ss) < 10:
        print(f"{nombre:12s} m={m} n={len(ss)} insuficiente")
        return
    Es2 = sum(ss) / len(ss)
    B = abs(sum(nums)) / sum(dens)
    piso = sum(1.0 / d for d in dens) / len(dens)
    pred = B * B + piso
    t2 = (0.947 ** (K - W)) ** 2
    print(f"{nombre:12s} m={m} n={len(ss):3d} | E[s²]={Es2:.4f} | B={B:.4f} B²={B*B:.4f} "
          f"piso={piso:.4f} pred={pred:.4f} | dif={abs(Es2-pred):.4f} "
          f"{'E1 OK' if abs(Es2-pred) <= .05 else 'E1 FALLA':9s} "
          f"{'E2 OK' if pred <= t2 else 'E2 FALLA':9s} (vara t²={t2:.3f})")


if __name__ == "__main__":
    print("E1 descomposición · E2 margen contra t²=0.646 · E3 control · E4 escala\n")
    for m in (28, 32, 36):
        corrida("G(m,1/2)", gnp(m, 700 + m), m, 700 + m)
    corrida("spread(32)", spread_host(32, 7), 32, 801)
    corrida("spread(36)", spread_host(36, 11), 36, 802)
    print("\n--- E3 CONTROL ---")
    for m in (28, 32):
        corrida("twin", twin_host(m, 13), m, 900 + m)
