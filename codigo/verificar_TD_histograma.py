# -*- coding: utf-8 -*-
"""METODO NUEVO para P1: C_J es un coeficiente de Fourier de un HISTOGRAMA sobre un cubo chico.

DIAGNOSTICO DE LAS CUATRO VIAS MUERTAS (CV, gemelos I2/I3, L2, expansion del indicador):
las cuatro acotan el numerador comparandolo con la familia LIBRE mientras la normalizacion
es por la COMPATIBLE, y de ahi sale el factor 1/pbar ~ 2^k que las mata. El metodo nuevo
se queda ADENTRO de la familia compatible.

LA IDENTIDAD. c_J(F) = 2^{-(y-1)} suma_{pi en Pi(F)} (-1)^{<J,pi>}, y <J,pi> SOLO usa las
coordenadas de pi en J = J0 u tau. Definiendo el histograma de perfiles RESTRINGIDOS

    H(rho) := #{(F,pi) : F en el estrato, F contiene J0, pi en Pi(F), pi|_J = rho},
    rho en {0,1}^{w+2}

se obtiene    C_J = 2^{-(y-1)} * suma_rho (-1)^{<J,rho>} H(rho).

O sea: C_J es la transformada de Fourier de H sobre un cubo de dimension w+2 (CHICO), y

    |C_J| / suma_F |c_J(F)|   >=   |sesgo normalizado de H en la frecuencia J|.

LA PREGUNTA PASA A SER: el histograma de perfiles restringidos sobre la familia
ventana-1, cuya masa total es ~ #cores * |Pi|, ¿es uniforme? El piso de fluctuacion de un
histograma de masa M es 1/sqrt(M), y M ~ #cores ~ m^{k-w}, o sea piso = m^{-(k-w)/2} =
(m^{-1/2})^{k-w}: tasa por vertice m^{-1/2}, MUY por debajo de la vara 0.947. El metodo
tiene la forma correcta; lo que hay que ver es si el sesgo real esta en ese piso.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-10):
  N1  IDENTIDAD: |C_J - 2^{-(y-1)} suma_rho (-1)^{<J,rho>} H(rho)| = 0 (exacta) en todos
      los casos. Si falla, el metodo esta mal planteado.
  N2  TASA: max sobre J != vacio de |sesgo normalizado de H|, elevado a 1/(k-w), <= 0.947
      (la vara) en hosts sanos, con >= 200 cores en el estrato.
  N3  PISO: se reporta el piso 1/sqrt(masa) junto a la tasa. Si la tasa esta EN el piso,
      el sesgo verdadero es cero a la precision alcanzable (lectura conservadora).
  N4  CONTROL: twin debe dar tasa netamente mayor que los sanos.
Si N1 vale y N2 cumple, P1 queda reducido a la UNIFORMIDAD DEL HISTOGRAMA — un enunciado
sobre la familia compatible sola, sin comparacion con la libre y por lo tanto sin el 2^k.

Uso:  python3.13 verificar_TD_histograma.py
"""
import itertools
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, pc

K, NPL, MIN_CORES = 5, 25, 100


