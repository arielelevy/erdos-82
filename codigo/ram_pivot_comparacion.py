"""Comparacion exacta: heat-bath con pivote vs 2-switch regular.

Un estado compatible de parametro q se levanta a un grafo (q+1)-regular
sobre F union {a,b,v}: se agrega la arista artificial ab y se conecta v con
el perfil de completacion. Actualizar x en F es un Curveball entre v y x.

CRITERIOS FIJADOS ANTES DE CORRER
---------------------------------
P1. Los 11060 estados de la componente (k,q)=(5,3) levantan a grafos
    4-regulares y el descenso recupera exactamente el estado original.
P2. En 500 aristas del 2-switch regular, el camino por Curveball con pivote
    tiene longitud a lo sumo 5.
P3. En esas mismas aristas, al filtrar fibras de masa < 2^(-0.75 k), al
    menos 95% conserva un camino de longitud a lo sumo 9.
P4. Todo 2-switch muestreado conserva la arista artificial ab y desciende a
    un estado compatible de la misma componente q.

DIAGNOSTICO EXHAUSTIVO FIJADO DESPUES DE P1--P4 Y ANTES DE CORRERLO
------------------------------------------------------------------
Q1. Toda arista distinta del 2-switch regular en la celda completa k=5,q=3
    tiene distancia a lo sumo 3 en el Curveball con pivote sin filtrar.
Q2. Toda esa misma familia tiene distancia a lo sumo 5 al filtrar fibras de
    masa < 2^(-0.75 k).

P2/P3 son detectores finitos para descubrir una simulacion local; no prueban
comparacion de gaps ni rapid mixing. La muestra y la seed son fijas.
"""

from __future__ import annotations

from collections import deque
import random

import numpy as np

from ram_heatbath_gap import estados_compatibles, perfil_estado


def pares_estado(k: int) -> list[tuple[int, int]]:
    return [(u, w) for u in range(k) for w in range(u + 1, k)]


def q_unico(code: int, k: int) -> int | None:
    qs = {p[0] for p in perfil_estado(code, k)[3]}
    return next(iter(qs)) if len(qs) == 1 else None


def lift(code: int, k: int, q: int) -> tuple[int, ...]:
    """Filas binarias de R sobre F,a,b,v."""
    n = k + 3
    a, b, v = k, k + 1, k + 2
    rows = [0] * n

    def add(i: int, j: int) -> None:
        rows[i] |= 1 << j
        rows[j] |= 1 << i

    pares = pares_estado(k)
    for bit, (i, j) in enumerate(pares):
        if (code >> bit) & 1:
            add(i, j)
    base = len(pares)
    aa = [(code >> (base + i)) & 1 for i in range(k)]
    bb = [(code >> (base + k + i)) & 1 for i in range(k)]
    for i in range(k):
        if aa[i]:
            add(a, i)
        if bb[i]:
            add(b, i)

    alpha, beta = sum(aa), sum(bb)
    pa, pb = q - alpha, q - beta
    if pa not in (0, 1) or pb not in (0, 1):
        raise ValueError("perfil a/b incompatible")
    deg_h = [rows[i].bit_count() for i in range(k)]
    pi = [q + 1 - deg_h[i] for i in range(k)]
    if any(x not in (0, 1) for x in pi):
        raise ValueError("perfil de F incompatible")
    for i, z in enumerate(pi):
        if z:
            add(v, i)
    if pa:
        add(v, a)
    if pb:
        add(v, b)
    add(a, b)
    return tuple(rows)


def descend(rows: tuple[int, ...], k: int) -> int:
    a, b = k, k + 1
    code = 0
    pares = pares_estado(k)
    for bit, (i, j) in enumerate(pares):
        if (rows[i] >> j) & 1:
            code |= 1 << bit
    base = len(pares)
    for i in range(k):
        if (rows[a] >> i) & 1:
            code |= 1 << (base + i)
        if (rows[b] >> i) & 1:
            code |= 1 << (base + k + i)
    return code


def switch(rows: tuple[int, ...], x: int, u: int, y: int, w: int) -> tuple[int, ...]:
    """xu,yw -> xw,yu; el llamador verifica las cuatro incidencias."""
    out = list(rows)

    def delete(i: int, j: int) -> None:
        out[i] &= ~(1 << j)
        out[j] &= ~(1 << i)

    def add(i: int, j: int) -> None:
        out[i] |= 1 << j
        out[j] |= 1 << i

    delete(x, u)
    delete(y, w)
    add(x, w)
    add(y, u)
    return tuple(out)


