"""SWITCHINGS: la CAIDA por paso — el parametro que decide el caso debil.

DE DONDE VIENE. R1_switch_dp midio la escalera optima y da UN paso con rho_esc = 0,27-0,73
(y bajando en y). Pero ese paso unico usa fpos(j -> 0): "una fraccion de L_j tiene un swap
que aterriza EXACTO en regular", que es un enunciado local FUERTE. El enunciado que el repo
tiene con forma cerrada (C4, lambda_k) es el DEBIL: "existe un swap que baja phi
ESTRICTAMENTE". Con el debil la escalera tiene que bajar de a poco, y entonces:

    presupuesto  =  log C(m,y)              (la masa disponible)
    precio/paso  =  log bmax <= log grado   (lo que cobra cada switching)
    pasos que se pueden pagar  =  log C(m,y) / log grado
    pasos que hacen falta      =  phi_tipico / caida_por_paso

y con phi_tipico ~ y^2/4 y caida ~ Theta(y) las dos cuentas dan Theta(y): LA CONSTANTE
DECIDE. Este script mide la caida y devuelve el cociente hacen_falta/se_pueden_pagar.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (E-1) CONTROL: caida(S) >= 0 por construccion, y en L_0 tiene que valer 0 (no hay nivel
       mas bajo). Si sale otra cosa, el enumerador esta roto.
 (E-2) VEREDICTO: cociente = pasos_necesarios / pasos_pagables. La ruta vive si el
       cociente es < 1 y NO crece con y; muere si crece hacia 1. Se mide y = 4..8.
 (E-3) CONTROL DE PODER: la caida promedio tiene que crecer con y (el rango de phi crece
       como y^2). Si saliera plana en y, el modelo phi_tipico/caida esta mal planteado
       y el cociente no se puede leer.
 (E-4) Se reporta ademas la fraccion de L_j SIN ninguna bajada (las trampas) por nivel:
       el switching no las necesita, pero si esa fraccion -> 1 en el nivel tipico, la
       suma del switching se apoya en una minoria y hay que decirlo.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import random
import sys
import time
from itertools import combinations


def gnp(m, rng):
    a = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                a[i] |= 1 << j
                a[j] |= 1 << i
    return a


def phi(degs, y):
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    return min(sum((d - r) ** 2 for d in degs) for r in rs)


def degs_de(a, S):
    mask = 0
    for v in S:
        mask |= 1 << v
    return [(a[v] & mask).bit_count() for v in S]


def corre(a, m, y, k):
    t0 = time.time()
    todos = list(combinations(range(m), y))
    idx = {S: i for i, S in enumerate(todos)}
    ph = [phi(degs_de(a, S), y) for S in todos]
    niv = sorted(set(ph))
    masa = {j: 0 for j in niv}
    for p in ph:
        masa[p] += 1
    tot = len(todos)
    grado = math.comb(y, k) * math.comb(m - y, k)
    posic = list(range(y))

    sc = {j: 0 for j in niv}      # suma de caidas
    mc = {j: 0 for j in niv}      # max caida
    sin_b = {j: 0 for j in niv}   # #sets sin ninguna bajada
    for i, S in enumerate(todos):
        pS = ph[i]
        Sset = set(S)
        fuera = [w for w in range(m) if w not in Sset]
        mejor = pS
        for rem in combinations(posic, k):
            base = tuple(v for q, v in enumerate(S) if q not in rem)
            for add in combinations(fuera, k):
                pT = ph[idx[tuple(sorted(base + add))]]
                if pT < mejor:
                    mejor = pT
        c = pS - mejor
        sc[pS] += c
        if c > mc[pS]:
            mc[pS] = c
        if c == 0:
            sin_b[pS] += 1

    phi_med = sum(ph) / tot
    jpico = max(niv, key=lambda j: masa[j])
    # nivel tipico = la media; caida ahi (promedio ponderado sobre niveles cercanos a la media)
    cerca = [j for j in niv if abs(j - phi_med) <= 2]
    num = sum(sc[j] for j in cerca)
    den = sum(masa[j] for j in cerca)
    caida_tip = num / den if den else 0.0
    pagables = math.log(tot) / math.log(grado)
    necesarios = phi_med / caida_tip if caida_tip else float('inf')
    coc = necesarios / pagables

    print(f"\n{'='*100}")
    print(f"m={m} y={y} k={k}   C={tot}  grado={grado}  |L_0|={masa.get(0,0)}  "
          f"phi_medio={phi_med:.2f}  j_pico={jpico}  y^2/4={y*y/4:.1f}  "
          f"({time.time()-t0:.1f}s)")
    print(f"  (E-1) caida en L_0 = {sc.get(0,0)}  {'OK' if sc.get(0,0)==0 else 'ROTO'}")
    print(f"{'j':>4} {'|L_j|':>8} {'masa':>7} {'caida prom':>11} {'caida max':>10} "
          f"{'frac sin bajada':>16}")
    for j in niv:
        if masa[j] / tot >= 0.005 or j == 0:
            print(f"{j:>4} {masa[j]:>8} {masa[j]/tot:>7.4f} {sc[j]/masa[j]:>11.3f} "
                  f"{mc[j]:>10} {sin_b[j]/masa[j]:>16.4f}")
    print(f"  (E-2) caida en el nivel tipico ({phi_med:.1f}) = {caida_tip:.3f}   "
          f"pasos necesarios = {necesarios:.2f}   pagables = {pagables:.2f}   "
          f"COCIENTE = {coc:.4f}  {'VIVE' if coc < 1 else 'MUERE'}")
    return dict(m=m, y=y, k=k, C=tot, grado=grado, phi_med=phi_med, jpico=jpico,
                caida_tip=caida_tip, necesarios=necesarios, pagables=pagables, coc=coc,
                caida_prom={str(j): sc[j] / masa[j] for j in niv},
                frac_sin={str(j): sin_b[j] / masa[j] for j in niv},
                masa={str(j): masa[j] for j in niv})


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "switch_caida.json"
    confs = [(20, 4, 1), (20, 5, 1), (20, 6, 1), (20, 7, 1), (20, 8, 1),
             (16, 6, 1), (18, 6, 1), (22, 6, 1), (24, 6, 1),
             (16, 6, 2), (20, 6, 2)]
    res = []
    for (m, y, k) in confs:
        a = gnp(m, random.Random(82))
        res.append(corre(a, m, y, k))
        with open(salida, "w") as f:
            json.dump(res, f, indent=1)
        sys.stdout.flush()
    print("\n--- resumen (E-2)/(E-3) ---")
    for r in res:
        print(f"  m={r['m']:>3} y={r['y']} k={r['k']}  phi_med={r['phi_med']:>6.2f}  "
              f"caida={r['caida_tip']:>6.3f}  necesarios={r['necesarios']:>6.2f}  "
              f"pagables={r['pagables']:>5.2f}  cociente={r['coc']:.4f}")
    print(f"\nlisto -> {salida}")


if __name__ == "__main__":
    main()
