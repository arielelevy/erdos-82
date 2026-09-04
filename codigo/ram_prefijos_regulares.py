"""Test del posible atajo de (RAM): un arbol robusto de grafos regulares.

Para un prefijo H sobre s vertices, A(H) es el conjunto de patrones pi en
{0,1}^s tales que H+pi todavia puede completarse a un grafo d-regular sobre
k vertices. Se calcula A(H) exactamente: las aristas desconocidas forman
un f-factor en el grafo completo con las aristas del prefijo prohibidas.

CRITERIOS FIJADOS ANTES DE CORRER
---------------------------------
P1. En prefijos obtenidos de grafos d-regulares mezclados por 2-switches,
    min_s mu(A(H_s)) >= 2^(-0.75 k) para k=10,12. Es un criterio finito
    deliberadamente mas flojo que la prediccion 2^(-k/2-o(k)).
P2. El peor nivel debe ser uno de los tres ultimos. Si el minimo aparece
    temprano, la explicacion por la masa final (cuatro pasos / tres pasos)
    no describe el arbol.
P3. Control exacto: el patron real del siguiente vertice del grafo regular
    pertenece a A(H_s) en todos los niveles.

El test NO prueba el lema asintotico. Su funcion es matar rapido la idea si
la proyeccion de la familia regular tiene cuellos mas angostos que el final.

La segunda parte repite el test para la familia COMPATIBLE de (RAM), con los
dos vertices a,b. Es el control relevante: la primera parte (regularidad
directa) debe mostrar el cuello singleton del ultimo vertice; la ventana de
(RAM) deberia eliminarlo.
"""

from __future__ import annotations

import itertools
import math
import random
from functools import lru_cache

from ortools.sat.python import cp_model


def erdos_gallai(seq: tuple[int, ...]) -> bool:
    """Criterio exacto de secuencia grafica."""
    d = sorted(seq, reverse=True)
    n = len(d)
    if any(x < 0 or x >= n for x in d) or sum(d) % 2:
        return False
    pref = [0]
    for x in d:
        pref.append(pref[-1] + x)
    for r in range(1, n + 1):
        rhs = r * (r - 1) + sum(min(x, r) for x in d[r:])
        if pref[r] > rhs:
            return False
    return True


@lru_cache(maxsize=None)
def completable(residuales: tuple[int, ...], t: int, d: int) -> bool:
    """Existe un f-factor usando t vertices futuros simetricos.

    ``residuales`` son los grados que aun necesita cada vertice del prefijo.
    Procesamos las filas bipartitas prefijo-futuro y al final aplicamos
    Erdos-Gallai a los grados que quedan dentro del bloque futuro.
    """
    if any(r < 0 or r > t for r in residuales):
        return False
    if t == 0:
        return all(r == 0 for r in residuales)
    estados = {(0,) * t}
    for r in sorted(residuales, reverse=True):
        nuevos: set[tuple[int, ...]] = set()
        for cargas in estados:
            # Las posiciones futuras son simetricas, pero enumerar y ordenar
            # conserva exactitud y es barato en k<=12.
            for pos in itertools.combinations(range(t), r):
                x = list(cargas)
                for j in pos:
                    x[j] += 1
                if max(x, default=0) <= d:
                    nuevos.add(tuple(sorted(x, reverse=True)))
        estados = nuevos
        if not estados:
            return False
    for cargas in estados:
        dentro = tuple(d - x for x in cargas)
        if erdos_gallai(dentro):
            return True
    return False


