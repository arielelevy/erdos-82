"""P16: la jerarquia de LASSERRE nivel 2 sobre  min_{|S|=s} Var(deg_S).

DE DONDE SALE. plan_iteraciones_2026-08-07 §P16, escrita hace dos semanas y NUNCA CORRIDA:
  «min_{|S|=s} Var(deg_S) es un cuartico en 0/1 -- tratable por jerarquia de Lasserre nivel 2
   en m <= 30. Dos productos: (a) si el SDP da cota inferior > 0 para s >> m^{2/3} en hosts
   aleatorios, hay un CERTIFICADO DUAL SOS -- la obstruccion en forma algebraica legible, que
   es lo que ninguna rama logro; (b) comparar el optimo SDP contra el exacto dice si la
   relajacion "ve" la escala m^{2/3}. Corte: si Lasserre-2 da 0 para todo s (relajacion
   ciega), subir un nivel una sola vez y cerrar.»
Y su estado en el mismo documento: «P16/P17: seguros de vida... son los UNICOS mecanismos
independientes del conteo; se activan solo si el frente central se atasca.»

⟹ SE ACTIVA AHORA. El frente central esta atascado (22/08), y la barrera del crecimiento
incremental dice ademas que hay que ir a metodos GLOBALES: Lasserre es exactamente eso.

EL OBJETO. Con x el indicador de S y |S| = s:
    sum_{v in S} deg_S(v)  = x^T A x                                  (grado 2)
    sum_{v in S} deg_S(v)^2 = sum_v x_v (A x)_v^2                     (grado 3)
    Var(deg_S) = (1/s) sum_v x_v (Ax)_v^2  -  (1/s^2) (x^T A x)^2     (grado 4)
S es regular  <=>  Var = 0, y Var >= 0 siempre (Cauchy-Schwarz). O sea #82 es
«minimizar un cuartico NO NEGATIVO sobre el cubo», y el certificado de que el minimo es > 0
es exactamente un certificado SOS: la obstruccion en forma algebraica.

CRITERIOS FIJADOS ANTES DE MIRAR
 (L-1) VERDAD: el valor exacto de min Var se calcula por FUERZA BRUTA sobre todos los
       C(m,s) subconjuntos. Sin heuristica. Y el SDP tiene que dar <= exacto SIEMPRE (es
       una relajacion): si alguna celda lo viola, hay un bug y se aborta.
 (L-2) EL DISCRIMINANTE, prefijado, y es el de P16:
         SDP > 0 en algun s donde el exacto > 0   -> la relajacion VE la obstruccion
                                                     => hay certificado dual SOS
         SDP = 0 para TODO s                      -> RELAJACION CIEGA. Por el corte de P16
                                                     se sube un nivel UNA vez y se cierra.
 (L-3) el numero que interesa de verdad: el mayor s con SDP = 0 contra el mayor s con
       exacto = 0 (que es F). La brecha entre los dos ES la ceguera de la relajacion.
 (L-4) CONTROL: se corre en G(m,1/2) Y en el minimizador certificado de la grilla.
 (L-6) ⚠⚠ NO-VACUIDAD, y casi me lo como: la relajacion tiene ~m^4/24 variables. Si
       C(m,s) <= #variables, la relajacion tiene MAS grados de libertad que puntos tiene el
       problema exacto, y que sea AJUSTADA no dice nada. A m=10, s=7: C(10,7)=120 contra 386
       variables => vacuo. Se exige C(m,s) / #vars >= 10 para leer la celda.
 (L-5) ALCANCE: la matriz de momentos tiene 1 + m + C(m,2) filas => m <= 22 en local.
       Es pre-asintotico y se declara.
"""

import argparse
import itertools
import json
import math
import time

import numpy as np


def subconjuntos_hasta(m, r):
    idx, lst = {}, []
    for t in range(r + 1):
        for S in itertools.combinations(range(m), t):
            idx[S] = len(lst)
            lst.append(S)
    return idx, lst


