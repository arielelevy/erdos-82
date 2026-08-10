# -*- coding: utf-8 -*-
"""Test de vacuidad del Lema TD-S: la clase de tipo, ¿es chi-monocromatica SIEMPRE?

ARGUMENTO A REFUTAR/CONFIRMAR. En TD_lema_swap se propuso que el swap u->v dentro de la
clase de tipo T(R,u) contrae el caracter sigma. Pero:
  - J' = J0 (w par) o J0 u {a} (w impar), con J0 incluido en F  [Corolario TD-F']
  - u pertenece a R = F \\ J0, luego J0 esta incluido en F\\{u}
  - T(R,u) exige acuerdo de v con u en TODA la vecindad sobre F\\{u} y sobre a,b
  => |N(v) n J'| = |N(u) n J'| para todo v en T(R,u)  =>  chi_{J'} CONSTANTE en la clase.
Si es asi, mu_u = chi(u), el factor de contraccion es 1 y el Lema TD-S es VACUO.

CRITERIO (no hay nada que calibrar: es una identidad):
  R1  fraccion de clases de tipo chi-monocromaticas = 1.000 (todas), sobre todos los
      hosts y todas las plantillas. Si da 1.000 => TD-S vacuo, hay que retractarlo.
  R2  control: si se relaja la clase de tipo quitando el acuerdo sobre J0 (clase "de
      grado", que preserva la FIRMA pero no los grados individuales), la fraccion
      monocromatica debe caer bien por debajo de 1 => ahi si hay swaps que voltean signo.

Uso:  python3.13 refutar_TD_S.py
"""
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, chi, pc

K, W, NPL = 5, 1, 8


def prueba(nombre, adj, m, seed):
    rng = random.Random(seed)
    tot = mono = 0
    tot2 = mono2 = 0
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        a, b, c = pl
        U0 = [v for v in range(m) if v not in (a, b, c)]
        J0 = tuple(rng.sample(U0, W))
        J0m = 0
        for u in J0:
            J0m |= 1 << u
        Jp = J0m | (1 << a)
        Omega = [v for v in U0 if v not in J0]
        for _ in range(60):
            resto = tuple(rng.sample(Omega, K - W))
            F = J0 + resto
            Fm = J0m
            for u in resto:
                Fm |= 1 << u
            if not perfiles(adj, F, Fm, a, b):
                continue
            u = rng.choice(resto)
            Fsu = Fm & ~(1 << u)
            # clase de tipo ESTRICTA: acuerdo en toda F\{u} y en a,b
            T = [v for v in Omega
                 if v != u and (adj[v] & Fsu) == (adj[u] & Fsu)
                 and ((adj[v] >> a) & 1) == ((adj[u] >> a) & 1)
                 and ((adj[v] >> b) & 1) == ((adj[u] >> b) & 1)]
            T.append(u)
            tot += 1
            if len({chi(adj, v, Jp) for v in T}) == 1:
                mono += 1
            # clase RELAJADA (control R2): solo acuerdo en GRADO sobre F\{u} y en a,b
            du = pc(adj[u] & Fsu)
            T2 = [v for v in Omega
                  if pc(adj[v] & Fsu) == du
                  and ((adj[v] >> a) & 1) == ((adj[u] >> a) & 1)
                  and ((adj[v] >> b) & 1) == ((adj[u] >> b) & 1)]
            if len(T2) >= 2:
                tot2 += 1
                if len({chi(adj, v, Jp) for v in T2}) == 1:
                    mono2 += 1
    if not tot:
        print(f"{nombre:16s} sin muestras")
        return
    print(f"{nombre:16s} m={m}  ESTRICTA: monocromaticas {mono}/{tot} = {mono/tot:.4f}"
          f"   |  RELAJADA (control): {mono2}/{tot2} = "
          f"{mono2/tot2 if tot2 else float('nan'):.4f}")


if __name__ == "__main__":
    print("R1: si la ESTRICTA da 1.0000 en todos, el Lema TD-S es VACUO.\n")
    for m in (24, 28, 32):
        prueba("G(m,1/2)", gnp(m, m), m, 1000 + m)
    prueba("spread(28)", spread_host(28, 7), 28, 1101)
    prueba("twin(28)", twin_host(28, 13), 28, 1102)