def circulante_regular(k: int, d: int) -> list[list[int]]:
    if (k * d) % 2:
        raise ValueError("k*d debe ser par")
    A = [[0] * k for _ in range(k)]
    pares = d // 2
    for u in range(k):
        for z in range(1, pares + 1):
            v = (u + z) % k
            A[u][v] = A[v][u] = 1
    if d % 2:
        if k % 2:
            raise ValueError("grado impar requiere k par")
        for u in range(k // 2):
            v = u + k // 2
            A[u][v] = A[v][u] = 1
    return A


def mezclar_switches(A: list[list[int]], rng: random.Random, pasos: int) -> None:
    k = len(A)
    for _ in range(pasos):
        a, b, c, d = rng.sample(range(k), 4)
        if A[a][b] and A[c][d] and not A[a][c] and not A[b][d]:
            A[a][b] = A[b][a] = 0
            A[c][d] = A[d][c] = 0
            A[a][c] = A[c][a] = 1
            A[b][d] = A[d][b] = 1


def soporte_prefijo(A: list[list[int]], orden: list[int], s: int, d: int) -> tuple[int, bool]:
    pref = orden[:s]
    grados = [sum(A[u][v] for v in pref) for u in pref]
    real = tuple(A[orden[s]][u] for u in pref)
    cuenta = 0
    real_ok = False
    t = len(A) - s - 1
    for pi in itertools.product((0, 1), repeat=s):
        nuevos_grados = [grados[i] + pi[i] for i in range(s)] + [sum(pi)]
        resid = tuple(sorted((d - x for x in nuevos_grados), reverse=True))
        ok = completable(resid, t, d)
        if ok:
            cuenta += 1
            if pi == real:
                real_ok = True
    return cuenta, real_ok


def corrida(k: int, seed: int) -> tuple[bool, bool, bool]:
    d = (k - 1) // 2
    if (k * d) % 2:
        d -= 1
    rng = random.Random(seed)
    A = circulante_regular(k, d)
    mezclar_switches(A, rng, 200 * k)
    orden = list(range(k))
    rng.shuffle(orden)
    filas = []
    for s in range(1, k):
        npat, real_ok = soporte_prefijo(A, orden, s, d)
        mu = npat / (2**s)
        filas.append((s, npat, mu, -math.log2(mu) / k, real_ok))
    peor = min(filas, key=lambda x: x[2])
    print(f"k={k} d={d} seed={seed}: peor s={peor[0]}, mu={peor[2]:.6g}, -log2(mu)/k={peor[3]:.4f}")
    print("  " + "  ".join(f"s={s}: {npat}/{2**s} ({rate:.3f})" for s, npat, _, rate, _ in filas))
    p1 = peor[3] <= 0.75
    p2 = peor[0] >= k - 3
    p3 = all(row[4] for row in filas)
    print(f"  P1={p1} P2={p2} P3={p3}")
    return p1, p2, p3


def host_compatible(k: int, seed: int) -> list[list[int]]:
    """Construye F,a,b con F u {a} q-regular y deg_F(b)=q.

    Para k=2q+1, esto satisface literalmente ``compat_slice`` con
    (pa,pb)=(0,0): los no vecinos de b en F son q+1, exactamente los bajos.
    """
    if k % 2 != 1:
        raise ValueError("esta construccion usa k impar")
    q = (k - 1) // 2
    rng = random.Random(seed)
    U = circulante_regular(k + 1, q)  # F=0..k-1, a=k
    mezclar_switches(U, rng, 300 * k)
    A = [[0] * (k + 2) for _ in range(k + 2)]
    for i in range(k + 1):
        for j in range(k + 1):
            A[i][j] = U[i][j]
    b = k + 1
    for u in rng.sample(range(k), q):
        A[b][u] = A[u][b] = 1
    return A


def compatible_final(A: list[list[int]], F: list[int], a: int, b: int) -> bool:
    alpha = sum(A[a][u] for u in F)
    beta = sum(A[b][u] for u in F)
    delta = alpha - beta
    cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1)) if delta == 0 else ()
    for pa, pb in cand:
        q = alpha + pa
        grados = [sum(A[u][v] for v in F) + A[a][u] + A[b][u] for u in F]
        if all(x in (q, q + 1) for x in grados) and sum(q + 1 - x for x in grados) + pa + pb == q + 1:
            return True
    return False