def construir_fibras(
    states: list[int], k: int, umbral: float
) -> tuple[list[list[int]], list[list[int]]]:
    """Vecindad implícita: lista de fibras y fibras incidentes a cada estado."""
    indice = {code: i for i, code in enumerate(states)}
    del indice  # documenta que los indices siguen el orden de states
    total_bits = k * (k - 1) // 2 + 2 * k
    mascara_total = (1 << total_bits) - 1
    incident = [0] * k
    pares = pares_estado(k)
    for bit, (u, w) in enumerate(pares):
        incident[u] |= 1 << bit
        incident[w] |= 1 << bit
    base = len(pares)
    for u in range(k):
        incident[u] |= 1 << (base + u)
        incident[u] |= 1 << (base + k + u)

    fibras: list[list[int]] = []
    por_estado: list[list[int]] = [[] for _ in states]
    min_count = umbral * (2 ** (k + 1))
    for mask in incident:
        grupos: dict[int, list[int]] = {}
        keep = ~mask & mascara_total
        for i, code in enumerate(states):
            grupos.setdefault(code & keep, []).append(i)
        for miembros in grupos.values():
            if len(miembros) + 1e-12 < min_count:
                continue
            fid = len(fibras)
            fibras.append(miembros)
            for i in miembros:
                por_estado[i].append(fid)
    return fibras, por_estado


def distancia(
    inicio: int,
    meta: int,
    fibras: list[list[int]],
    por_estado: list[list[int]],
    corte: int,
) -> int | None:
    if inicio == meta:
        return 0
    vistos = {inicio}
    frente = deque([(inicio, 0)])
    fibras_vistas: set[int] = set()
    while frente:
        estado, d = frente.popleft()
        if d >= corte:
            continue
        for fid in por_estado[estado]:
            if fid in fibras_vistas:
                continue
            fibras_vistas.add(fid)
            for nxt in fibras[fid]:
                if nxt == meta:
                    return d + 1
                if nxt not in vistos:
                    vistos.add(nxt)
                    frente.append((nxt, d + 1))
    return None


def movimiento_switch_aleatorio(
    rows: tuple[int, ...], rng: random.Random, ab: tuple[int, int]
) -> tuple[int, ...] | None:
    n = len(rows)
    for _ in range(500):
        x, u, y, w = rng.sample(range(n), 4)
        if not ((rows[x] >> u) & 1 and (rows[y] >> w) & 1):
            continue
        if (rows[x] >> w) & 1 or (rows[y] >> u) & 1:
            continue
        quitadas = {tuple(sorted((x, u))), tuple(sorted((y, w)))}
        agregadas = {tuple(sorted((x, w))), tuple(sorted((y, u)))}
        if ab in quitadas or ab in agregadas:
            continue
        return switch(rows, x, u, y, w)
    return None


def vecinos_switch(rows: tuple[int, ...], ab: tuple[int, int]) -> set[tuple[int, ...]]:
    n = len(rows)
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if (rows[i] >> j) & 1]
    out: set[tuple[int, ...]] = set()
    for ii, (r, s) in enumerate(edges):
        for t, u in edges[ii + 1 :]:
            if len({r, s, t, u}) < 4:
                continue
            for x, w, y, z in ((r, t, s, u), (r, u, s, t)):
                nuevas = {tuple(sorted((x, w))), tuple(sorted((y, z)))}
                quitadas = {tuple(sorted((r, s))), tuple(sorted((t, u)))}
                if ab in nuevas or ab in quitadas:
                    continue
                if (rows[x] >> w) & 1 or (rows[y] >> z) & 1:
                    continue
                rr = list(rows)
                for i, j in quitadas:
                    rr[i] &= ~(1 << j)
                    rr[j] &= ~(1 << i)
                for i, j in nuevas:
                    rr[i] |= 1 << j
                    rr[j] |= 1 << i
                out.add(tuple(rr))
    return out


def adyacencias(n: int, fibras: list[list[int]]) -> list[set[int]]:
    out = [{i} for i in range(n)]
    for miembros in fibras:
        bloque = set(miembros)
        for i in miembros:
            out[i].update(bloque)
    return out


