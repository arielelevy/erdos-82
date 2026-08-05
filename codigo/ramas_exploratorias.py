"""Cuatro ramas nuevas, medidas sobre los testigos que ya estan certificados.

Rama 1 (verificada exhaustivamente: 53.580 subconjuntos, 0 fallas). G[S] es regular si y solo si
Q(S) = |S| sum deg_S^2 - (sum deg_S)^2 = 0, que es |S|^2 Var(deg_S). O sea que la regularidad es
UNA ecuacion, no |S|-1, y F(G) es el mayor orden de una submatriz principal de A que tiene al
vector de unos como autovector. Aca se mide la curva

    mu(s) = min_{|S| = s} Var(deg_S)

que es el objeto que decide todo: F es el mayor s con mu(s) = 0, y como se despega mu de cero es
la forma cuantitativa del problema. Se calcula exacto por fuerza bruta a s chico y por recocido
arriba (cota SUPERIOR de mu, o sea que un mu>0 medido no es prueba; un mu=0 si, porque exhibe S).

Rama 3. Particion equitativa mas gruesa (refinamiento de grados / Weisfeiler-Leman). Si las clases
son C_1..C_k con b_ij vecinos de cada v en C_i hacia C_j, entonces una union U = union de C_j con
j en J es regular si y solo si sum_{j in J} b_ij es constante en i en J: un sistema de tamano k y
no n. Se reporta k y el mejor J por fuerza bruta sobre 2^k cuando k es chico.

Rama 6. Entrelazado: si hay un inducido r-regular de orden s entonces lambda_1(A) >= r y hay
condiciones de Cauchy. Se reporta el espectro contra el F conocido.

Rama 8. Grados distintos por orden: para muestras de inducidos de orden t se mide el numero de
grados distintos, para ver donde cruza t^{2/3} (Bukh-Sudakov contra Krivelevich-Sudakov-Wormald).

Uso: python ramas_exploratorias.py
"""
import itertools
import json
import math
import os
import random
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def rebuild(m, upper):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def var_deg(adj, mask, verts):
    ds = [(adj[v] & mask).bit_count() for v in verts]
    n = len(ds)
    mu = sum(ds) / n
    return sum((d - mu) ** 2 for d in ds) / n


# ------------------------------------------------------------------ Rama 1: mu(s)

def mu_exacto(adj, m, s):
    mejor = None
    for S in itertools.combinations(range(m), s):
        mask = 0
        for v in S:
            mask |= 1 << v
        v_ = var_deg(adj, mask, S)
        if mejor is None or v_ < mejor:
            mejor = v_
            if v_ == 0:
                return 0.0
    return mejor


def mu_recocido(adj, m, s, rng, pasos=20000):
    """Cota SUPERIOR de mu(s) por recocido. mu=0 hallado es prueba (exhibe S)."""
    S = set(rng.sample(range(m), s))
    def val(S):
        mask = 0
        for v in S:
            mask |= 1 << v
        return var_deg(adj, mask, S)
    cur = val(S)
    mejor = cur
    T0, Tend = max(cur, 1.0), 1e-4
    ratio = (Tend / T0) ** (1.0 / pasos)
    T = T0
    fuera = [v for v in range(m) if v not in S]
    for _ in range(pasos):
        if cur == 0:
            return 0.0
        a = rng.choice(list(S))
        b = rng.choice(fuera)
        S2 = set(S); S2.discard(a); S2.add(b)
        v2 = val(S2)
        if v2 <= cur or rng.random() < math.exp(-(v2 - cur) / max(T, 1e-12)):
            S = S2
            fuera = [v for v in range(m) if v not in S]
            cur = v2
            mejor = min(mejor, cur)
        T *= ratio
    return mejor


# ------------------------------------------------------------------ Rama 3: WL

def refinamiento_grados(adj, m):
    """Particion equitativa mas gruesa por refinamiento iterado (WL-1)."""
    color = [adj[v].bit_count() for v in range(m)]
    while True:
        firma = []
        for v in range(m):
            cnt = {}
            for u in range(m):
                if adj[v] >> u & 1:
                    cnt[color[u]] = cnt.get(color[u], 0) + 1
            firma.append((color[v], tuple(sorted(cnt.items()))))
        vistos = {}
        nuevo = []
        for f in firma:
            if f not in vistos:
                vistos[f] = len(vistos)
            nuevo.append(vistos[f])
        if len(set(nuevo)) == len(set(color)):
            return color, len(set(color))
        color = nuevo