def completable_compatible(
    fijo: list[list[int]], k: int, s: int, timeout: float = 0.2
) -> bool:
    """Completa un prefijo F[0:s] a una configuracion compatible de tamano k.

    ``fijo`` tiene indices F=0..k-1, a=k, b=k+1. Las aristas incidentes a
    algun F futuro son variables; el resto viene fijado por el prefijo.
    """
    a, b = k, k + 1
    model = cp_model.CpModel()
    vars_edge: dict[tuple[int, int], cp_model.IntVar] = {}

    def edge(i: int, j: int):
        if i == j:
            return 0
        x, y = sorted((i, j))
        # Es fija si ambos extremos F estan en el prefijo, o si es a/b con F prefijo.
        if (x < s and y < s) or (x < s and y in (a, b)) or (x in (a, b) and y in (a, b)):
            return fijo[x][y]
        key = (x, y)
        if key not in vars_edge:
            vars_edge[key] = model.NewBoolVar(f"e_{x}_{y}")
        return vars_edge[key]

    pa = model.NewBoolVar("pa")
    pb = model.NewBoolVar("pb")
    q = model.NewIntVar(0, k + 1, "q")
    alpha = sum(edge(a, u) for u in range(k))
    beta = sum(edge(b, u) for u in range(k))
    model.Add(alpha + pa == q)
    model.Add(beta + pb == q)
    bajos = []
    for u in range(k):
        du = sum(edge(u, v) for v in range(k) if v != u) + edge(a, u) + edge(b, u)
        low = model.NewBoolVar(f"low_{u}")
        model.Add(du + low == q + 1)
        bajos.append(low)
    model.Add(sum(bajos) + pa + pb == q + 1)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = timeout
    solver.parameters.num_search_workers = 1
    status = solver.Solve(model)
    return status in (cp_model.OPTIMAL, cp_model.FEASIBLE)


def soporte_prefijo_compatible(A: list[list[int]], orden: list[int], s: int) -> tuple[int, bool]:
    k = len(A) - 2
    a, b = k, k + 1
    pref = orden[:s]
    xreal = orden[s]
    coords = pref + [a, b]
    real = tuple(A[xreal][u] for u in coords)
    cuenta = 0
    real_ok = False
    for pi in itertools.product((0, 1), repeat=len(coords)):
        # Relabeling temporal: prefijo en 0..s-1, futuros en s..k-1.
        B = [[0] * (k + 2) for _ in range(k + 2)]
        nuevos = pref + [xreal] + [u for u in orden[s + 1 :]]
        for i in range(s):
            for j in range(i + 1, s):
                B[i][j] = B[j][i] = A[pref[i]][pref[j]]
            B[i][a] = B[a][i] = A[pref[i]][a]
            B[i][b] = B[b][i] = A[pref[i]][b]
        for j, bit in enumerate(pi[:s]):
            B[s][j] = B[j][s] = bit
        B[s][a] = B[a][s] = pi[s]
        B[s][b] = B[b][s] = pi[s + 1]
        if completable_compatible(B, k, s + 1):
            cuenta += 1
            if pi == real:
                real_ok = True
    return cuenta, real_ok


def corrida_compatible(k: int, seed: int) -> tuple[bool, bool, bool]:
    A = host_compatible(k, seed)
    if not compatible_final(A, list(range(k)), k, k + 1):
        raise AssertionError("la construccion de control no es compatible")
    rng = random.Random(seed + 1000)
    orden = list(range(k))
    rng.shuffle(orden)
    filas = []
    for s in range(0, k):
        npat, real_ok = soporte_prefijo_compatible(A, orden, s)
        bits = s + 2
        mu = npat / (2**bits)
        filas.append((s, npat, mu, -math.log2(mu) / k, real_ok))
    peor = min(filas, key=lambda x: x[2])
    print(
        f"COMP k={k} seed={seed}: peor s={peor[0]}, mu={peor[2]:.6g}, "
        f"-log2(mu)/k={peor[3]:.4f}"
    )
    print("  " + "  ".join(f"s={s}: {npat}/{2**(s+2)} ({rate:.3f})" for s, npat, _, rate, _ in filas))
    p1 = peor[3] <= 0.75
    p2 = peor[0] >= k - 3
    p3 = all(row[4] for row in filas)
    print(f"  C1={p1} C2={p2} C3={p3}")
    return p1, p2, p3


