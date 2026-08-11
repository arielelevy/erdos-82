# -*- coding: utf-8 -*-
"""P1-frac: la cadena NO pide la vara para toda plantilla — sólo para una fracción.

RE-DERIVACION EN FRIO. La suma que M2-min necesita es
    sum_{S in W} N1(S) = sum_{(a,c)} sum_{b in N(c)\\N(a)} W1(a,b,c)   (ensamblaje §1, exacta)
y TODOS los terminos son CONTEOS (no negativos). Como lo que hace falta es una COTA
INFERIOR de esa suma, descartar plantillas malas solo pierde masa: no rompe el argumento.
M2min_ensamblaje §4 lo dice explicito: "Los pares que fallan se descartan de la suma
(sobra margen: solo hace falta una fraccion m^{-o(1)} de las plantillas)".

=> El enunciado correcto de P1 NO es universal sobre plantillas:

    P1-frac: para al menos una fraccion m^{-o(1)} de las plantillas (a,c) con x_ac <= x*,
             la tasa por vertice del histograma es <= 0.947.

Las siete pasadas anteriores atacaron el enunciado UNIVERSAL, y en todas el problema fue
el MAXIMO sobre plantillas, nunca la mediana. Este script mide la DISTRIBUCION.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-10):
  Z1  FRACCION: >= 50% de las plantillas con tasa por vertice <= 0.947 en hosts sanos.
      (P1-frac pide m^{-o(1)}, que es MUCHISIMO menos; 50% es una barra deliberadamente
      exigente para que el resultado sea informativo y no trivial.)
  Z2  MARKOV: el promedio del sesgo al cuadrado sobre plantillas debe dar, via Markov,
      una fraccion consistente con Z1: frac(sesgo^2 > t) <= E[sesgo^2]/t.
  Z3  CONTROL: en twin la fraccion debe caer netamente (si tambien da >= 50%, el test no
      discrimina y no informa).
  Z4  ESCALA: la fraccion no debe DECRECER con m (si decreciera, P1-frac seria asintotico
      falso aunque valga a m chico).

Uso:  python3.13 verificar_P1_frac.py
"""
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, pc

K, W, MINC = 5, 1, 60


def tasa_plantilla(adj, m, a, b, c, rng):
    """Tasa por vértice del histograma para una plantilla; None si no hay masa."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) in (0, len(U0)):
        return None
    J0 = tuple(rng.sample(U0, W))
    J0m = 1 << J0[0]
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
            num += (-1) ** pis[idx[J0[0]]]
            den += 1
    if den == 0:
        return None
    s = abs(num) / den
    return s, s ** (1.0 / (K - W)), den


def corrida(nombre, adj, m, seed, NPL=400):
    rng = random.Random(seed)
    ses, tas = [], []
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        r = tasa_plantilla(adj, m, pl[0], pl[1], pl[2], rng)
        if r:
            ses.append(r[0]); tas.append(r[1])
    if len(tas) < 10:
        print(f"{nombre:12s} m={m}  n={len(tas)} (insuficiente)")
        return None
    tas.sort(); ses.sort()
    frac = sum(1 for t in tas if t <= 0.947) / len(tas)
    m2 = sum(s * s for s in ses) / len(ses)
    # Markov con t = 0.947^{K-W}
    t = 0.947 ** (K - W)
    markov = min(1.0, m2 / (t * t))
    print(f"{nombre:12s} m={m} n={len(tas):3d} | tasa: med={tas[len(tas)//2]:.4f} "
          f"p90={tas[int(.9*(len(tas)-1))]:.4f} max={tas[-1]:.4f} | "
          f"FRAC<=0.947 = {100*frac:5.1f}%  {'Z1 OK' if frac >= .5 else 'Z1 FALLA':8s} | "
          f"E[s²]={m2:.4f} Markov<={100*markov:5.1f}%")
    return frac


if __name__ == "__main__":
    print("Z1 frac >= 50% · Z2 Markov · Z3 control · Z4 escala\n")
    fr = {}
    for m in (28, 32, 36):
        fr[m] = corrida("G(m,1/2)", gnp(m, 700 + m), m, 700 + m)
    corrida("spread(32)", spread_host(32, 7), 32, 801)
    corrida("spread(36)", spread_host(36, 11), 36, 802)
    print("\n--- Z3 CONTROL ---")
    for m in (28, 32):
        corrida("twin", twin_host(m, 13), m, 900 + m)
    v = [(k, x) for k, x in fr.items() if x is not None]
    if len(v) >= 2:
        print(f"\nZ4 escala: " + "  ".join(f"m={k}:{100*x:.1f}%" for k, x in v)
              + ("   NO decrece" if v[-1][1] >= v[0][1] - 0.05 else "   ⚠ DECRECE"))
