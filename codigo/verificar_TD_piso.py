# -*- coding: utf-8 -*-
"""(TD-eta'): separar el SESGO VERDADERO del PISO DE FLUCTUACION.

En verificar_TD_clases.py las clases tenian 5-10 cores, asi que |S(D)|/|D| medido
(0.72-0.80 al elevar a 1/(k-w)) era exactamente el piso |D|^{-1/2}: la medicion no
distinguia "sin sesgo" de "sesgo chico". Aca se sube la escala hasta que |D| ~ 100-1000
y se compara el sesgo medido CONTRA el piso.

Lo que decide: si al crecer m el sesgo medido SIGUE al piso (razon medido/piso ~ 1), el
sesgo verdadero del caracter sobre la clase de grados es cero a la precision alcanzable,
y (TD-eta') vale con cualquier vara constante. Si se separa del piso, hay alineacion
sistematica y el precio hay que pagarlo.

CRITERIO FIJADO ANTES DE MEDIR (2026-08-09):
  G1  razon medido/piso: mediana <= 2.0 en hosts sanos (sin alineacion sistematica).
  G2  tasa (|S|/|D|)^{1/(k-w)} <= 0.947 en >= 95% de las clases con |D| >= 100.
  G3  CONTROL twin: razon >> 2 (el instrumento discrimina).
  G4  ESCALAMIENTO (el decisivo): el sesgo medido debe BAJAR al crecer m siguiendo al
      piso. Se compara la pendiente de log(sesgo) contra log(piso) en m = 32,36,40:
      razon de pendientes en [0.7, 1.3] => sigue al piso.

Uso:  python3.13 verificar_TD_piso.py     (lento: correr en segundo plano)
"""
import itertools
import json
import random
import sys
from math import sqrt, log

sys.path.insert(0, ".")
from verificar_TD_cierre import gnp, spread_host, twin_host, perfiles, plantilla, chi, pc

K = 5
W = 1
NPL = 10
MIN_D = 100


def clases_grandes(adj, m, a, b, c, rng):
    U0 = [v for v in range(m) if v not in (a, b, c)]
    Dm = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
    if pc(Dm) in (0, len(U0)):
        return []
    J0 = tuple(rng.sample(U0, W))
    J0m = 0
    for u in J0:
        J0m |= 1 << u
    Jp = J0m | (1 << a)          # W = 1 impar -> J' = J0 u {a}
    Omega = [v for v in U0 if v not in J0]
    chis = {v: chi(adj, v, Jp) for v in Omega}
    estr = {}
    for resto in itertools.combinations(Omega, K - W):
        Fm = J0m
        for u in resto:
            Fm |= 1 << u
        F = J0 + resto
        Pi = perfiles(adj, F, Fm, a, b)
        if not Pi:
            continue
        estr.setdefault(pc(Fm & Dm), []).append((F, Fm, resto, Pi))
    if not estr:
        return []
    cores = estr[max(estr, key=lambda z: len(estr[z]))]
    cl = {}
    for (F, Fm, resto, Pi) in cores:
        q = Pi[0][3]
        firma = tuple(sorted(pc(adj[u] & Fm) + ((adj[u] >> a) & 1) + ((adj[u] >> b) & 1)
                             for u in F))
        s = 1
        for u in resto:
            s *= chis[u]
        cl.setdefault((firma, q), []).append(s)
    return [v for v in cl.values() if len(v) >= MIN_D]


def corrida(nombre, adj, m, seed):
    rng = random.Random(seed)
    filas = []
    for _ in range(NPL):
        pl = plantilla(adj, m, rng)
        if pl is None:
            continue
        for v in clases_grandes(adj, m, pl[0], pl[1], pl[2], rng):
            nD = len(v)
            ses = abs(sum(v)) / nD
            piso = 1.0 / sqrt(nD)
            filas.append(dict(nD=nD, sesgo=ses, piso=piso,
                              razon=ses / piso if piso else 0.0,
                              tasa=ses ** (1.0 / (K - W)) if ses > 0 else 0.0))
    if not filas:
        print(f"{nombre:18s} m={m} sin clases con |D| >= {MIN_D}", flush=True)
        return None
    filas.sort(key=lambda f: f["razon"])
    med_raz = filas[len(filas) // 2]["razon"]
    med_ses = sorted(f["sesgo"] for f in filas)[len(filas) // 2]
    med_pis = sorted(f["piso"] for f in filas)[len(filas) // 2]
    med_nD = sorted(f["nD"] for f in filas)[len(filas) // 2]
    tasas = sorted(f["tasa"] for f in filas)
    okG2 = sum(1 for t in tasas if t <= 0.947) / len(tasas)
    print(f"{nombre:18s} m={m} clases={len(filas):4d} |D|med={med_nD:5d} | "
          f"sesgo={med_ses:.4f} piso={med_pis:.4f} razon={med_raz:.2f} | "
          f"tasa med={tasas[len(tasas)//2]:.4f} max={tasas[-1]:.4f} "
          f"G2={100*okG2:5.1f}%", flush=True)
    return dict(host=nombre, m=m, nclases=len(filas), nD=med_nD, sesgo=med_ses,
                piso=med_pis, razon=med_raz, tasa=tasas[len(tasas) // 2], G2=okG2)


if __name__ == "__main__":
    print(f"k={K}, w={W}, MIN_D={MIN_D}, {NPL} plantillas/host\n", flush=True)
    res = []
    for m in (32, 36, 40):
        res.append(corrida("G(m,1/2)", gnp(m, 900 + m), m, 900 + m))
    res.append(corrida("spread", spread_host(36, 7), 36, 951))
    print("\n--- CONTROL (gemelos) ---", flush=True)
    for m in (32, 36):
        res.append(corrida("twin", twin_host(m, 17), m, 970 + m))
    res = [r for r in res if r]
    # G4: escalamiento sobre G(m,1/2)
    g = [r for r in res if r["host"] == "G(m,1/2)"]
    if len(g) >= 2:
        ds = log(g[-1]["sesgo"] / g[0]["sesgo"])
        dp = log(g[-1]["piso"] / g[0]["piso"])
        print(f"\nG4 escalamiento m={g[0]['m']}->{g[-1]['m']}: "
              f"dlog(sesgo)={ds:+.3f}  dlog(piso)={dp:+.3f}  "
              f"razon={ds/dp if dp else float('nan'):.2f} "
              f"{'SIGUE AL PISO' if dp and 0.7 <= ds/dp <= 1.3 else 'NO sigue'}", flush=True)
    json.dump(res, open("resultados_funsearch/TD_piso.json", "w"), indent=1)
