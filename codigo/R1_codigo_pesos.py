"""La familia unica de R1: pesos bajos del CODIGO F2 generado por las filas de A.

LA UNIFICACION (identidad, elemental pero es la que junta todo). El coeficiente de
Fourier del perfil de clases de patron en la direccion W es

    sum_{v in [m]} (-1)^{(+)_{i in W} A_{iv}}  =  m - 2 * wt( (+)_{i in W} r_i )

con r_i in F2^m la fila i y (+) el XOR. O sea que TODO lo que R1 tiene abierto es la
distribucion de pesos del codigo lineal generado por las filas:

  #{ W : |W| = j, wt((+)_{i in W} r_i) <= m/y }  =  O(m polylog)
     j=1 : #{u : deg(u) <= m/y o >= m - m/y}   <- Lema 2 (Turan)   PROBADO
     j=2 : (CASI-GEMELOS)                                          abierto
     j>=3: el hueco w>=3                                           abierto

Los tres aparecian por separado: los ARCOS de (P-2) (el arco de orden w es la DFT del
perfil de clases de orden w), (P-3) cuantitativo (la identidad de codigos
g(T) = 1 - 2 w(sum_{i in T} r_i)/(m-t), verificada a 1e-16), y la DISPONIBILIDAD de
k-swaps (sumas de k vectores de patron). Son el mismo objeto.

Este script mide el conteo para j = 1,2,3 y varios umbrales, en los hosts del repo.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (L-1) VERDAD: en gnp los pesos se concentran en m/2 +- O(sqrt m), asi que el conteo a
       umbral m/log m tiene que ser 0 para todo j. Si gnp da > 0, el umbral o el
       contador estan mal y no se lee nada.
 (L-2) DIENTES: en un host con s pares de gemelos EXACTOS plantados, el conteo a j=2
       tiene que dar exactamente s (peso 0). Si no, el contador esta roto.
 (L-3) LECTURA: como escala el conteo con j a umbral fijo.
       Si j=3 queda del orden de j=2 (ambos O(m polylog)) ⟹ la jerarquia es BENIGNA y
       (CASI-GEMELOS) es representativa: cerrar j=2 cierra la familia.
       Si explota con j ⟹ el hueco w>=3 es peor que j=2 y hay que atacarlo aparte.
 (L-4) Se reporta tambien el peso MINIMO por j, que es el objeto clasico (distancia
       minima del codigo de filas) y dice si el umbral m/y es el correcto.
─────────────────────────────────────────────────────────────────────────────────
"""
import math
import random
import sys
from itertools import combinations


def gnp(m, rng):
    a = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                a[i] |= 1 << j
                a[j] |= 1 << i
    return a


def host(nombre, m, rng):
    if nombre == "gnp":
        return gnp(m, rng)
    if nombre == "aks":                      # perfil AKS: p_i = 1/4 + i/(2m)
        a = [0] * m
        p = [0.25 + i / (2 * m) for i in range(m)]
        for i in range(m):
            for j in range(i + 1, m):
                if rng.random() < (p[i] + p[j]) / 2:
                    a[i] |= 1 << j
                    a[j] |= 1 << i
        return a
    if nombre == "umbral":                   # vecindades ANIDADAS: i~j sii i+j > m
        a = [0] * m
        for i in range(m):
            for j in range(i + 1, m):
                if i + j > m:
                    a[i] |= 1 << j
                    a[j] |= 1 << i
        return a
    if nombre == "explotado":                # (L-2) DIENTES: m/2 pares de gemelos exactos
        h = m // 2
        base = gnp(h, rng)
        a = [0] * m
        for i in range(h):
            for j in range(h):
                if (base[i] >> j) & 1:
                    for x in (2 * i, 2 * i + 1):
                        for y in (2 * j, 2 * j + 1):
                            a[x] |= 1 << y
        return a
    raise ValueError(nombre)


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 256
    jmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    rng = random.Random(82)
    y = round(2.125 * math.log2(m))
    umbrales = [("m/y", m // y), ("m/log m", int(m / math.log2(m))), ("m/4", m // 4)]
    print(f"PESOS BAJOS DEL CODIGO DE FILAS   m={m}  y={y}  jmax={jmax}")
    print("umbrales: " + "  ".join(f"{et}={u}" for et, u in umbrales))
    print(f"\n{'host':>10} {'j':>2} {'#W':>12} {'wt_min':>7} " +
          " ".join(f"{'<='+et:>12}" for et, _ in umbrales))
    for nb in ("gnp", "aks", "umbral", "explotado"):
        a = host(nb, m, random.Random(hash((nb, m)) % 10**6))
        for j in range(1, jmax + 1):
            cnt = [0] * len(umbrales)
            wtmin = m + 1
            n = 0
            for W in combinations(range(m), j):
                x = 0
                for i in W:
                    x ^= a[i]
                w = x.bit_count()
                n += 1
                if w < wtmin:
                    wtmin = w
                for t, (_, u) in enumerate(umbrales):
                    if w <= u:
                        cnt[t] += 1
            print(f"{nb:>10} {j:>2} {n:>12} {wtmin:>7} " +
                  " ".join(f"{c:>12}" for c in cnt))
            sys.stdout.flush()
    print(f"\n(L-1) gnp tiene que dar 0 en <=m/y y <=m/log m para todo j")
    print(f"(L-2) explotado tiene que dar {m//2} en j=2 (los pares de gemelos, peso 0)")
    print(f"(L-3) si el conteo de j=3 es del orden del de j=2, la jerarquia es benigna")


if __name__ == "__main__":
    main()
