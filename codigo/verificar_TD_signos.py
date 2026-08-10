# -*- coding: utf-8 -*-
"""Salida (b) de TD_identificacion_Psi: los beta_c por clase de firma, ¿se cancelan?

CONTEXTO. (TD-eta') = beta_c del Teorema Psi (identidades (I) y (II) de
TD_identificacion_Psi_2026-08-10.md), y Psi acota beta_c sobre la familia ventana-1
COMPLETA. Por el Lema TD-C esa familia se parte en O(y^2) clases de firma, asi que

    beta_c(ventana-1)  =  sum_D  (|D|/N) * beta_c(D)      (media ponderada, polylog terminos)

Si los beta_c(D) NO se cancelan entre clases, el promedio acota cada termino salvo
polylog (y polylog^{1/(k-w)} -> 1): la salida (b) cierra el hueco. Si se cancelan
masivamente, hay que ir por la salida (a) (W1/layer-cake con condicionamiento por firma).

MEDIDA:  cancel := |sum_D w_D beta_D| / (sum_D w_D |beta_D|)   en [0,1].
         cancel ~ 1  => sin cancelacion  => salida (b) disponible.
         cancel ~ 0  => cancelacion masiva => salida (b) muerta.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-10):
  H1  mediana de cancel >= 0.30 sobre las instancias con >= 3 clases y >= 200 cores
      totales, en hosts sanos.  [Si da >= 0.30 la salida (b) sirve: el promedio pierde
      a lo sumo un factor 3.3, polylog.]
  H2  ademas, la clase MAYOR debe pesar >= 1/(4 y^2) del total (si no, el argumento de
      "la mayor domina" no aplica y hay que promediar sobre todas).
  H3  CONTROL twin: debe comportarse distinto (o cancel ~ 1 con betas = 1, que es el
      caso degenerado alineado).
Nota de calibracion: se exige >= 200 cores TOTALES (no por clase) porque el objeto es la
media ponderada, no cada beta individual.

Uso:  python3.13 verificar_TD_signos.py
"""
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, chi, pc

K, W, NPL, MIN_TOT = 5, 1, 15, 200


def instancia(adj, m, a, b, c, rng):
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) in (0, len(U0)):
        return None
    J0 = tuple(rng.sample(U0, W))
    J0m = 0
    for u in J0:
        J0m |= 1 << u
    Jp = J0m | (1 << a)
    Omega = [v for v in U0 if v not in J0]
    chis = {v: chi(adj, v, Jp) for v in Omega}
    estr = {}
    for resto in itertools.combinations(Omega, K - W):
        Fm = J0m
        for u in resto:
            Fm |= 1 << u
        if not perfiles(adj, J0 + resto, Fm, a, b):
            continue
        estr.setdefault(pc(Fm & Dm), []).append((J0 + resto, Fm, resto))
    if not estr:
        return None
    cores = estr[max(estr, key=lambda z: len(estr[z]))]
    if len(cores) < MIN_TOT:
        return None
    cl = {}
    for (F, Fm, resto) in cores:
        firma = tuple(sorted(pc(adj[u] & Fm) + ((adj[u] >> a) & 1) + ((adj[u] >> b) & 1)
                             for u in F))
        s = 1
        for u in resto:
            s *= chis[u]
        cl.setdefault(firma, []).append(s)
    if len(cl) < 3:
        return None
    N = sum(len(v) for v in cl.values())
    num = abs(sum(sum(v) for v in cl.values())) / N
    den = sum(abs(sum(v)) for v in cl.values()) / N
    mayor = max(len(v) for v in cl.values()) / N
    return dict(ncl=len(cl), N=N, cancel=num / den if den else 1.0,
                beta_glob=num, mayor=mayor)


def corrida(nombre, adj, m, seed):
    rng = random.Random(seed)
    xs = []
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        r = instancia(adj, m, pl[0], pl[1], pl[2], rng)
        if r:
            xs.append(r)
    if not xs:
        print(f"{nombre:16s} m={m}  sin instancias")
        return
    cs = sorted(x["cancel"] for x in xs)
    ms = sorted(x["mayor"] for x in xs)
    y = K + 3
    print(f"{nombre:16s} m={m} n={len(xs):3d} clases_med="
          f"{sorted(x['ncl'] for x in xs)[len(xs)//2]:2d} "
          f"cores_med={sorted(x['N'] for x in xs)[len(xs)//2]:5d} | "
          f"cancel med={cs[len(cs)//2]:.3f} p10={cs[max(0,len(cs)//10)]:.3f} "
          f"max={cs[-1]:.3f} | mayor med={ms[len(ms)//2]:.3f} "
          f"(vara 1/(4y^2)={1/(4*y*y):.4f}) "
          f"H1={'OK' if cs[len(cs)//2] >= 0.30 else 'FALLA'} "
          f"H2={'OK' if ms[len(ms)//2] >= 1/(4*y*y) else 'FALLA'}")


if __name__ == "__main__":
    print(f"k={K}, w={W}, min cores totales={MIN_TOT}, {NPL} plantillas/host\n")
    for m in (32, 36, 40):
        corrida("G(m,1/2)", gnp(m, 1200 + m), m, 1200 + m)
    corrida("spread(36)", spread_host(36, 7), 36, 1301)
    print("\n--- CONTROL ---")
    for m in (32, 36):
        corrida("twin", twin_host(m, 19), m, 1400 + m)
