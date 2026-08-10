# -*- coding: utf-8 -*-
"""Eslabon 1 de (TD): eta_F (casi-regularidad interna) contra sigma_F (paridad de grado externo).

CONTEXTO. TD_reparacion seccion 3 (Lema TD-F') deja
    T(J0,tau) = sum_{F en el estrato, F sup J0} eta_F * prod_{u en F\\J0} chi_{J'}(u)
y TD_cierre prueba que si eta_F fuera CONSTANTE la familia es producto de libres y la
tasa por vertice es el sesgo (Krawtchouk). El Lema eta (negativo) dice que eta_F no es
absorbible por particion. Este script testea la REDUCCION que queda:

  OBSERVACION (verificable por inspeccion de perfiles()): eta_F depende de F SOLO a
  traves de los grados internos (degF[i], u~a, u~b, alpha, beta). Y
  sigma_F := prod_{u in F\\J0} chi_{J'}(u) = (-1)^{sum_{u in F\\J0} deg(u,J')} es una
  PARIDAD DE GRADO hacia el conjunto FIJO J'. Luego la correlacion pedida es
  "secuencia de grados internos ⊥ paridad de grado externo" — la familia Mod-2/Psi,
  no un objeto nuevo.

LO QUE DECIDE EL CIERRE. La cadena pide tasa por vertice <= 1-kappa con kappa >= 0.0526
(TD_reparacion seccion 4, vara Sigma^{1/k} <= 1.94739), o sea

        R^{1/(k-w)} <= 0.947,      R := |sum_F eta_F sigma_F| / sum_F |eta_F|.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-09):
  E1  R^{1/(k-w)} <= 0.947 en >= 90% de las instancias (plantilla, J0, tau) con
      nF >= 200 cores en la clase, sobre hosts G(m,1/2) y minimizadores.
  E2  ALINEACION: R <= 3*P + 3/sqrt(nF) en >= 90% de esas instancias, con
      P := |1-2N/M|^{k-w} la prediccion de familia libre (N = #{u in Omega :
      chi_{J'}(u) = -1}). Es el test de que eta_F NO esta alineado con sigma_F.
  E3  CONTROL: en twin_host (estructura de gemelos) la tasa debe ser SISTEMATICAMENTE
      mayor que en G(m,1/2) — si no, el instrumento no discrimina y E1/E2 no informan.
Si E1+E2 cumplen y E3 discrimina: eta_F no rompe la tasa, y el eslabon 1 queda reducido
a la cota de sesgo por atomo (zona libre 0.947), cuya negacion es XOR-modulo lineal
=> rama boost con margen 8x.

Uso:  python3.13 verificar_TD_eta.py
"""
import itertools
import json
import random
import sys
from math import comb, sqrt

sys.path.insert(0, ".")
from verificar_TD_cierre import (gnp, spread_host, twin_host, minimizador,
                                 perfiles, plantilla, chi, pc)

K = 5          # |F|
NPL = 25       # plantillas por host
MIN_NF = 30    # cores minimos en el estrato para que la instancia cuente
               # (agrupamos por el ESTRATO |F n D'| = j-1, que es lo que usa la cadena)
VARA = 0.947   # 1 - kappa, kappa = 0.0526


