"""LEY DE INTERCAMBIO para (LOW-W) a j = 3: cuanto hom cuesta cada codeword de peso 0.

(LOW-W) dice: #{W : |W|=j, wt((+)_{i in W} r_i) <= m/y} = O(m polylog) para todo C-Ramsey.
j=1 es el Lema 2 (Turan, PROBADO), j=2 es (CASI-GEMELOS), y j>=3 es el hueco — que el lema
de paridad inducida muestra CUALITATIVAMENTE distinto: a j=2 los gemelos son relacion de
equivalencia (⟹ clase ⟹ independiente ⟹ hom la acota, gratis), a j=3 "r_c = r_a + r_b" NO
es relacion de equivalencia y "triangulo o terna vacia" NO es homogeneidad.

EL DISENIO, y es el que funciono dos veces hoy (ley de intercambio, no recocido): se
barre un parametro que controla el conteo por CONSTRUCCION y se mide el par
(conteo exacto, hom certificado por CP-SAT).

  Etiquetas x_u en F2^d de peso PAR ⟹ A_uv = <x_u,x_v> tiene diagonal nula sin retoques
  ⟹ la fila r_u es LINEAL en x_u ⟹ todo triple de etiquetas con x_a+x_b+x_c = 0 da un
  codeword de peso 0. Con m etiquetas al azar en F2^d el conteo esperado es ~ C(m,3)/2^d,
  asi que d barre el conteo de ~m^3/6 (d chico) a ~0 (d grande) de forma controlada.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (M-1) VERDAD: d grande ⟹ el host es tipo gnp ⟹ conteo 0 a j=2 y j=3, y hom ~ 2log2 m.
       Si no pasa, la construccion no interpola y no se lee nada.
 (M-2) DIENTES: d = log2(m)+1 (todas las etiquetas pares) ⟹ conteo ~ m^2/6 a j=3 y hom
       grande (~sqrt m: los subespacios totalmente isotropos son independientes). Fija el
       maximo alcanzable y prueba que el instrumento ve el extremo.
 (M-3) VEREDICTO — y va sobre el ESCALADO, no sobre una constante (regla del repo):
       para cada m se busca el mayor conteo alcanzable con hom <= 2,5 log2 m CERTIFICADO.
       Si ese maximo escala como m^2 ⟹ (LOW-W) es FALSA a j=3 y R1 pierde su familia.
       Si escala como m polylog ⟹ primera evidencia de que la familia se sostiene.
 (M-4) El hom se CERTIFICA con CP-SAT (certificar_hom.py). El greedy solo orienta el
       barrido; ningun numero se lee de el. (Mordio tres veces el 17/08.)
─────────────────────────────────────────────────────────────────────────────────
"""
import math
import random
import sys
from itertools import combinations


def etiquetas_pares(m, d, rng):
    """m etiquetas DISTINTAS de peso par en F2^d (la paridad par mata la diagonal)."""
    if 2 ** (d - 1) < m:
        return None
    vistas, out = set(), []
    intentos = 0
    while len(out) < m and intentos < 200 * m:
        intentos += 1
        x = rng.getrandbits(d)
        if bin(x).count("1") % 2:
            x ^= 1                      # corrige la paridad
        if x and x not in vistas:
            vistas.add(x)
            out.append(x)
    return out if len(out) == m else None


def grafo_de_etiquetas(lab, m):
    a = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if bin(lab[i] & lab[j]).count("1") % 2:
                a[i] |= 1 << j
                a[j] |= 1 << i
    return a


def conteos(a, m, umbral):
    """(#j=2 con wt<=umbral, #j=3 con wt<=umbral, wt_min j=2, wt_min j=3)."""
    c2 = c3 = 0
    w2 = w3 = m + 1
    for i, j in combinations(range(m), 2):
        w = (a[i] ^ a[j]).bit_count()
        w2 = min(w2, w)
        if w <= umbral:
            c2 += 1
    for i, j, k in combinations(range(m), 3):
        w = (a[i] ^ a[j] ^ a[k]).bit_count()
        w3 = min(w3, w)
        if w <= umbral:
            c3 += 1
    return c2, c3, w2, w3


def alfa_omega_greedy(a, m, reps, rng):
    """SOLO para orientar el barrido. Cota INFERIOR; no se lee como hom."""
    def maxind(adj):
        best = 0
        for _ in range(reps):
            o = list(range(m)); rng.shuffle(o)
            mask = 0; c = 0
            for v in o:
                if not (adj[v] & mask):
                    mask |= 1 << v; c += 1
            best = max(best, c)
        return best
    comp = [(~a[i]) & ((1 << m) - 1) & ~(1 << i) for i in range(m)]
    return max(maxind(a), maxind(comp))


def escribir(a, m, path):
    with open(path, "w") as f:
        f.write(f"{m}\n")
        for i in range(m):
            f.write("".join("1" if (a[i] >> j) & 1 else "0" for j in range(m)) + "\n")


def main():
    ms = [int(x) for x in (sys.argv[1] if len(sys.argv) > 1 else "128,256").split(",")]
    for m in ms:
        y = round(2.125 * math.log2(m))
        umbral = m // y
        umb_hom = 2.5 * math.log2(m)
        dmin = int(math.log2(m)) + 1
        print(f"\n=== m={m}  y={y}  umbral de peso = m/y = {umbral}  "
              f"umbral C-Ramsey = 2,5log2m = {umb_hom:.1f} ===")
        print(f"{'d':>4} {'#j=2':>8} {'#j=3':>10} {'wtmin2':>7} {'wtmin3':>7} "
              f"{'hom_greedy':>11} {'archivo':>26}")
        for d in (dmin, dmin + 1, dmin + 2, dmin + 4, dmin + 7, dmin + 11, 2 * dmin + 12):
            rng = random.Random(hash((m, d)) % 10 ** 6)
            lab = etiquetas_pares(m, d, rng)
            if lab is None:
                print(f"{d:>4}  (no hay {m} etiquetas pares distintas en F2^{d})")
                continue
            a = grafo_de_etiquetas(lab, m)
            c2, c3, w2, w3 = conteos(a, m, umbral)
            hg = alfa_omega_greedy(a, m, 40, random.Random(7))
            ruta = f"j3_m{m}_d{d}.txt"
            escribir(a, m, ruta)
            print(f"{d:>4} {c2:>8} {c3:>10} {w2:>7} {w3:>7} {hg:>11} {ruta:>26}")
            sys.stdout.flush()
    print("\n(M-1) d grande: conteos 0 y hom ~ 2log2m   (M-2) d minimo: #j=3 ~ m^2/6, hom grande")
    print("(M-3) el veredicto va sobre el ESCALADO del maximo conteo con hom CERTIFICADO <= 2,5log2m")
    print("(M-4) certificar: python3 certificar_hom.py j3_mXXX_dYY.txt   -- el greedy NO se lee")


if __name__ == "__main__":
    main()
