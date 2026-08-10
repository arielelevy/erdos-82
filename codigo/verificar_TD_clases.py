# -*- coding: utf-8 -*-
"""(TD-eta), paso 2: eta != 0 fuerza casi-regularidad interna => POCAS clases de grados.

IDEA (TD_eslabon_eta seccion 1 + Lema Pi). eta_F es funcion de los grados internos
(perfiles() no usa nada mas). Ademas eta_F != 0 EXIGE que el core sea internamente
casi-regular: deg_F(u) + 1[u~a] + 1[u~b] en {q, q+1} para todo u en F. Luego el vector
de grados internos de los cores que contribuyen esta determinado salvo pocas opciones,
y

    T = sum_{clases D} eta(D) * S(D),     S(D) := sum_{R en D} prod_{u in R} chi_{J'}(u)

con POCAS clases. Si #clases = polylog, basta acotar el sesgo del caracter POR CLASE:
cualquier polylog se disuelve al tomar la raiz (k-w)-esima.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-09):
  F1  #clases de grados internos entre los cores con eta != 0 es <= 4*y^2 (polylog),
      con y = k+3. [Si fuera exponencial en k, la reduccion no sirve.]
  F2  sesgo por clase: |S(D)|/|D| elevado a 1/(k-w) <= 0.947 (la vara de la cadena)
      en >= 90% de las clases con |D| >= 25, en hosts sanos.
  F3  CONTROL twin: debe violar F2 sistematicamente (si no, el test no discrimina).
  F4  polylog efectivo: #clases con |D| >= 25 debe crecer a lo sumo como y^2, no 2^k
      (se mide a k = 4,5 y se compara la razon con (y2/y1)^2 = 1.44).

Uso:  python3.13 verificar_TD_clases.py
"""
import itertools
import json
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, chi, pc

NPL = 20
MIN_D = 25
VARA = 0.947


def clases(adj, m, k, a, b, c, rng, w=1):
    """Agrupa los cores con eta != 0 del estrato dominante por VECTOR de grados internos."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) in (0, len(U0)):
        return None
    J0 = tuple(rng.sample(U0, w))
    J0m = 0
    for u in J0:
        J0m |= 1 << u
    Jp = J0m if w % 2 == 0 else (J0m | (1 << a))
    Omega = [v for v in U0 if v not in J0]
    estr = {}
    for resto in itertools.combinations(Omega, k - w):
        Fm = J0m
        for u in resto:
            Fm |= 1 << u
        F = J0 + resto
        Pi = perfiles(adj, F, Fm, a, b)
        if not Pi:
            continue          # eta = 0 seguro: no hay perfil compatible
        estr.setdefault(pc(Fm & Dm), []).append((F, Fm, resto, Pi))
    if not estr:
        return None
    j0 = max(estr, key=lambda z: len(estr[z]))
    cores = estr[j0]
    # clase = vector ORDENADO de (deg_F(u) + u~a + u~b) mas (alpha,beta,q)
    cl = {}
    for (F, Fm, resto, Pi) in cores:
        q = Pi[0][3]
        firma = tuple(sorted(pc(adj[u] & Fm) + ((adj[u] >> a) & 1) + ((adj[u] >> b) & 1)
                             for u in F))
        clave = (firma, pc(adj[a] & Fm), pc(adj[b] & Fm), q)
        sig = 1
        for u in resto:
            sig *= chi(adj, u, Jp)
        cl.setdefault(clave, []).append(sig)
    return cl


def corrida(nombre, adj, m, k, seed, w=1):
    rng = random.Random(seed)
    ncl_tot, ncl_gr, sesgos, ncores = [], [], [], []
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        cl = clases(adj, m, k, pl[0], pl[1], pl[2], rng, w)
        if not cl:
            continue
        ncl_tot.append(len(cl))
        ncores.append(sum(len(v) for v in cl.values()))
        g = [v for v in cl.values() if len(v) >= MIN_D]
        ncl_gr.append(len(g))
        for v in g:
            b = abs(sum(v)) / len(v)
            sesgos.append(b ** (1.0 / (k - w)) if b > 0 else 0.0)
    if not ncl_tot:
        print(f"{nombre:20s} k={k} sin instancias")
        return None
    y = k + 3
    cl_med = sorted(ncl_tot)[len(ncl_tot) // 2]
    gr_med = sorted(ncl_gr)[len(ncl_gr) // 2] if ncl_gr else 0
    okF1 = cl_med <= 4 * y * y
    okF2 = (sum(1 for s in sesgos if s <= VARA) / len(sesgos)) if sesgos else float('nan')
    smed = sorted(sesgos)[len(sesgos) // 2] if sesgos else float('nan')
    smax = max(sesgos) if sesgos else float('nan')
    print(f"{nombre:20s} k={k} y={y}: #clases med={cl_med:4d} (vara 4y^2={4*y*y:3d}) "
          f"{'OK' if okF1 else 'FALLA':5s} | grandes={gr_med:3d} "
          f"cores={sorted(ncores)[len(ncores)//2]:5d} | sesgo/clase med={smed:.4f} "
          f"max={smax:.4f} F2={100*okF2:5.1f}%")
    return dict(host=nombre, k=k, y=y, clases=cl_med, grandes=gr_med,
                F1=bool(okF1), F2=okF2, sesgo_med=smed, sesgo_max=smax)


if __name__ == "__main__":
    print(f"MIN_D={MIN_D}, vara={VARA}, {NPL} plantillas/host\n")
    res = []
    for k in (4, 5):
        for m in (24, 26, 28):
            res.append(corrida(f"G({m},1/2)", gnp(m, m), m, k, 500 + m))
        res.append(corrida("spread(26)", spread_host(26, 7), 26, k, 601))
        print()
    print("--- CONTROL (gemelos): debe VIOLAR F2 ---")
    for k in (4, 5):
        res.append(corrida("twin(26)", twin_host(26, 11), 26, k, 701))
        res.append(corrida("twin(28)", twin_host(28, 13), 28, k, 702))
    json.dump([r for r in res if r], open("resultados_funsearch/TD_clases.json", "w"),
              indent=1)
