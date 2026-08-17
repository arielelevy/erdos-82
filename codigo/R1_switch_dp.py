"""SWITCHINGS: la ESCALERA OPTIMA medida sobre la matriz, y su precio en el exponente.

DE DONDE VIENE. R1_switch_matriz midio el salto UNICO j -> 0 y salio bien (perdida
avg_b/max_b = 0,64-0,86 plana en y, y max_b ~ 0,3*grado ⟹ la cota trivial por el grado es
fina). Pero el ALCANCE manda: desde L_0 los max_b se apagan (a y=8, cero para j >= 16
mientras la masa llega a 36). Un k-swap mueve phi en Theta(y) y el rango entero es
Theta(y^2) ⟹ el salto unico alcanza a y <= 8 por TAMANO, no por estructura.

⟹ la pregunta no es "uno o muchos saltos" sino CUANTOS y A QUE PRECIO, y eso lo decide la
matriz. Por paso, el switching da
    |L_j'|  >=  |L_j| * fpos[j][j'] / bmax[j'][j]
con fpos[j][j'] = fraccion de L_j con AL MENOS un k-swap a L_j'  (las trampas aportan 0 y
no rompen) y bmax[j'][j] = max sobre L_j' de #vecinos en L_j  (<= grado, gratis).

EL CRITERIO ES UN COCIENTE DE EXPONENTES, y es libre de escala:
    rho_esc  =  ( sum_{pasos} log bmax )  /  log C(m,y)
La masa disponible es C(m,y) y lo que la escalera gasta es prod bmax. Si rho_esc < 1 la
escalera SE PAGA (queda |L_0| >= 1 con margen exponencial); si rho_esc -> 1 o pasa, muere.
Esto reemplaza la cuenta del riesgo de R1_switchings §5, que estaba hecha para una escalera
de paso 2 con Theta(y^2) peldanos.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (D-1) CONTROL: la cota del DP tiene que dar V[0] <= |L_0| real, siempre. Si la supera,
       hay un bug (los ratios son <= 1 y no hay ciclos que ganen).
 (D-2) VEREDICTO: rho_esc en el camino optimo. Criterio fijado ACA: la ruta vive si
       rho_esc se queda ACOTADA LEJOS DE 1 al crecer y (medimos y = 5..8); muere si sube
       hacia 1. Y se reporta el #pasos del camino optimo (la pregunta "pocos saltos
       grandes"), pero el #pasos NO es el criterio: el criterio es el exponente.
 (D-3) EFECTO DE k: subir k agranda el alcance (mas saltos posibles) y encarece cada paso
       (bmax <= C(y,k)C(m-y,k)). Se mide si el neto mejora o empeora rho_esc. Declarado
       antes: si k=2 baja rho_esc respecto de k=1, la palanca de C4 sirve tambien aca.
 (D-4) ARRANQUE HONESTO: el DP arranca SOLO en niveles con masa >= 5 % (lo unico que una
       prueba obtiene por concentracion de phi, que es Chebyshev sobre un funcional
       cuadratico — sin LLT). No se permite arrancar en un nivel de masa despreciable.
─────────────────────────────────────────────────────────────────────────────────
"""
import json
import math
import sys
import time
import random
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


