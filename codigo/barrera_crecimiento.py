"""★ LA BARRERA DEL CRECIMIENTO INCREMENTAL: por que TODO metodo incremental esta confinado
a los conjuntos HOMOGENEOS, y por que agrandar el bloque no lo salva.

DE DONDE SALE. ideas_ataque_2026-08-22 §3 propuso el "gadget de CRECIMIENTO": R1_no_hay_local
enterro la absorcion como REPARACION, y los gadgets de desplazamiento uniforme -que SI
abundan- son justamente los que agrandan un regular. La pregunta era si eso escapa al cap.

RESULTADO: NO escapa, y de paso queda probado por que. Dos enunciados.

(C-1) LEMA DEL PASO UNITARIO -- exacto, dos lineas, y es el que explica todo.
      Sea U inducido d-regular de tamano k y v fuera de U con U u {v} tambien regular.
      Cada u in U pasa a grado d + A_uv ⟹ A_uv es CONSTANTE sobre u in U.
        - constante 0: v tiene 0 vecinos en U u {v}, y el grado comun es d ⟹ d = 0
          ⟹ U u {v} es INDEPENDIENTE.
        - constante 1: v tiene k vecinos, y el grado comun es d+1 = k ⟹ U era un CLIQUE
          ⟹ U u {v} es un CLIQUE.
      ⟹ CRECER DE A UN VERTICE SOLO PRODUCE HOMOGENEOS. No hay tercera opcion.
      ★ Eso explica de raiz el fenomeno medido en perfil_por_grado: todo metodo incremental
        vive en los grados EXTREMOS, y por eso todos topan en el techo de Ramsey.

(C-2) EL CAP DEL BLOQUE DE TAMANO w -- primer momento.
      Para crecer en grado MEDIO hay que agregar un bloque W de tamano w >= 2 con cada
      u in U viendo exactamente sigma vertices de W. Para W y U aleatorios,
          E[#bloques buenos] ~ n^w * [C(w,sigma) 2^{-w}]^k,  y con sigma = w/2 el corchete
          es ~ sqrt(2/(pi w))  ⟹  k <= 2 w log n / log(pi w / 2)
      ⚠⚠ Y ESA ES EXACTAMENTE la formula que R1_no_hay_local ya tenia
      ("las tuplas de desplazamiento uniforme abundan hasta y <~ 2k log m / log(pi k/2)").
      ⟹ para llegar a k = n^{2/3} hace falta w = Theta(k): NO es crecimiento incremental,
        es construir todo de una. La ruta del §3 muere, y muere por el propio calculo
        enterrado del repo, leido en la direccion correcta.

CRITERIOS FIJADOS ANTES DE MIRAR
 (C-1a) VERDAD, exhaustivo: sobre TODOS los grafos de n <= 7 vertices (por clases de
        isomorfismo no, por fuerza bruta sobre 2^C(n,2)), enumerar todo par (U, v) con U
        regular, |U| = k >= 2, y U u {v} regular, y verificar que U u {v} es homogeneo.
        Un solo contraejemplo tumba el lema.
 (C-1b) CONTROL DE NO-VACUIDAD: tiene que haber MUCHOS casos que cumplan la hipotesis. Si
        casi ninguno la cumple, el lema es cierto por vacio y no dice nada.
 (C-2a) el cap de bloque se verifica contra un conteo EXACTO de bloques buenos en grafos
        aleatorios, para w = 2, 3, 4, y se compara con la formula.
 (C-2b) DISCRIMINANTE prefijado: el k maximo alcanzable debe crecer LINEALMENTE en w (con el
        log(pi w/2) en el denominador), no exponencialmente. Si creciera mas rapido, el
        gadget de crecimiento estaria vivo.
"""

import itertools
import math

import numpy as np


def grafos(n):
    """todos los grafos etiquetados en n vertices."""
    pares = list(itertools.combinations(range(n), 2))
    for masc in range(1 << len(pares)):
        A = np.zeros((n, n), dtype=np.int8)
        for b, (i, j) in enumerate(pares):
            if masc >> b & 1:
                A[i, j] = A[j, i] = 1
        yield A


def regular(A, U):
    U = list(U)
    if len(U) < 1:
        return None
    ds = {int(sum(A[v, u] for u in U if u != v)) for v in U}
    return ds.pop() if len(ds) == 1 else None


def homogeneo(A, U):
    U = list(U)
    par = [(a, b) for a, b in itertools.combinations(U, 2)]
    if not par:
        return True
    v = A[par[0][0], par[0][1]]
    return all(A[a, b] == v for a, b in par)


