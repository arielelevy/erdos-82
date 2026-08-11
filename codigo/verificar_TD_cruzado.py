# -*- coding: utf-8 -*-
"""¿E[s^2] ~ 0.03 es senal o es ruido del estimador? Test de medias cruzadas.

EL PROBLEMA. verificar_TD_curva.py mide E[s^2] muestreando ~600 cores compatibles y le
resta el piso 1/den. Si la varianza real del estimador fuera k veces mayor que 1/den, el
0.03 medido seria ruido y toda la lectura de deriva (rho -> 1) se caeria.

EL TEST, sin supuestos sobre la varianza. Se parte la muestra en DOS MITADES independientes
(alternando cores) y se calculan los sesgos CON SIGNO en cada una:

    cA = numA/denA ,   cB = numB/denB

El ruido de A no correlaciona con el de B, luego

    E[ cA * cB ]  =  s_true^2      (SIN piso, insesgado)

mientras que E[(|cA|+|cB|)/2)^2] arrastra el piso. Comparar los dos decide.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-11):
  X1  SENAL: E[cA*cB] >= 0.5 * E[s^2 corregido]  =>  el 0.03 es real y la lectura de
      deriva se sostiene.
  X2  RUIDO: |E[cA*cB]| <= 0.2 * E[s^2 corregido]  =>  era ruido del estimador; la
      alarma sobre (TD) se retira y hay que re-medir todo con este estimador.
  X3  CONTROL: en twin, E[cA*cB] debe ser grande (>= 0.2) — ahi el sesgo es real y
      conocido, asi que el test tiene que verlo.
  X4  COHERENCIA: la fraccion de plantillas con cA*cB > 0 debe ser >> 1/2 si hay senal
      (con ruido puro seria 1/2).

Uso:  python3.13 verificar_TD_cruzado.py [gnp|spread|twin]
"""
import random
import sys

sys.path.insert(0, ".")
from verificar_TD_curva import Host, plantilla, perfiles_local


def cruzado(H, a, b, c, rng, K, nsamp, ncomp_obj=600):
    """Sesgos con signo en dos mitades independientes del muestreo."""
    m = H.m
    u0 = rng.randrange(m)
    while u0 in (a, b, c):
        u0 = rng.randrange(m)
    eA, eB = {}, {}
    hechas = 0
    lado = 0
    while hechas < nsamp:
        for _ in range(2000):
            hechas += 1
            F = [u0]
            while len(F) < K:
                v = rng.randrange(m)
                if v in (a, b, c) or v in F:
                    continue
                F.append(v)
            Pi = perfiles_local(H, F, a, b)
            if not Pi:
                continue
            z = sum(1 for u in F if H.adj(a, u) != H.adj(c, u))
            lado ^= 1
            e = eA if lado else eB
            n_, d_ = e.get(z, (0, 0))
            for (pis, pa, pb, q) in Pi:
                n_ += (-1) ** pis[0]
                d_ += 1
            e[z] = (n_, d_)
        zs = set(eA) & set(eB)
        if zs and max(min(eA[z][1], eB[z][1]) for z in zs) >= ncomp_obj:
            break
    zs = set(eA) & set(eB)
    if not zs:
        return None
    z = max(zs, key=lambda t: min(eA[t][1], eB[t][1]))
    nA, dA = eA[z]
    nB, dB = eB[z]
    if min(dA, dB) < 250:
        return None
    cA, cB = nA / dA, nB / dB
    s2 = ((nA + nB) / (dA + dB)) ** 2
    piso = 1.0 / (dA + dB)
    return cA * cB, s2, piso


def celda(nombre, H, K, seed, npl, nsamp):
    rng = random.Random(seed * 1000 + K)
    xs, ss, ps = [], [], []
    intentos = 0
    while len(xs) < npl and intentos < npl * 10:
        intentos += 1
        pl = plantilla(H, rng)
        if pl is None:
            continue
        r = cruzado(H, pl[0], pl[1], pl[2], rng, K, nsamp)
        if r:
            xs.append(r[0])
            ss.append(r[1])
            ps.append(r[2])
    if len(xs) < 6:
        print(f"  {nombre:14s} k={K} n={len(xs)} insuficiente", flush=True)
        return
    n = len(xs)
    Ex = sum(xs) / n
    Es = sum(ss) / n
    Ep = sum(ps) / n
    Ec = Es - Ep
    pos = sum(1 for x in xs if x > 0) / n
    if Ec > 0 and Ex >= 0.5 * Ec:
        v = "X1 SENAL"
    elif abs(Ex) <= 0.2 * max(Ec, 1e-9):
        v = "X2 RUIDO"
    else:
        v = "gris"
    print(f"  {nombre:14s} k={K} n={n:2d} | E[cA*cB]={Ex:+.4f} | E[s2]={Es:.4f} "
          f"piso={Ep:.4f} corr={Ec:.4f} | ratio={Ex/Ec if Ec>0 else float('nan'):+.2f} "
          f"| frac(+)={100*pos:4.1f}% | {v}", flush=True)


if __name__ == "__main__":
    tipo = sys.argv[1] if len(sys.argv) > 1 else "gnp"
    print(f"host={tipo} | medias cruzadas: E[cA*cB] estima s^2 SIN piso", flush=True)
    print("X1 senal (>=0.5x) - X2 ruido (<=0.2x) - X3 control - X4 coherencia\n",
          flush=True)
    NPL = {3: 24, 4: 24, 5: 20, 6: 12}
    NSA = {3: 80000, 4: 160000, 5: 400000, 6: 1800000}
    for lg in (12, 14, 16, 18):
        K = int(round(0.52 * lg - 3))
        if K < 3:
            continue
        H = Host(1 << lg, 4000 + lg, tipo)
        celda(f"m=2^{lg} k={K}", H, K, 4000 + lg, NPL[K], NSA[K])