def instancia(adj, m, a, b, c, rng, w):
    """Devuelve (err_identidad, tasa_max, piso, masa) para una plantilla y un J0 de peso w."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) in (0, len(U0)):
        return None
    J0 = tuple(rng.sample(U0, w))
    J0m = 0
    for u in J0:
        J0m |= 1 << u
    Omega = [v for v in U0 if v not in J0]
    estr = {}
    for resto in itertools.combinations(Omega, K - w):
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
    cores = estr[max(estr, key=lambda z: len(estr[z]))]
    if len(cores) < MIN_CORES:
        return None

    # histograma H sobre rho en {0,1}^{w+2}: (pi_u para u en J0, p_a, p_b)
    H = {}
    for (F, Fm, Pi) in cores:
        idx = {u: i for i, u in enumerate(F)}
        for (pis, pa, pb, q) in Pi:
            rho = tuple(pis[idx[u]] for u in J0) + (pa, pb)
            H[rho] = H.get(rho, 0) + 1
    masa = sum(H.values())

    # C_J directo y via H, para todo J subset de J0 u {a,b}
    err = 0.0
    tasas = []
    tasas_J0 = []      # J contenido en las coordenadas de J0 (excluye a,b)
    coords = list(range(w + 2))
    for r in range(1, w + 3):
        for Jsub in itertools.combinations(coords, r):
            # via H
            viaH = sum(((-1) ** sum(rho[i] for i in Jsub)) * n for rho, n in H.items())
            # directo: sumar sobre cores el signo por perfil
            directo = 0
            for (F, Fm, Pi) in cores:
                idx = {u: i for i, u in enumerate(F)}
                for (pis, pa, pb, q) in Pi:
                    rho = tuple(pis[idx[u]] for u in J0) + (pa, pb)
                    directo += (-1) ** sum(rho[i] for i in Jsub)
            err = max(err, abs(viaH - directo))
            tasas.append(abs(viaH) / masa)
            if all(i < w for i in Jsub):
                tasas_J0.append(abs(viaH) / masa)
    piso = 1.0 / (masa ** 0.5)
    tmax = max(tasas)
    return err, tmax, piso, masa, len(cores), (max(tasas_J0) if tasas_J0 else 0.0)


def corrida(nombre, adj, m, seed, w=1):
    rng = random.Random(seed)
    errs, tas, pis, mas, t0 = [], [], [], [], []
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        r = instancia(adj, m, pl[0], pl[1], pl[2], rng, w)
        if r:
            errs.append(r[0]); tas.append(r[1]); pis.append(r[2]); mas.append(r[3])
            t0.append(r[5])
    if not tas:
        print(f"{nombre:14s} m={m} sin instancias")
        return
    tas.sort(); pis.sort()
    kk = K - w
    tasa_vert = [t ** (1.0 / kk) for t in tas]
    piso_vert = [p ** (1.0 / kk) for p in pis]
    ok = sum(1 for t in tasa_vert if t <= 0.947) / len(tasa_vert)
    print(f"{nombre:14s} m={m} n={len(tas):3d} masa_med={sorted(mas)[len(mas)//2]:6d} | "
          f"sesgo med={tas[len(tas)//2]:.5f} piso={pis[len(pis)//2]:.5f} "
          f"razon={tas[len(tas)//2]/pis[len(pis)//2]:.2f} | "
          f"tasa/vertice med={sorted(tasa_vert)[len(tasa_vert)//2]:.4f} "
          f"(piso {sorted(piso_vert)[len(piso_vert)//2]:.4f}) N2={100*ok:5.1f}% | "
          f"err_id={max(errs):.0f}")
    t0.sort()
    tv0 = [t ** (1.0 / kk) for t in t0]
    ok0 = sum(1 for t in tv0 if t <= 0.947) / len(tv0)
    print(f"{'':14s}      SOLO coords de J0 (sin a,b): sesgo med={t0[len(t0)//2]:.5f} "
          f"razon/piso={t0[len(t0)//2]/pis[len(pis)//2]:.2f} "
          f"tasa/vertice={sorted(tv0)[len(tv0)//2]:.4f}  N2={100*ok0:5.1f}%")


if __name__ == "__main__":
    print("N1 identidad · N2 tasa <= 0.947 · N3 piso · N4 control\n")
    for m in (28, 32, 36):
        corrida("G(m,1/2)", gnp(m, 300 + m), m, 300 + m)
    corrida("spread(32)", spread_host(32, 7), 32, 401)
    corrida("spread(36)", spread_host(36, 11), 36, 402)
    print("\n--- N4 CONTROL ---")
    for m in (28, 32):
        corrida("twin", twin_host(m, 13), m, 500 + m)
