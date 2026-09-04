"""Masa efectiva de completaciones en los ultimos niveles de la familia RAM.

Para un prefijo fijo y el proximo vertice x, h(pi) es el numero EXACTO de
completaciones de las aristas aun desconocidas que producen algun core
compatible. Bajo el producto p=1/2, la cantidad que entra en Cauchy--Schwarz
al pelar un nivel no es solo el soporte de h, sino

    M_eff = (E h)^2 / E(h^2).

CRITERIOS FIJADOS ANTES DE CORRER
---------------------------------
L1. En el ultimo nivel, el soporte debe reproducir exactamente 20/256 para
    el orden maximin de k=7, seed=2 de ``ram_prefijos_regulares.py``.
L2. En s=4,5,6, M_eff >= 2^(-0.75 k). Es el mismo corte finito usado para
    el soporte; si falla, la iteracion ponderada tiene un cuello que el test
    de soporte no vio.
L3. En esos niveles, M_eff/masa_soporte >= 1/4. Asi se exige que el numero
    de completaciones no reduzca el soporte efectivo por mas de un factor 4.

Esto no prueba el lema asintotico. Enumera todos los grafos restantes, sin
solver ni muestreo, para el unico caso que habia refutado el orden arbitrario.
"""

from __future__ import annotations

import math

import numpy as np

from ram_prefijos_regulares import host_compatible


def conteos_completaciones(
    A: list[list[int]], orden: list[int], s: int, chunk: int = 1 << 18
) -> np.ndarray:
    """Cuenta completaciones compatibles por patron de x sobre prefijo+a+b."""
    k = len(A) - 2
    a, b = k, k + 1
    pref = orden[:s]
    x = orden[s]

    # Aristas F--F no fijadas por el prefijo y aristas a/b--F futuro.
    desconocidas: list[tuple[int, int]] = []
    pref_set = set(pref)
    for u in range(k):
        for v in range(u + 1, k):
            if not (u in pref_set and v in pref_set):
                desconocidas.append((u, v))
    for u in range(k):
        if u not in pref_set:
            desconocidas.append((a, u))
            desconocidas.append((b, u))

    # Aporte fijo a grados y a alpha,beta.
    deg0 = np.zeros(k, dtype=np.int16)
    alpha0 = 0
    beta0 = 0
    for i, u in enumerate(pref):
        alpha0 += A[a][u]
        beta0 += A[b][u]
        deg0[u] += A[a][u] + A[b][u]
        for v in pref[i + 1 :]:
            if A[u][v]:
                deg0[u] += 1
                deg0[v] += 1

    # Codigo del patron: prefijo en bits 0..s-1, luego a,b.
    indice_patron: dict[tuple[int, int], int] = {}
    for j, u in enumerate(pref):
        indice_patron[tuple(sorted((x, u)))] = j
    indice_patron[tuple(sorted((x, a)))] = s
    indice_patron[tuple(sorted((x, b)))] = s + 1

    total = 1 << len(desconocidas)
    conteos = np.zeros(1 << (s + 2), dtype=np.int64)
    for start in range(0, total, chunk):
        stop = min(start + chunk, total)
        masks = np.arange(start, stop, dtype=np.uint64)
        n = stop - start
        deg = np.broadcast_to(deg0, (n, k)).copy()
        alpha = np.full(n, alpha0, dtype=np.int16)
        beta = np.full(n, beta0, dtype=np.int16)
        cod = np.zeros(n, dtype=np.int16)
        for bit, (u, v) in enumerate(desconocidas):
            z = ((masks >> np.uint64(bit)) & np.uint64(1)).astype(np.int16)
            if u < k and v < k:
                deg[:, u] += z
                deg[:, v] += z
            elif u == a or v == a:
                w = v if u == a else u
                alpha += z
                deg[:, w] += z
            else:
                w = v if u == b else u
                beta += z
                deg[:, w] += z
            pos = indice_patron.get(tuple(sorted((u, v))))
            if pos is not None:
                cod += z << pos

        ok_union = np.zeros(n, dtype=bool)
        for pa in (0, 1):
            for pb in (0, 1):
                q = alpha + pa
                ok = beta + pb == q
                low = q[:, None] + 1 - deg
                ok &= np.all((low == 0) | (low == 1), axis=1)
                ok &= np.sum(low, axis=1) + pa + pb == q + 1
                ok_union |= ok
        conteos += np.bincount(cod[ok_union], minlength=len(conteos))
    return conteos


def fila(A: list[list[int]], orden: list[int], s: int) -> tuple[float, float, float]:
    h = conteos_completaciones(A, orden, s).astype(np.float64)
    B = len(h)
    soporte = float(np.count_nonzero(h) / B)
    meff = float((h.sum() ** 2) / (B * np.dot(h, h)))
    return soporte, meff, meff / soporte


def main() -> None:
    k, seed = 7, 2
    orden = [0, 1, 2, 4, 3, 6, 5]
    A = host_compatible(k, seed)
    umbral = 2 ** (-0.75 * k)
    print(f"k={k}, seed={seed}, orden={orden}, umbral={umbral:.8f}")
    resultados = []
    for s in (4, 5, 6):
        soporte, meff, coc = fila(A, orden, s)
        resultados.append((s, soporte, meff, coc))
        print(
            f"s={s}: soporte={soporte:.8f}, M_eff={meff:.8f}, "
            f"M_eff/soporte={coc:.6f}, tasa={-math.log2(meff)/k:.4f}"
        )
    l1 = abs(resultados[-1][1] - 20 / 256) < 1e-15
    l2 = all(x[2] >= umbral for x in resultados)
    l3 = all(x[3] >= 0.25 for x in resultados)
    print(f"L1={l1} L2={l2} L3={l3}")
    if not l1:
        raise AssertionError("el control del ultimo soporte no reproduce 20/256")


if __name__ == "__main__":
    main()
