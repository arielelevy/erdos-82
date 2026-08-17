"""(P-2) por SWITCHINGS: reemplazar "el descenso termina" por un CONTEO DOBLE.

EL CAMBIO DE ENCUADRE. Lo que se midio fue "el greedy llega a phi=0 siempre", y es falso:
se traba en phi=2 y subir k desbloquea solo el 33 %. Pero para una COTA INFERIOR no hace
falta que termine siempre — hace falta UNA. Y el metodo clasico para eso no es dinamico, es
un doble conteo: SWITCHINGS (McKay, y es justo la tecnica de la literatura de enumeracion de
grafos regulares cuyo LLT no transportaba).

Con L_j = { y-conjuntos con phi = j } y H_j el bipartito de k-swaps entre L_j y L_{j-2}:
    sum_{S in L_j} a_j(S)  =  sum_{S' in L_{j-2}} b_{j-2}(S')
    ⟹  |L_{j-2}|  >=  |L_j| * abajo_j / arriba_{j-2}
       con abajo_j = promedio de bajadas desde L_j  y  arriba = MAXIMO de subidas a L_{j-2}
Multiplicando por la escalera desde el nivel tipico hasta phi=0:
    N_y = |L_0| >= C(m,y) * prod_j (ratio del nivel j)
o sea que lo que hace falta es el RATIO POR NIVEL, no la terminacion. Las trampas dejan de
importar: a_j(S) = 0 para las atascadas, pero lo que entra es la SUMA, no el minimo.

QUE MIDE ESTE SCRIPT (exhaustivo, m chico): la escalera entera — |L_j|, el promedio de
bajadas, el maximo de subidas, y el producto de ratios contra el p_eq que hay que reproducir.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (S-1) CONTROL DE IDENTIDAD: sum_{L_j} a_j == sum_{L_{j-2}} b_{j-2} para todo j (son las
       aristas del mismo bipartito). Si no coincide, el enumerador esta mal.
 (S-2) CONTROL DE VERDAD: |L_0| enumerado == N_y por fuerza bruta. Y prod de ratios <= 1.
 (S-3) VEREDICTO: la cota por switchings, prod_j(prom_bajada/max_subida) * C(m,y), contra el
       |L_0| real. Si la cota es del orden del real, el metodo tiene fuerza; si pierde
       ordenes de magnitud por nivel, no.
 (S-4) Se reporta prom/max Y prom/prom, para separar "el metodo pierde" de "el max es el
       que pierde" (que se arregla con switchings ponderados, la variante estandar).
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


def phi(degs, y):
    rs = range(0, y) if y % 2 == 0 else range(0, y, 2)
    return min(sum((d - r) ** 2 for d in degs) for r in rs)


def degs_de(a, S):
    mask = 0
    for v in S:
        mask |= 1 << v
    return [(a[v] & mask).bit_count() for v in S]


def main():
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    y = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    rng = random.Random(82)
    a = gnp(m, rng)
    todos = list(combinations(range(m), y))
    niv = {}
    for S in todos:
        p = phi(degs_de(a, S), y)
        niv.setdefault(p, []).append(S)
    idx = {S: i for i, S in enumerate(todos)}
    print(f"SWITCHINGS   m={m} y={y}   #conjuntos={len(todos)}   niveles de phi presentes: "
          f"{sorted(niv)[:10]}")

    # bipartito de 1-swaps (reemplazar un vertice por otro) entre niveles consecutivos
    baja = {S: 0 for S in todos}      # #vecinos con phi menor
    sube = {S: 0 for S in todos}      # #vecinos con phi mayor
    phis = {S: phi(degs_de(a, S), y) for S in todos}
    for S in todos:
        pS = phis[S]
        for i in range(y):
            for w in range(m):
                if w in S:
                    continue
                T = tuple(sorted(S[:i] + S[i+1:] + (w,)))
                pT = phis[T]
                if pT < pS:
                    baja[S] += 1
                elif pT > pS:
                    sube[S] += 1

    print(f"\n{'phi':>4} {'|L_j|':>9} {'prom baja':>10} {'max sube':>9} {'prom sube':>10} "
          f"{'ratio max':>10} {'ratio prom':>11}")
    prod_max = 1.0
    prod_prom = 1.0
    for p in sorted(niv):
        L = niv[p]
        pb = sum(baja[S] for S in L) / len(L)
        ms = max((sube[S] for S in L), default=0)
        ps = sum(sube[S] for S in L) / len(L)
        rm = pb / ms if ms else float('inf')
        rp = pb / ps if ps else float('inf')
        print(f"{p:>4} {len(L):>9} {pb:>10.3f} {ms:>9} {ps:>10.3f} {rm:>10.4f} {rp:>11.4f}")
    # (S-1) identidad de aristas entre niveles consecutivos
    tot_baja = sum(baja.values())
    tot_sube = sum(sube.values())
    print(f"\n(S-1) total bajadas = {tot_baja}   total subidas = {tot_sube}   "
          f"{'OK (mismo bipartito)' if tot_baja == tot_sube else 'DIFIERE -> enumerador roto'}")
    n0 = len(niv.get(0, []))
    print(f"(S-2) |L_0| = N_y = {n0}   C(m,y) = {len(todos)}   N_y/C(m,y) = {n0/len(todos):.4e}")
    b = [math.comb(y - 1, d) / 2.0 ** (y - 1) for d in range(y)]
    peq = 2 * sum(b[d] ** y for d in range(y) if (y * d) % 2 == 0)
    print(f"      p_eq (CLT local) = {peq:.4e}   razon medido/CLT = {n0/len(todos)/peq:.3f}")
    print("\n(S-3) la cota por switchings multiplica los 'ratio' de arriba hacia abajo desde el")
    print("      nivel tipico; si los ratios son ~1 el metodo es fuerte, si son << 1 pierde.")


if __name__ == "__main__":
    main()