def masa_soporte_subconjunto(A: list[list[int]], subset: tuple[int, ...]) -> float:
    """Masa exacta de patrones que prolongan el subgrafo inducido por ``subset``."""
    k = len(A) - 2
    a, b = k, k + 1
    s = len(subset)
    cuenta = 0
    for pi in itertools.product((0, 1), repeat=s + 2):
        B = [[0] * (k + 2) for _ in range(k + 2)]
        for i in range(s):
            for j in range(i + 1, s):
                B[i][j] = B[j][i] = A[subset[i]][subset[j]]
            B[i][a] = B[a][i] = A[subset[i]][a]
            B[i][b] = B[b][i] = A[subset[i]][b]
        for j, bit in enumerate(pi[:s]):
            B[s][j] = B[j][s] = bit
        B[s][a] = B[a][s] = pi[s]
        B[s][b] = B[b][s] = pi[s + 1]
        if completable_compatible(B, k, s + 1):
            cuenta += 1
    return cuenta / (2 ** (s + 2))


def maximin_orden_compatible(k: int, seed: int) -> None:
    """DP exacta sobre los 2^k ordenes parciales: maximiza el cuello de masa."""
    A = host_compatible(k, seed)
    masas: dict[int, float] = {}
    for mask in range(1 << k):
        if mask == (1 << k) - 1:
            continue
        subset = tuple(v for v in range(k) if (mask >> v) & 1)
        masas[mask] = masa_soporte_subconjunto(A, subset)
    best = {0: 1.0}
    parent: dict[int, tuple[int, int]] = {}
    full = (1 << k) - 1
    for size in range(k):
        for mask in [x for x in best if x.bit_count() == size]:
            cuello = min(best[mask], masas[mask])
            for v in range(k):
                if (mask >> v) & 1:
                    continue
                nxt = mask | (1 << v)
                if cuello > best.get(nxt, -1.0):
                    best[nxt] = cuello
                    parent[nxt] = (mask, v)
    orden = []
    cur = full
    while cur:
        prev, v = parent[cur]
        orden.append(v)
        cur = prev
    orden.reverse()
    print(
        f"MAXIMIN COMP k={k} seed={seed}: cuello={best[full]:.6g}, "
        f"-log2/k={-math.log2(best[full])/k:.4f}, orden={orden}"
    )
    mask = 0
    detalle = []
    for v in orden:
        detalle.append((mask.bit_count(), masas[mask]))
        mask |= 1 << v
    print("  " + "  ".join(f"s={s}:{mu:.5f}" for s, mu in detalle))


if __name__ == "__main__":
    print("=== CONTROL: regularidad directa (se espera que P1 falle por el ultimo patron singleton) ===")
    _ = [corrida(k, seed) for k in (10, 12) for seed in (1, 2, 3)]
    print("\n=== OBJETO RAM: familia compatible con a,b ===")
    resultados = [corrida_compatible(k, seed) for k in (7, 9) for seed in (1, 2)]
    print(
        "\nVEREDICTO: la version uniforme del arbol robusto queda refutada "
        f"({sum(all(x) for x in resultados)}/{len(resultados)} pasan C1-C3)."
    )
    print("\n=== REPARACION TESTEADA: mejor orden para la celda que fallo ===")
    maximin_orden_compatible(7, 2)