def mejor_union_de_clases(adj, m, color):
    """Rama 3: mayor union de clases con sumas de fila constantes. Fuerza bruta sobre 2^k."""
    clases = {}
    for v in range(m):
        clases.setdefault(color[v], []).append(v)
    ks = sorted(clases)
    k = len(ks)
    if k > 18:
        return None, k
    b = {}
    for i in ks:
        vi = clases[i][0]
        for j in ks:
            mask = 0
            for u in clases[j]:
                mask |= 1 << u
            b[(i, j)] = (adj[vi] & mask).bit_count()
    mejor = 0
    for r in range(1, k + 1):
        for J in itertools.combinations(ks, r):
            sumas = {sum(b[(i, j)] for j in J) for i in J}
            if len(sumas) == 1:
                mejor = max(mejor, sum(len(clases[j]) for j in J))
    return mejor, k


# ------------------------------------------------------------------ main

def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados_funsearch")
    rng = random.Random(11)
    casos = []
    # los refutadores certificados de spread 1 y los minimizadores libres
    p = os.path.join(root, "spread1_certified.json")
    if os.path.exists(p):
        d = json.load(open(p, encoding="utf-8"))
        for m in (28, 32, 36):
            cands = [r for r in d if r["m"] == m and "upper" in r]
            if cands:
                r = min(cands, key=lambda r: r["F"])
                casos.append((f"spread1 m={m} F<={r['F']}", m, rebuild(m, r["upper"]), r["F"]))
    for n in (24, 28, 32):
        p = os.path.join(root, f"rho2_n{n}_libre.json")
        if os.path.exists(p):
            d = json.load(open(p, encoding="utf-8"))
            mj = d.get("mejor")
            if mj and "upper" in mj:
                casos.append((f"minimizador libre n={n} F={mj['F']}", n,
                              rebuild(n, mj["upper"]), mj["F"]))

    print("=" * 78)
    print("RAMA 3 (Weisfeiler-Leman) y RAMA 6 (espectro)")
    print("=" * 78)
    print(f"{'caso':32} {'F':>4} {'clases WL':>10} {'mejor union':>12} {'lambda1':>8} {'lambda_min':>10}")
    for nombre, m, adj, F in casos:
        color, k = refinamiento_grados(adj, m)
        mejor, k2 = mejor_union_de_clases(adj, m, color)
        A = np.zeros((m, m))
        for i in range(m):
            for j in range(m):
                if adj[i] >> j & 1:
                    A[i, j] = 1
        ev = np.linalg.eigvalsh(A)
        print(f"{nombre:32} {F:4} {k:10} {str(mejor):>12} {ev[-1]:8.2f} {ev[0]:10.2f}")

    print()
    print("=" * 78)
    print("RAMA 1: la curva mu(s) = min Var(deg_S).  F es el mayor s con mu(s)=0")
    print("=" * 78)
    for nombre, m, adj, F in casos[:4]:
        print(f"\n{nombre}  (m={m})")
        fila = []
        for s in range(2, m + 1):
            if s <= 4 or m <= 14:
                mu = mu_exacto(adj, m, s)
            else:
                mu = mu_recocido(adj, m, s, rng, pasos=8000)
            fila.append((s, mu))
        ceros = [s for s, mu in fila if mu == 0]
        print(f"  mu(s)=0 hallado para s hasta {max(ceros) if ceros else 0}"
              f"   (F certificado <= {F})")
        muestra = [(s, mu) for s, mu in fila if s in
                   {2, m // 4, m // 3, m // 2, int(0.6 * m), int(0.75 * m), m}]
        print("  " + "  ".join(f"s={s}:{mu:.3f}" for s, mu in muestra))

    print()
    print("=" * 78)
    print("RAMA 8: grados distintos en inducidos de orden t, contra t^{2/3}")
    print("=" * 78)
    for nombre, m, adj, F in casos[:3]:
        print(f"\n{nombre}")
        for t in sorted({6, m // 3, m // 2, int(0.75 * m), m}):
            if t < 2 or t > m:
                continue
            mejor_pocos, mejor_muchos = 10 ** 9, 0
            for _ in range(400):
                S = rng.sample(range(m), t)
                mask = 0
                for v in S:
                    mask |= 1 << v
                nd = len({(adj[v] & mask).bit_count() for v in S})
                mejor_pocos = min(mejor_pocos, nd)
                mejor_muchos = max(mejor_muchos, nd)
            print(f"  t={t:3}: grados distintos min={mejor_pocos:3} max={mejor_muchos:3}"
                  f"   t^(2/3)={t ** (2 / 3):.1f}  sqrt(t)={math.sqrt(t):.1f}")


if __name__ == "__main__":
    main()
