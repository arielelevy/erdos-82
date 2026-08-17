"""SWITCHINGS: la MATRIZ de transiciones entre niveles de phi — la medicion que decide.

POR QUE. R1_switchings §4 dejo dicho que mi lectura por escalera estaba mal (un 1-swap SALTA
varios niveles) y que hay que medir E(j -> j'). Y hay una cuenta que cambia que buscar:

  UN SOLO SALTO j -> 0:   |L_0| >= E(j->0) / max_{S' in L_0} b_j(S')
  y como E(j->0) = sum_{S' in L_0} b_j(S') = |L_0| * avg_b_j:
      cota / |L_0|  =  avg_b_j / max_b_j
  o sea que la PERDIDA de un salto unico es UN cociente, y b_j <= y*(m-y) = el grado del
  grafo de k-swaps ⟹ la perdida es a lo sumo POLINOMIAL, nunca exponencial.
  El exp(-Theta(y^2)) del riesgo registrado lo generaba la ESCALERA FINA, no el metodo.

LO QUE UNA PRUEBA NECESITARIA (y es lo que hay que ver si esta disponible):
  (i)  |L_j| >= c * C(m,y) para algun j   ← concentracion de phi (funcional cuadratico,
       Chebyshev; NO hace falta LLT: es justo lo que R1_LLT_no_transporta dejo disponible)
  (ii) una FRACCION POSITIVA de L_j tiene al menos un k-swap a phi = 0  ← disponibilidad,
       sabor C4, pero ahora solo para una fraccion (las trampas tienen a(S)=0 y no rompen)
  ⟹ cota_prov(j) = |L_j| * frac{a>0} / max_b(0->j)

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (T-1) SIMETRIA: E(j->j') == E(j'->j) exacto (el grafo de k-swaps es no dirigido).
       Si falla, el enumerador esta roto.
 (T-2) GRADO: sum_{j'} E(j->j') == |L_j| * grado, con grado = C(y,k)*C(m-y,k).
 (T-3) CONTROL DE IDENTIDAD: cota_med(j) = E(j->0)/max_b debe dar exactamente
       |L_0| * avg_b/max_b, y ser <= |L_0| siempre (es una cota inferior).
 (T-4) DISPONIBILIDAD (lo que decide): existe j con masa |L_j|/C(m,y) >= 1 % y
       frac{a>0} >= 1 %? Si los unicos j con a>0 son los j chiquitos mientras la masa
       vive lejos, el salto grande NO esta disponible con este k y hay que subir k.
 (T-5) ESCALADO EN y: la perdida avg_b/max_b en el mejor j, a y = 4..8. Si decae por un
       factor constante por cada +1 en y, es exponencial y la ruta muere. Si es plana o
       ~1/poly(y), la ruta vive. ESTE es el criterio, y esta escrito antes de medir.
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


def corre(a, m, y, k=1):
    t0 = time.time()
    todos = list(combinations(range(m), y))
    idx = {S: i for i, S in enumerate(todos)}
    ph = [phi(degs_de(a, S), y) for S in todos]
    niveles = sorted(set(ph))
    masa = {j: 0 for j in niveles}
    for p in ph:
        masa[p] += 1
    grado = math.comb(y, k) * math.comb(m - y, k)

    E = {}                      # (j, j') -> #aristas
    a_pos = {j: 0 for j in niveles}   # #{S in L_j : tiene vecino en L_0}
    a_tot = {j: 0 for j in niveles}   # sum_{S in L_j} a(S)
    bmax = {j: 0 for j in niveles}    # max_{S' in L_0} #vecinos en L_j
    posic = list(range(y))

    for i, S in enumerate(todos):
        pS = ph[i]
        Sset = set(S)
        fuera = [w for w in range(m) if w not in Sset]
        cnt = {}
        for rem in combinations(posic, k):
            base = tuple(v for q, v in enumerate(S) if q not in rem)
            for add in combinations(fuera, k):
                T = tuple(sorted(base + add))
                pT = ph[idx[T]]
                cnt[pT] = cnt.get(pT, 0) + 1
        for pT, c in cnt.items():
            E[(pS, pT)] = E.get((pS, pT), 0) + c
        c0 = cnt.get(0, 0)
        if c0:
            a_pos[pS] += 1
            a_tot[pS] += c0
        if pS == 0:
            for pT, c in cnt.items():
                if c > bmax[pT]:
                    bmax[pT] = c

    n0 = masa.get(0, 0)
    tot = len(todos)
    # controles
    sim = all(E.get((j, jp), 0) == E.get((jp, j), 0) for j in niveles for jp in niveles)
    gr = all(sum(c for (j, jp), c in E.items() if j == jj) == masa[jj] * grado for jj in niveles)

    print(f"\n{'='*96}")
    print(f"m={m} y={y} k={k}   C(m,y)={tot}   grado={grado}   |L_0|={n0}   "
          f"niveles={niveles[:12]}   ({time.time()-t0:.1f}s)")
    print(f"(T-1) simetria E(j->j')=E(j'->j): {'OK' if sim else 'ROTO'}    "
          f"(T-2) grado por fila: {'OK' if gr else 'ROTO'}")
    print(f"\n{'j':>4} {'|L_j|':>8} {'masa':>8} {'frac a>0':>9} {'avg a':>8} "
          f"{'E(j->0)':>9} {'avg b':>8} {'max b':>6} {'perdida':>8} "
          f"{'cota_med':>9} {'cota_prov':>10}")
    filas = []
    for j in niveles:
        Lj = masa[j]
        ej0 = E.get((j, 0), 0)
        fp = a_pos[j] / Lj
        aa = a_tot[j] / Lj
        ab = ej0 / n0 if n0 else 0.0
        bm = bmax[j]
        perd = ab / bm if bm else 0.0
        cm = ej0 / bm if bm else 0.0
        cp = Lj * fp / bm if bm else 0.0
        filas.append(dict(j=j, Lj=Lj, masa=Lj / tot, frac_pos=fp, avg_a=aa, E_j0=ej0,
                          avg_b=ab, max_b=bm, perdida=perd, cota_med=cm, cota_prov=cp))
        print(f"{j:>4} {Lj:>8} {Lj/tot:>8.4f} {fp:>9.4f} {aa:>8.3f} {ej0:>9} "
              f"{ab:>8.3f} {bm:>6} {perd:>8.4f} {cm:>9.1f} {cp:>10.1f}")

    utiles = [f for f in filas if f["j"] > 0 and f["max_b"] > 0]
    if utiles:
        mejor = max(utiles, key=lambda f: f["cota_prov"])
        print(f"\n(T-3) control: cota_med <= |L_0| en todos: "
              f"{'OK' if all(f['cota_med'] <= n0 + 1e-9 for f in filas) else 'VIOLA'}")
        print(f"(T-4) MEJOR SALTO UNICO: j={mejor['j']}  masa={mejor['masa']:.4f}  "
              f"frac a>0={mejor['frac_pos']:.4f}  max_b={mejor['max_b']}  "
              f"cota_prov={mejor['cota_prov']:.1f} vs |L_0|={n0}  "
              f"ratio={mejor['cota_prov']/n0 if n0 else float('nan'):.4f}")
        print(f"(T-5) perdida avg_b/max_b en el mejor j = {mejor['perdida']:.4f}   "
              f"(piso trivial 1/grado = {1/grado:.2e})")
        disp = [f for f in utiles if f["masa"] >= 0.01 and f["frac_pos"] >= 0.01]
        print(f"      niveles con masa>=1% y frac a>0>=1%: {[f['j'] for f in disp]}  "
              f"⟹ salto grande {'DISPONIBLE' if disp else 'NO disponible con este k'}")
    else:
        mejor = None
        print("\n(T-4) ningun nivel j>0 conecta con L_0 con este k")
    return dict(m=m, y=y, k=k, C=tot, n0=n0, grado=grado, sim=sim, grado_ok=gr,
                filas=filas, mejor=mejor)


def main():
    salida = sys.argv[1] if len(sys.argv) > 1 else "switch_matriz.json"
    confs = [(16, 4, 1), (16, 5, 1), (16, 6, 1), (18, 6, 1), (20, 6, 1),
             (20, 4, 1), (20, 5, 1), (20, 7, 1), (20, 8, 1), (22, 6, 1),
             (16, 6, 2), (16, 5, 2), (18, 6, 2)]
    res = []
    for (m, y, k) in confs:
        a = gnp(m, random.Random(82))
        try:
            res.append(corre(a, m, y, k))
        except MemoryError:
            print(f"MemoryError en m={m} y={y} k={k}")
        with open(salida, "w") as f:
            json.dump(res, f, indent=1)
        sys.stdout.flush()
    print(f"\nlisto -> {salida}")


if __name__ == "__main__":
    main()