MASA_MIN = 0.05        # (D-4)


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

    fpos = {}      # (j,j') -> #{S in L_j con >=1 vecino en L_j'}
    bmax = {}      # (j,j') -> max sobre S in L_j de #vecinos en L_j'
    posic = list(range(y))
    for i, S in enumerate(todos):
        pS = ph[i]
        Sset = set(S)
        fuera = [w for w in range(m) if w not in Sset]
        cnt = {}
        for rem in combinations(posic, k):
            base = tuple(v for q, v in enumerate(S) if q not in rem)
            for add in combinations(fuera, k):
                pT = ph[idx[tuple(sorted(base + add))]]
                cnt[pT] = cnt.get(pT, 0) + 1
        for pT, c in cnt.items():
            fpos[(pS, pT)] = fpos.get((pS, pT), 0) + 1
            if c > bmax.get((pS, pT), 0):
                bmax[(pS, pT)] = c

    # DP de camino mas ancho: V[j] = mejor cota inferior provable para |L_j|
    logC = math.log(tot)
    V = {}
    gasto = {}     # sum de log bmax acumulado
    pasos = {}
    prev = {}
    for j in niv:
        if masa[j] / tot >= MASA_MIN:
            V[j] = float(masa[j])
            gasto[j] = 0.0
            pasos[j] = 0
    for _ in range(len(niv) + 2):
        cambio = False
        for (j, jp), np_ in fpos.items():
            if j not in V or jp == j:
                continue
            b = bmax[(jp, j)]                     # max sobre L_j' de vecinos en L_j
            cand = V[j] * (np_ / masa[j]) / b
            if cand > V.get(jp, 0.0) + 1e-12:
                V[jp] = cand
                gasto[jp] = gasto[j] + math.log(b)
                pasos[jp] = pasos[j] + 1
                prev[jp] = j
                cambio = True
        if not cambio:
            break

    n0 = masa.get(0, 0)
    v0 = V.get(0, 0.0)
    cam = []
    j = 0
    while j in prev:
        cam.append(j)
        j = prev[j]
    cam.append(j)
    cam.reverse()
    rho = gasto.get(0, float('nan')) / logC
    alcance = max((abs(j - jp) for (j, jp) in bmax if j == 0), default=0)
    jpico = max(niv, key=lambda j: masa[j])
    print(f"\n{'='*100}")
    print(f"m={m} y={y} k={k}   C={tot}   grado={grado}   |L_0|={n0}   "
          f"j_pico={jpico} (masa {masa[jpico]/tot:.3f})   alcance desde L_0={alcance}   "
          f"({time.time()-t0:.1f}s)")
    print(f"  (D-1) V[0] = {v0:.3f}   vs |L_0| = {n0}   "
          f"{'OK' if v0 <= n0 + 1e-6 else 'VIOLA -> bug'}")
    print(f"  (D-2) camino optimo {cam}   pasos={pasos.get(0,-1)}   "
          f"gasto=log(prod bmax)={gasto.get(0,float('nan')):.3f}   log C={logC:.3f}   "
          f"rho_esc={rho:.4f}")
    print(f"        arranca en j={cam[0] if cam else None} con masa "
          f"{masa[cam[0]]/tot if cam else 0:.3f}  (minimo permitido {MASA_MIN})")
    return dict(m=m, y=y, k=k, C=tot, n0=n0, V0=v0, camino=cam, pasos=pasos.get(0, -1),
                gasto=gasto.get(0, None), logC=logC, rho=rho, alcance=alcance,
                jpico=jpico, masa={str(j): masa[j] for j in niv})


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "switch_dp.json"
    confs = [(16, 5, 1), (16, 6, 1), (16, 6, 2), (16, 6, 3), (18, 6, 1), (18, 6, 2),
             (20, 5, 1), (20, 6, 1), (20, 6, 2), (20, 7, 1), (20, 8, 1), (22, 6, 1),
             (20, 7, 2)]
    res = []
    for (m, y, k) in confs:
        a = gnp(m, random.Random(82))
        res.append(corre(a, m, y, k))
        with open(salida, "w") as f:
            json.dump(res, f, indent=1)
        sys.stdout.flush()
    print("\n--- resumen (D-2)/(D-3): rho_esc por (m,y,k) ---")
    for r in res:
        print(f"  m={r['m']:>3} y={r['y']} k={r['k']}   pasos={r['pasos']}  "
              f"rho_esc={r['rho']:.4f}   V0/|L_0|={r['V0']/r['n0'] if r['n0'] else 0:.4f}")
    print(f"\nlisto -> {salida}")


if __name__ == "__main__":
    main()
