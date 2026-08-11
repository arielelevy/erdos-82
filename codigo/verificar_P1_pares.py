# -*- coding: utf-8 -*-
"""P1-frac por la forma de PARES: E[s^2] = promedio ponderado de beta_J^2 con |J| <= 2k.

DERIVACION (en frio, 2026-08-11). Por el Lema Pi, para u0 in J0:
    pi_u0 = q + 1 - deg_F(u0) - 1[u0~a] - 1[u0~b],     q = alpha(F) + p_a
luego, siendo 1[u0~a], 1[u0~b] constantes en F,
    (-1)^{pi_u0} = eps * (-1)^{deg_F(u0)} * (-1)^{alpha(F)} * (-1)^{p_a}
y sumando sobre perfiles admisibles de F:

    |num| = | sum_F  chi_S(F) * eta_F |,    eta_F := sum_{pi in Pi(F)} (-1)^{p_a},
            S := N(a) Delta N(u0)                                        (IDENTIDAD, E0)

El caracter que P1 debe cancelar esta indexado por un PAR DE FILAS. Al cuadrado:

    |num|^2 = sum_{F,F'} eta_F eta_F' * chi_S(F Delta F')                (IDENTIDAD, E0b)

Si el indice S se promedia sobre filas (a y u0 son vertices; eta no depende de u0), cada
uno de los dos caracteres aporta beta_J = (1/m) sum_v (-1)^{|N(v) cap J|}:

    P := (1/den^2) sum_{F,F'} eta_F eta_F' * beta^2_{F Delta F'}   ~=  E_{a,u0}[s^2]
       <= 1/den + max_{0<|J|<=2k} beta_J^2                                (la cota que
                                                                          consume la
                                                                          dicotomia)
o sea (H_w) a orden CONSTANTE contra la vara t^2 = 0.947^{2(k-w)} = 0.646. El control de
gemelos se explica de una: si x,y son gemelos, beta_{{x,y}} = 1.

Tambien se mide P1 := (1/den^2) sum eta eta * chi_{N(a)}(FDF') * beta_{FDF'}, que promedia
SOLO sobre u0 (el vertice de la ventana, que no aparece en eta) y deja el `a` real.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  E0  IDENTIDAD: |num| = |sum_F chi_S(F) eta_F| con error 0 en TODAS las plantillas.
  E1  PREDICCION: en hosts sanos, P / E[s^2] in [0.5, 2.0] (factor 2), sobre la misma
      familia (mismo submuestreo) con la que se mide s^2.
  E2  MARGEN: P <= 0.323 (la mitad de la vara t^2 = 0.646) en hosts sanos.
  E3  CONTROL: en twin, P >= 3x el P de los sanos Y sigue las subas de E[s^2] (la
      descomposicion global fallo exactamente aca: B^2 = 0.0004 contra E[s^2] = 0.57).
  E4  ESCALA: P no crece con m en hosts sanos.

Uso:  python3.13 verificar_P1_pares.py
"""
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, pc

K, W, MINC = 5, 1, 60
NCAP = 100          # cores por plantilla (submuestreo: los pares crecen al cuadrado)
NACC = 40           # plantillas aceptadas por host
VARA = (0.947 ** (K - W)) ** 2


