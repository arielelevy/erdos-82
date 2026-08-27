"""(SW-2) mecanismo de switching monotono en sigma = e(N(v1),N(v2)): test por sub-fibra.

Modelo: exacto_w2 (k vertices, anclas am/bm, ventana de ancho 2). Sub-fibra: filas de
v1=0 y v2=1 FIJAS (=> N1, N2 conjuntos fijos), aristas libres = las internas a {2..k-1}.
Un 2-switch (borrar xy,uw; agregar xu,yw) preserva TODOS los grados => preserva compat
y la sub-fibra. sigma(G) = #pares ordenados (x,y) en N1 x N2, x != y, adyacentes.

Movimientos forward (ambos bajan sigma en EXACTAMENTE 2, por diseno):
  CASO I  (bloques): x,u en A = N1\\N2, y,w en B = N2\\N1; xy, uw aristas cruzadas;
          x!~u, y!~w; toggle: -xy -uw +xu +yw.
  CASO II (clique en D): x,y en D = N1 cap N2 adyacentes; u',w' en
          X' = V \\ (N1 u N2 u {0,1}) adyacentes; x!~u', y!~w'; toggle: -xy -u'w' +xu' +yw'.

CRITERIOS, FIJADOS ANTES DE CORRER
 (SW2-T1) en toda sub-fibra con >= 100 grafos compat: fraccion{densidad >= 0.9} <= 1/2
          (la forma DEBIL de (SW-2), que es la que consume el lema de fibras con
          C = k^{O(1)}). Se reporta ademas el cociente por nivel en el rango alto.
 (SW2-T2) entre los compat del decil superior de sigma: fraccion con CERO movimientos
          (caso I + caso II) se reporta; el mecanismo predice ~0 en sub-fibras
          casi-regulares (aca el ancho es 2: siempre casi-regular).
 (SW2-T3) sanidad del diseno: TODO movimiento ejecutado cae en un grafo compat de la
          MISMA sub-fibra con sigma' = sigma - 2. 0 violaciones permitidas.
"""

import itertools
import random

random.seed(82)


def compat(k, deg, am, bm):
    alpha = bin(am).count("1")
    beta = bin(bm).count("1")
    for pa in (0, 1):
        pb = alpha - beta + pa
        if pb not in (0, 1):
            continue
        q = alpha + pa
        s = 0
        ok = True
        for i in range(k):
            ti = q + 1 - (deg[i] + ((am >> i) & 1) + ((bm >> i) & 1))
            if ti != 0 and ti != 1:
                ok = False
                break
            s += ti
        if ok and s + pa + pb == q + 1:
            return True
    return False