def distancia_acotada(inicio: int, meta: int, adj: list[set[int]], corte: int) -> int | None:
    """BFS bidireccional exacto hasta ``corte``."""
    if inicio == meta:
        return 0
    izq, der = {inicio}, {meta}
    vistos_i, vistos_d = set(izq), set(der)
    for profundidad in range(1, corte + 1):
        # Expandir alternadamente mantiene profundidades que suman ``profundidad``.
        if profundidad % 2:
            nuevo = set().union(*(adj[x] for x in izq)) - vistos_i
            if nuevo & vistos_d:
                return profundidad
            vistos_i.update(nuevo)
            izq = nuevo
        else:
            nuevo = set().union(*(adj[x] for x in der)) - vistos_d
            if nuevo & vistos_i:
                return profundidad
            vistos_d.update(nuevo)
            der = nuevo
        if not izq or not der:
            return None
    return None


def main() -> None:
    k, q = 5, 3
    estados_np, _ = estados_compatibles(k)
    states = [int(x) for x in estados_np if q_unico(int(x), k) == q]
    assert len(states) == 11060
    index = {code: i for i, code in enumerate(states)}
    a, b = k, k + 1
    ab = (a, b)

    p1 = True
    lifts: list[tuple[int, ...]] = []
    for code in states:
        rows = lift(code, k, q)
        lifts.append(rows)
        p1 &= all(row.bit_count() == q + 1 for row in rows)
        p1 &= descend(rows, k) == code

    fib_raw, per_raw = construir_fibras(states, k, umbral=0.0)
    fib_good, per_good = construir_fibras(states, k, umbral=2 ** (-0.75 * k))

    rng = random.Random(8203)
    pares_muestra: list[tuple[int, int]] = []
    p4 = True
    while len(pares_muestra) < 500:
        i = rng.randrange(len(states))
        target_rows = movimiento_switch_aleatorio(lifts[i], rng, ab)
        if target_rows is None:
            continue
        target = descend(target_rows, k)
        j = index.get(target)
        p4 &= j is not None
        if j is None:
            continue
        p4 &= q_unico(target, k) == q
        p4 &= all(row.bit_count() == q + 1 for row in target_rows)
        pares_muestra.append((i, j))

    hist_raw: dict[int | None, int] = {}
    hist_good: dict[int | None, int] = {}
    for t, (i, j) in enumerate(pares_muestra, 1):
        dr = distancia(i, j, fib_raw, per_raw, corte=5)
        dg = distancia(i, j, fib_good, per_good, corte=9)
        hist_raw[dr] = hist_raw.get(dr, 0) + 1
        hist_good[dg] = hist_good.get(dg, 0) + 1
        if t % 100 == 0:
            print(f"procesados={t}/500")

    p2 = hist_raw.get(None, 0) == 0
    p3 = 1.0 - hist_good.get(None, 0) / len(pares_muestra) >= 0.95
    print(f"estados={len(states)} fibras_raw={len(fib_raw)} fibras_good={len(fib_good)}")
    print(f"dist_raw={hist_raw}")
    print(f"dist_good={hist_good}")
    print(f"P1={p1} P2={p2} P3={p3} P4={p4}")

    print("diagnostico exhaustivo Q1--Q2")
    adj_raw = adyacencias(len(states), fib_raw)
    adj_good = adyacencias(len(states), fib_good)
    switch_edges: set[tuple[int, int]] = set()
    controles = True
    for i, rows in enumerate(lifts):
        for target_rows in vecinos_switch(rows, ab):
            target = descend(target_rows, k)
            j = index.get(target)
            controles &= j is not None and q_unico(target, k) == q
            if j is not None and i != j:
                switch_edges.add(tuple(sorted((i, j))))
    hist_q_raw: dict[int | None, int] = {}
    hist_q_good: dict[int | None, int] = {}
    for t, (i, j) in enumerate(sorted(switch_edges), 1):
        dr = distancia_acotada(i, j, adj_raw, 3)
        dg = distancia_acotada(i, j, adj_good, 5)
        hist_q_raw[dr] = hist_q_raw.get(dr, 0) + 1
        hist_q_good[dg] = hist_q_good.get(dg, 0) + 1
        if t % 25000 == 0:
            print(f"switches_exhaustivos={t}/{len(switch_edges)}")
    q1 = hist_q_raw.get(None, 0) == 0
    q2 = hist_q_good.get(None, 0) == 0
    print(f"aristas_switch={len(switch_edges)} controles={controles}")
    print(f"dist_q_raw={hist_q_raw}")
    print(f"dist_q_good={hist_q_good}")
    print(f"Q1={q1} Q2={q2}")


if __name__ == "__main__":
    main()