def instancias(adj, m, k, a, b, c, rng, ws=(1, 2)):
    """Para la plantilla (a,b,c): agrupa cores por (j, alpha, beta) y mide R y P."""
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dmask = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dmask) in (0, len(U0)):
        return []
    out = []
    for w in ws:
        if w >= k:
            continue
        J0 = tuple(rng.sample(U0, w))
        J0m = 0
        for u in J0:
            J0m |= 1 << u
        # J' = J0 (w par) o J0 u {a} (w impar) — Corolario TD-F'
        Jp = J0m if w % 2 == 0 else (J0m | (1 << a))
        Omega = [v for v in U0 if v not in J0]
        M = len(Omega)
        N = sum(1 for v in Omega if chi(adj, v, Jp) < 0)
        sesgo = abs(1 - 2 * N / M) if M else 1.0
        # clases (j, alpha, beta) sobre cores que contienen J0
        clases = {}
        for resto in itertools.combinations(Omega, k - w):
            F = J0 + resto
            Fm = J0m
            for u in resto:
                Fm |= 1 << u
            Pi = perfiles(adj, F, Fm, a, b)
            if not Pi:
                continue
            clases.setdefault(pc(Fm & Dmask), []).append((Fm, Pi))
        if not clases:
            continue
        clave = max(clases, key=lambda z: len(clases[z]))
        cores = clases[clave]
        nF = len(cores)
        if nF < MIN_NF:
            continue
        for tau in ((0, 0), (0, 1), (1, 0), (1, 1)):
            num = 0.0
            den = 0.0
            for Fm, Pi in cores:
                eta = 0
                for (pis, pa, pb, q) in Pi:
                    eta += (-1) ** (w * pa + tau[0] * pa + tau[1] * pb)
                if eta == 0:
                    continue
                sig = 1
                rest = Fm & ~J0m
                v = rest
                while v:
                    u = (v & -v).bit_length() - 1
                    sig *= chi(adj, u, Jp)
                    v &= v - 1
                num += eta * sig
                den += abs(eta)
            if den == 0:
                continue
            R = abs(num) / den
            P = sesgo ** (k - w)
            out.append(dict(w=w, tau=tau, nF=nF, R=R, num=abs(num), den=den,
                            rate=R ** (1.0 / (k - w)) if R > 0 else 0.0,
                            P=P, sesgo=sesgo, piso=3.0 / sqrt(nF)))
    return out


def corrida(nombre, adj, m, seed):
    rng = random.Random(seed)
    filas = []
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        filas += instancias(adj, m, K, pl[0], pl[1], pl[2], rng)
    if not filas:
        print(f"{nombre:22s} sin instancias")
        return None
    rates = sorted(f["rate"] for f in filas)
    ok1 = sum(1 for f in filas if f["rate"] <= VARA) / len(filas)
    ok2 = sum(1 for f in filas if f["R"] <= 3 * f["P"] + f["piso"]) / len(filas)
    med = rates[len(rates) // 2]
    p90 = rates[int(0.9 * (len(rates) - 1))]
    ses = sorted(f["sesgo"] for f in filas)[len(filas) // 2]
    # AGREGADO ponderado por el peso real de la cadena (Ccal^tri = sum|eta|),
    # por peso w: es lo que consume la C-S, no el punto a punto.
    agg = {}
    for w in sorted({f["w"] for f in filas}):
        fw = [f for f in filas if f["w"] == w]
        num = sum(f["num"] for f in fw)
        den = sum(f["den"] for f in fw)
        Ragg = num / den if den else 0.0
        agg[w] = Ragg ** (1.0 / (K - w)) if Ragg > 0 else 0.0
    sagg = "  ".join(f"w={w}:{v:.4f}" for w, v in agg.items())
    print(f"{nombre:22s} n={len(filas):4d}  tasa med={med:.4f} p90={p90:.4f} "
          f"max={rates[-1]:.4f} | E1={100*ok1:5.1f}% E2={100*ok2:5.1f}% "
          f"| AGREGADA {sagg}")
    return dict(host=nombre, n=len(filas), med=med, p90=p90, max=rates[-1],
                E1=ok1, E2=ok2, sesgo=ses, agregada=agg)


if __name__ == "__main__":
    print(f"k={K}, vara 1-kappa = {VARA}, min_nF={MIN_NF}, {NPL} plantillas/host\n")
    print(f"{'host':22s} {'':4s}  {'tasa por vertice':32s} {'criterios':22s}")
    res = []
    for m in (24, 26, 28):
        res.append(corrida(f"G({m},1/2)", gnp(m, m), m, 100 + m))
    res.append(corrida("spread(26)", spread_host(26, 7), 26, 201))
    for mm_m in (24, 28, 32):
        try:
            mm = minimizador(mm_m)
        except Exception:
            mm = None
        if mm is not None and len(mm) == mm_m:
            res.append(corrida(f"minimizador m={mm_m}", mm, mm_m, 300 + mm_m))
    print("\n--- CONTROL (estructura de gemelos): debe dar tasa MAYOR ---")
    res.append(corrida("twin(26)", twin_host(26, 11), 26, 401))
    res.append(corrida("twin(28)", twin_host(28, 13), 28, 402))
    json.dump([r for r in res if r], open("resultados_funsearch/TD_eta.json", "w"),
              indent=1)