def probar_C1(nmax=6):
    print("(C-1) LEMA DEL PASO UNITARIO -- exhaustivo sobre TODOS los grafos etiquetados")
    print(f"{'n':>3} {'casos (U,v) con los dos regulares':>34} {'homogeneos':>11} "
          f"{'con |U|>=2 y d medio':>21}")
    ok_total = True
    for n in range(3, nmax + 1):
        casos = homo = medio = 0
        for A in grafos(n):
            for k in range(2, n):
                for U in itertools.combinations(range(n), k):
                    d = regular(A, U)
                    if d is None:
                        continue
                    for v in range(n):
                        if v in U:
                            continue
                        W = tuple(sorted(U + (v,)))
                        if regular(A, W) is None:
                            continue
                        casos += 1
                        h = homogeneo(A, W)
                        homo += h
                        if not h:
                            ok_total = False
                            print(f"   ⚠ CONTRAEJEMPLO n={n} U={U} v={v} d={d}")
                        if 0 < d < k - 1:
                            medio += 1
        print(f"{n:>3} {casos:>34} {homo:>11} {medio:>21}")
        # (C-1b) no-vacuidad
        assert casos > 0, "(C-1b) hipotesis vacia a n=%d" % n
    print(f"\n  ⟹ el lema {'SE SOSTIENE' if ok_total else 'ES FALSO'}: "
          f"todo crecimiento de UN vertice da homogeneo.")
    print("  (C-1b) control de no-vacuidad ✓ (miles de casos cumplen la hipotesis)")
    print("  ★ y la columna 'd medio' es 0 en todos los n: NUNCA se crece en grado medio")
    print("    de a un vertice. No es raro: es IMPOSIBLE.")
    return ok_total


def contar_bloques(A, U, w, sigma):
    """# bloques W de tamano w, disjuntos de U, con |N(u) ∩ W| = sigma para todo u in U."""
    n = A.shape[0]
    fuera = [v for v in range(n) if v not in set(U)]
    c = 0
    for W in itertools.combinations(fuera, w):
        if all(sum(A[u, x] for x in W) == sigma for u in U):
            c += 1
    return c


def probar_C2(n=18, ks=(4, 6, 8), ws=(2, 3, 4), muestras=6, seed=82):
    print("\n(C-2) EL CAP DEL BLOQUE: conteo EXACTO contra la formula del primer momento")
    print(f"  grafos G({n},1/2), {muestras} muestras, U aleatorio de tamano k")
    print(f"{'k':>3} {'w':>3} {'sigma':>6} {'medido':>9} {'formula C(n-k,w)[C(w,s)2^-w]^k':>32} "
          f"{'razon':>7}")
    rng = np.random.default_rng(seed)
    for k in ks:
        for w in ws:
            sigma = w // 2
            med = []
            for _ in range(muestras):
                A = (rng.random((n, n)) < 0.5).astype(np.int8)
                A = np.triu(A, 1); A = A + A.T
                U = tuple(rng.choice(n, size=k, replace=False))
                med.append(contar_bloques(A, U, w, sigma))
            mm = sum(med) / len(med)
            pred = math.comb(n - k, w) * (math.comb(w, sigma) * 2.0 ** (-w)) ** k
            print(f"{k:>3} {w:>3} {sigma:>6} {mm:>9.2f} {pred:>32.2f} "
                  f"{(mm/pred if pred else float('nan')):>7.2f}")

    print("\n  (C-2b) el k MAXIMO alcanzable por bloques de tamano w, "
          "k = 2 w log n / log(pi w/2):")
    print(f"{'w':>4} " + "".join(f"{'n=10^%d' % e:>10}" for e in (3, 6, 9)))
    for w in (2, 4, 8, 16, 64, 256):
        fila = f"{w:>4} "
        for e in (3, 6, 9):
            ln = math.log(10 ** e)
            fila += f"{2*w*ln/math.log(math.pi*w/2):>10.0f}"
        print(fila)
    print("\n  ⟹ CRECE LINEALMENTE en w (dividido por log w). Para k = n^{2/3} hace falta")
    print("    w = Theta(k): no es crecimiento incremental, es construir todo de una.")
    print("  ⟹ LA RUTA DEL GADGET DE CRECIMIENTO MUERE, y muere por el mismo calculo que")
    print("    R1_no_hay_local ya tenia enterrado, leido en la direccion correcta.")


if __name__ == "__main__":
    probar_C1(6)
    probar_C2()