def exacto_min_var(A, s):
    """min Var(deg_S) sobre |S| = s, por FUERZA BRUTA. (min, #regulares)."""
    m = A.shape[0]
    mejor, nreg = None, 0
    for S in itertools.combinations(range(m), s):
        sub = A[np.ix_(S, S)]
        d = sub.sum(axis=1).astype(np.float64)
        v = float(((d - d.mean()) ** 2).mean())
        if v == 0.0:
            nreg += 1
        if mejor is None or v < mejor:
            mejor = v
    return mejor, nreg


def lasserre2(A, s, solver="SCS", verbose=False):
    """Cota INFERIOR de min Var por Lasserre nivel 2. Devuelve (valor, estado)."""
    import cvxpy as cp
    m = A.shape[0]
    idx4, _ = subconjuntos_hasta(m, 4)
    idx2, lst2 = subconjuntos_hasta(m, 2)
    N = len(lst2)
    y = cp.Variable(len(idx4))

    # matriz de momentos: M[S,T] = y_{S union T}
    # ⚠ la version con y[plano] (indexado fancy de cvxpy) DENSIFICA una seleccion de
    #   N^2 x #vars: a m=22 son 64516 x 9109 = 588M entradas -> CLARABEL pidio 10 GB y
    #   reviento. Con una seleccion SPARSE explicita son N^2 no-ceros.
    from scipy.sparse import csr_matrix
    plano = np.zeros(N * N, dtype=np.int64)
    for a, S in enumerate(lst2):
        for b, T in enumerate(lst2):
            plano[a * N + b] = idx4[tuple(sorted(set(S) | set(T)))]
    Sel = csr_matrix((np.ones(N * N), (np.arange(N * N), plano)),
                     shape=(N * N, len(idx4)))
    M = cp.reshape(Sel @ y, (N, N), order="C")

    # objetivo: (1/s) T1 - (1/s^2) T2, como funcional lineal de y
    coef = np.zeros(len(idx4))
    for v in range(m):
        Nv = np.flatnonzero(A[v])
        for i in Nv:
            for j in Nv:
                coef[idx4[tuple(sorted({v, int(i), int(j)}))]] += 1.0 / s
    ar = [(int(i), int(j)) for i in range(m) for j in range(i + 1, m) if A[i, j]]
    for (i1, j1) in ar:
        for (i2, j2) in ar:
            coef[idx4[tuple(sorted({i1, j1, i2, j2}))]] -= 4.0 / (s * s)

    # localizantes de  sum_v x_v = s  contra todo monomio de grado <= 3, en UNA matriz
    filas, cols, dat = [], [], []
    r = 0
    for t in range(0, 4):
        for S in itertools.combinations(range(m), t):
            for v in range(m):
                filas.append(r); cols.append(idx4[tuple(sorted(set(S) | {v}))]); dat.append(1.0)
            filas.append(r); cols.append(idx4[S]); dat.append(-float(s))
            r += 1
    Loc = csr_matrix((dat, (filas, cols)), shape=(r, len(idx4)))
    cons = [M >> 0, y[idx4[()]] == 1, y >= 0, Loc @ y == 0]
    pr = cp.Problem(cp.Minimize(coef @ y), cons)
    try:
        pr.solve(solver=solver, verbose=verbose)
    except Exception as e:
        return None, f"error:{type(e).__name__}"
    return (None if pr.value is None else float(pr.value)), pr.status


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=14)
    ap.add_argument("--ss", default="")
    ap.add_argument("--solver", default="SCS")
    ap.add_argument("--out", default="resultados_funsearch/P16_lasserre.json")
    a = ap.parse_args()

    m = a.m
    rng = np.random.default_rng(82)
    A = (rng.random((m, m)) < 0.5).astype(np.int8)
    A = np.triu(A, 1); A = A + A.T
    ss = ([int(x) for x in a.ss.split(",")] if a.ss
          else list(range(3, m + 1)))

    print(f"P16 -- Lasserre nivel 2 sobre min Var(deg_S).  G({m},1/2), semilla 82")
    print(f"matriz de momentos: {1 + m + m*(m-1)//2} x {1 + m + m*(m-1)//2}   "
          f"variables: {sum(math.comb(m, t) for t in range(5))}")
    print(f"\n{'s':>3} {'exacto min Var':>15} {'#regulares':>11} {'Lasserre-2':>12} "
          f"{'estado':>10} {'ve la obstr?':>13} {'seg':>7}")
    res = []
    for s in ss:
        t0 = time.time()
        ex, nreg = exacto_min_var(A, s)
        lb, st = lasserre2(A, s, a.solver)
        # (L-1) una relajacion NUNCA puede superar al exacto
        if lb is not None and lb > ex + 1e-4:
            print(f"  ⚠⚠ (L-1) VIOLADA a s={s}: SDP {lb:.6f} > exacto {ex:.6f}. BUG. Aborto.")
            break
        ve = ("--" if lb is None else
              ("SI" if (ex > 1e-9 and lb > 1e-6) else
               ("ciega" if ex > 1e-9 else "n/a (hay regular)")))
        razon = math.comb(m, s) / sum(math.comb(m, t) for t in range(5))
        r = {"m": m, "s": s, "exacto": ex, "n_regulares": nreg, "razon_L6": round(razon, 1),
             "lasserre2": lb, "estado": st, "ve": ve,
             "segundos": round(time.time() - t0, 1)}
        res.append(r); json.dump(res, open(a.out, "w"), indent=1)
        gap = ("  --" if lb is None else f"{ex - lb:9.6f}")
        marca = "" if razon >= 10 else "   <- (L-6) VACUO"
        print(f"{s:>3} {razon:>12.1f} {ex:>15.6f} {nreg:>5} "
              f"{('%12.6f' % lb) if lb is not None else '          --'} {gap:>9} "
              f"{ve:>13} {r['segundos']:>7.1f}{marca}", flush=True)

    con = [r for r in res if r["exacto"] > 1e-9 and r["lasserre2"] is not None
           and r["razon_L6"] >= 10]
    print(f"\n=== (L-2) DISCRIMINANTE sobre las {len(con)} celdas con exacto > 0 ===")
    vистas = [r for r in con if r["lasserre2"] > 1e-6]
    print(f"  Lasserre-2 > 0 en {len(vистas)}/{len(con)}")
    if not con:
        print("  ⚠ SIN CELDAS INFORMATIVAS: en todos los s medidos EXISTE un conjunto")
        print("    regular, asi que el exacto es 0 y no hay obstruccion que ver. Hay que")
        print("    correr con s POR ENCIMA de F. No se lee ningun veredicto.")
    elif vистas:
        print("  -> LA RELAJACION VE LA OBSTRUCCION en al menos un s ⟹ hay certificado")
        print("     dual SOS, que es el producto (a) de P16.")
    else:
        print("  -> RELAJACION CIEGA: da 0 en todos. Por el corte de P16, subir UN nivel")
        print("     una sola vez y cerrar la rama.")
    if res:
        cero_sdp = [r["s"] for r in res if r["lasserre2"] is not None
                    and r["lasserre2"] <= 1e-6]
        cero_ex = [r["s"] for r in res if r["exacto"] <= 1e-9]
        print(f"\n=== (L-3) la BRECHA, que es la ceguera ===")
        print(f"  mayor s con exacto = 0  (= F):        {max(cero_ex) if cero_ex else '-'}")
        print(f"  mayor s con Lasserre-2 = 0:           {max(cero_sdp) if cero_sdp else '-'}")
    print(f"\n(L-5) ALCANCE: m = {m}, pre-asintotico. Se declara.")


if __name__ == "__main__":
    main()