def familia(adj, m, a, b, c, rng):
    """Estrato dominante de la plantilla: lista de (Fmask, eta_F, n_F) y u0."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) in (0, len(U0)):
        return None
    u0 = rng.choice(U0)
    J0 = (u0,)
    Om = [v for v in U0 if v != u0]
    estr = {}
    for resto in itertools.combinations(Om, K - W):
        Fm = 1 << u0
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
    if len(cor) > NCAP:
        cor = rng.sample(cor, NCAP)
    out = []
    num_dir = 0
    for (F, Fm, Pi) in cor:
        idx = {u: i for i, u in enumerate(F)}
        eta = 0
        for (pis, pa, pb, q) in Pi:
            eta += (-1) ** pa
            num_dir += (-1) ** pis[idx[u0]]
        out.append((Fm, eta, len(Pi)))
    return out, u0, num_dir


def corrida(nombre, adj, m, seed, npl=600):
    rng = random.Random(seed)
    bcache = {}

    def beta(Jm):
        r = bcache.get(Jm)
        if r is None:
            t = 0
            for v in range(m):
                t += -1 if pc(adj[v] & Jm) & 1 else 1
            r = t / m
            bcache[Jm] = r
        return r

    s2s, Ps, P1s, pisos, bmaxs = [], [], [], [], []
    e0_fallas = 0
    for _ in range(npl):
        if len(s2s) >= NACC:
            break
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        r = familia(adj, m, pl[0], pl[1], pl[2], rng)
        if r is None:
            continue
        fam, u0, num_dir = r
        a = pl[0]
        Sm = (adj[a] ^ adj[u0])
        den = sum(nF for (_, _, nF) in fam)
        # --- E0: la identidad del caracter indexado por S = N(a) Delta N(u0)
        num_id = 0
        for (Fm, eta, _) in fam:
            num_id += (-1 if pc(Sm & Fm) & 1 else 1) * eta
        if abs(num_id) != abs(num_dir):
            e0_fallas += 1
        s2 = (abs(num_dir) / den) ** 2
        # --- forma de pares: P (a y u0 promediados) y P1 (solo u0 promediado)
        P = 0.0
        P1 = 0.0
        bmax = 0.0
        for i, (Fm, eta, _) in enumerate(fam):
            for j, (Gm, etb, _) in enumerate(fam):
                Jm = Fm ^ Gm
                bJ = beta(Jm)
                w = eta * etb
                P += w * bJ * bJ
                P1 += w * bJ * (-1 if pc(adj[a] & Jm) & 1 else 1)
                if Jm and abs(bJ) > bmax:
                    bmax = abs(bJ)
        s2s.append(s2)
        Ps.append(P / (den * den))
        P1s.append(P1 / (den * den))
        pisos.append(1.0 / den)
        bmaxs.append(bmax)
    n = len(s2s)
    if n < 8:
        print(f"{nombre:12s} m={m} n={n} insuficiente")
        return None
    Es2 = sum(s2s) / n
    EP = sum(Ps) / n
    EP1 = sum(P1s) / n
    piso = sum(pisos) / n
    bm = sum(bmaxs) / n
    rat = EP / Es2 if Es2 > 0 else float("inf")
    print(f"{nombre:12s} m={m} n={n:2d} | E[s²]={Es2:.4f} | P={EP:.4f} P1={EP1:+.4f} "
          f"| P/E[s²]={rat:5.2f} {'E1 OK' if 0.5 <= rat <= 2.0 else 'E1 FALLA':9s} "
          f"{'E2 OK' if EP <= VARA / 2 else 'E2 FALLA':9s} | piso={piso:.4f} "
          f"b_max={bm:.3f} cota={piso + bm * bm:.4f} | E0 fallas={e0_fallas}")
    return Es2, EP


if __name__ == "__main__":
    print(f"P1 por pares · vara t²={VARA:.3f} · E1 factor 2 · E2 P<={VARA/2:.3f} · "
          f"E3 control · E4 escala\n")
    sanos = {}
    for m in (28, 32, 36):
        sanos[m] = corrida("G(m,1/2)", gnp(m, 700 + m), m, 700 + m)
    corrida("spread(32)", spread_host(32, 7), 32, 801)
    corrida("spread(36)", spread_host(36, 11), 36, 802)
    print("\n--- E3 CONTROL (gemelos) ---")
    ctrl = [corrida("twin", twin_host(m, 13), m, 900 + m) for m in (28, 32)]
    ok = [v for v in sanos.values() if v]
    cv = [v for v in ctrl if v]
    if ok and cv:
        Psano = sum(v[1] for v in ok) / len(ok)
        Pctrl = sum(v[1] for v in cv) / len(cv)
        print(f"\nE3: P_control/P_sano = {Pctrl/Psano:.2f}x  "
              f"{'E3 OK' if Pctrl >= 3 * Psano else 'E3 FALLA'}")
    v = [(k, x) for k, x in sanos.items() if x]
    if len(v) >= 2:
        print("E4 escala: " + "  ".join(f"m={k}:P={x[1]:.4f}" for k, x in v)
              + ("   no crece" if v[-1][1][1] <= v[0][1][1] * 1.3 else "   ⚠ CRECE"))