def run_k(k, n_anchor_draws, n_subfibras_por_ancla, verbose_fibras=3):
    libres = [(i, j) for i in range(2, k) for j in range(i + 1, k)]
    nlib = len(libres)
    t3_viol = 0
    t1_fail = 0
    fibras_ok = 0
    peor_frac_exc = 0.0
    peor_frac_sin_mov = 0.0
    reportadas = 0
    for draw in range(n_anchor_draws):
        am = random.getrandbits(k)
        bm = random.getrandbits(k)
        for sf in range(n_subfibras_por_ancla):
            row0 = random.getrandbits(k - 1)          # bits j=1..k-1 (arista (0,j))
            row1 = random.getrandbits(k - 2)          # bits j=2..k-1 (arista (1,j))
            deg0 = bin(row0).count("1")
            deg1 = (row0 & 1) + bin(row1).count("1")
            N1 = frozenset(j for j in range(2, k) if (row0 >> (j - 1)) & 1)
            N2 = frozenset(j for j in range(2, k) if (row1 >> (j - 2)) & 1)
            if not N1 or not N2:
                continue
            A = N1 - N2
            B = N2 - N1
            D = N1 & N2
            Xp = frozenset(range(2, k)) - N1 - N2
            cruzadas = [(x, y) for x in N1 for y in N2 if x != y]
            if not cruzadas:
                continue
            # enumerar la sub-fibra
            compat_graphs = []   # (frozenset aristas libres, sigma)
            for E in range(1 << nlib):
                deg = [0] * k
                deg[0] = deg0
                deg[1] = deg1
                adj = [0] * k
                for j in range(2, k):
                    r0 = (row0 >> (j - 1)) & 1
                    r1 = (row1 >> (j - 2)) & 1
                    deg[j] = r0 + r1
                    if r0:
                        adj[0] |= 1 << j
                        adj[j] |= 1
                    if r1:
                        adj[1] |= 1 << j
                        adj[j] |= 2
                if row0 & 1:
                    deg[1] += 0  # ya contado en deg1; adj:
                    adj[0] |= 2
                    adj[1] |= 1
                for n, (i, j) in enumerate(libres):
                    if (E >> n) & 1:
                        deg[i] += 1
                        deg[j] += 1
                        adj[i] |= 1 << j
                        adj[j] |= 1 << i
                if not compat(k, deg, am, bm):
                    continue
                sigma = sum(1 for (x, y) in cruzadas if (adj[x] >> y) & 1)
                compat_graphs.append((E, sigma, tuple(adj)))
            n_comp = len(compat_graphs)
            if n_comp < 100:
                continue
            fibras_ok += 1
            sig_max_teo = len(cruzadas)
            # ---- T1: fraccion excepcional (densidad >= 0.9) y niveles ----
            sigmas = sorted(s for (_, s, _) in compat_graphs)
            frac_exc = sum(1 for s in sigmas if s >= 0.9 * sig_max_teo) / n_comp
            peor_frac_exc = max(peor_frac_exc, frac_exc)
            if frac_exc > 0.5:
                t1_fail += 1
            # ---- T2 + T3: movimientos en el decil superior ----
            corte = sigmas[int(0.9 * n_comp)] if n_comp >= 10 else sigmas[-1]
            comp_set = {E for (E, _, _) in compat_graphs}
            sig_de = {E: s for (E, s, _) in compat_graphs}
            idx = {p: n for n, p in enumerate(libres)}

            def arista(adj, x, y):
                return (adj[x] >> y) & 1

            sin_mov = 0
            tope = 0
            for (E, s, adj) in compat_graphs:
                if s < corte or s == 0:
                    continue
                tope += 1
                movs = []
                # CASO I
                crossAB = [(x, y) for x in A for y in B if arista(adj, x, y)]
                for (x, y), (u, w) in itertools.permutations(crossAB, 2):
                    if x == u or y == w:
                        continue
                    if arista(adj, x, u) or arista(adj, y, w):
                        continue
                    movs.append(((x, y), (u, w), (min(x, u), max(x, u)),
                                 (min(y, w), max(y, w))))
                    if len(movs) >= 1:
                        break
                # CASO II
                if not movs:
                    dint = [(x, y) for x in D for y in D if x < y and arista(adj, x, y)]
                    xint = [(u, w) for u in Xp for w in Xp if u < w and arista(adj, u, w)]
                    for (x, y) in dint:
                        for (u, w) in xint:
                            for (uu, ww) in ((u, w), (w, u)):
                                if arista(adj, x, uu) or arista(adj, y, ww):
                                    continue
                                movs.append(((x, y), (uu, ww) if uu < ww else (ww, uu),
                                             (min(x, uu), max(x, uu)),
                                             (min(y, ww), max(y, ww))))
                                break
                            if movs:
                                break
                        if movs:
                            break
                if not movs:
                    sin_mov += 1
                    continue
                # T3: ejecutar el primero y verificar
                (px, pyy, add1, add2) = movs[0]
                e1 = idx[(min(px), max(px))]
                e2 = idx[(min(pyy), max(pyy))]
                a1 = idx[add1]
                a2 = idx[add2]
                E2 = E ^ (1 << e1) ^ (1 << e2) ^ (1 << a1) ^ (1 << a2)
                if E2 not in comp_set or sig_de[E2] != s - 2:
                    t3_viol += 1
            if tope:
                peor_frac_sin_mov = max(peor_frac_sin_mov, sin_mov / tope)
            if reportadas < verbose_fibras:
                reportadas += 1
                # cociente por nivel en el rango alto
                from collections import Counter
                cn = Counter(sigmas)
                tops = sorted(cn)[-4:]
                niveles = "  ".join(f"n[{s}]={cn[s]}" for s in tops)
                print(f"  fibra ejemplo: |N1|={len(N1)} |N2|={len(N2)} |D|={len(D)} "
                      f"compat={n_comp} sig_max_teo={sig_max_teo} frac_exc={frac_exc:.3f} "
                      f"sin_mov_decil={sin_mov}/{tope}  niveles altos: {niveles}")
    print(f"k={k}: fibras con >=100 compat: {fibras_ok}")
    print(f"  (SW2-T1) fibras con frac_exc > 1/2: {t1_fail}   peor frac_exc = {peor_frac_exc:.3f}")
    print(f"  (SW2-T2) peor fraccion sin movimiento en decil superior = {peor_frac_sin_mov:.3f}")
    print(f"  (SW2-T3) violaciones de sigma'=sigma-2 o salida de la clase: {t3_viol}")


def main():
    print("== (SW-2) switching monotono: k=7 y k=9, sub-fibras muestreadas ==")
    run_k(7, n_anchor_draws=6, n_subfibras_por_ancla=40)
    print()
    run_k(9, n_anchor_draws=3, n_subfibras_por_ancla=8)


if __name__ == "__main__":
    main()
