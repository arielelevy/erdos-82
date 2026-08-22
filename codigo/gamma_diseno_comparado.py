"""Cual de los tres modelos decide «existe inducido regular de tamano k» mas rapido.

POR QUE EXISTE ESTE SCRIPT. Yo diagnostique que la corrida gamma v1 era artefacto de
presupuesto (la cota inferior salio NO MONOTONA: 19, 19, 18 a m = 48, 64, 80) y propuse
como arreglo poner `d` como VARIABLE del modelo, para hacer UN solve por k en vez de d+2.
La comparacion SEED A SEED contra la v1 dice que el arreglo es una REGRESION:

    m    seed  v1 lo  v2 lo   v1 s   v2 s
   24   24082     14     14      1      1     identicos
   32   32082     16     16     19     47     identicos, v2 2,5x MAS LENTO
   48   48083     19     18    890   1814     v2 PEOR y 2x mas lento

⟹ el diagnostico (presupuesto) sigue en pie, pero MI ARREGLO NO ERA EL ARREGLO. Fijar `d`
le da al solver una propagacion mucho mas fuerte (cada vertice elegido tiene EXACTAMENTE d
vecinos en U); con `d` libre el modelo es mas flojo y el espacio mas grande. El costo de
los d+2 solves se paga con creces en propagacion.

LA HIPOTESIS QUE ESTE SCRIPT TESTEA. Lo caro de la v1 no es fijar `d`: es BARRER LOS d
IMPOSIBLES. En un grafo de grados {d, d+1}, un inducido de tamano k tiene grado esperado
~ k*d/m, y los d lejos de ese valor son solves perdidos. Un barrido en VENTANA alrededor
de k*d/m deberia dar lo mejor de los dos: propagacion fuerte Y pocos solves.

CRITERIOS FIJADOS ANTES
 (D-1) VERDAD: todo testigo se verifica a mano (|U| = k y grados inducidos todos iguales).
 (D-2) los tres modelos tienen que dar la MISMA respuesta donde los tres deciden. Si uno
       difiere en un SAT, hay un bug; si difiere por timeout, es presupuesto y se anota.
 (D-3) el discriminante es SEGUNDOS HASTA LA PRIMERA RESPUESTA, no el numero de solves.
 (D-4) se mide sobre el mismo grafo y el mismo k para los tres.
 (D-5) ⚠ y se registra QUE d gana, para saber si la ventana es realmente angosta.
"""

import argparse
import time

import numpy as np

from vm_gamma_spread1 import spread1_graph


def _base(A, k):
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    mod.Add(sum(x) == k)
    return mod, x, m


def modelo_d_fijo(A, k, dd):
    mod, x, m = _base(A, k)
    for i in range(m):
        vec = [x[j] for j in range(m) if j != i and A[i, j]]
        if vec:
            mod.Add(sum(vec) == dd).OnlyEnforceIf(x[i])
        elif dd != 0:
            mod.Add(x[i] == 0)
    return mod, x


def modelo_d_variable(A, k):
    from ortools.sat.python import cp_model
    mod, x, m = _base(A, k)
    D = mod.NewIntVar(0, k - 1, "D")
    for i in range(m):
        vec = [x[j] for j in range(m) if j != i and A[i, j]]
        gi = mod.NewIntVar(0, max(1, len(vec)), f"g{i}")
        mod.Add(gi == sum(vec)) if vec else mod.Add(gi == 0)
        mod.Add(gi == D).OnlyEnforceIf(x[i])
    return mod, x


def _resolver(mod, x, A, k, limite, workers):
    from ortools.sat.python import cp_model
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite
    s.parameters.num_search_workers = workers
    est = s.Solve(mod)
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [i for i in range(A.shape[0]) if s.Value(x[i])]
        ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
        assert len(U) == k and len(set(ds)) == 1, "(D-1) testigo INVALIDO"
        return True, ds[0]
    if est == cp_model.INFEASIBLE:
        return False, None
    return None, None


def via_barrido(A, k, dmax, limite, workers, ventana=None, centro=None):
    """Barre d. Si `ventana` es None barre TODO (la v1); si no, barre centro +- ventana,
    en orden de distancia creciente al centro (los d plausibles primero)."""
    t0 = time.time()
    orden = list(range(0, min(k - 1, dmax) + 1))
    if ventana is not None:
        c = centro if centro is not None else 0
        orden = [d for d in orden if abs(d - c) <= ventana]
        orden.sort(key=lambda d: abs(d - c))
    incierto = False
    for n, dd in enumerate(orden, 1):
        mod, x = modelo_d_fijo(A, k, dd)
        r, di = _resolver(mod, x, A, k, limite, workers)
        if r is True:
            return True, di, n, time.time() - t0
        if r is None:
            incierto = True
    return (None if incierto else False), None, len(orden), time.time() - t0


def via_variable(A, k, limite, workers):
    t0 = time.time()
    mod, x = modelo_d_variable(A, k)
    r, di = _resolver(mod, x, A, k, limite, workers)
    return r, di, 1, time.time() - t0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=48)
    ap.add_argument("--ks", default="16,17,18,19,20")
    ap.add_argument("--limite", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--seed", type=int, default=48083)
    a = ap.parse_args()

    m = a.m
    d = max(2, (m - 3) // 2)
    A = spread1_graph(m, d, a.seed)
    gr = A.sum(axis=1)
    assert gr.max() - gr.min() == 1, "(V-1) el grafo no es spread 1"
    print(f"m = {m}  d = {d}  grados {gr.min()}-{gr.max()}  seed {a.seed}")
    print(f"limite {a.limite}s por solve  ·  {a.workers} workers")
    print()
    print(f"{'k':>4} {'d~ = k*d/m':>11} | {'TODO d':>19} | {'ventana +-3':>19} | "
          f"{'d variable':>19}")
    print(f"{'':>4} {'':>11} | {'resp  d  #s   seg':>19} | {'resp  d  #s   seg':>19} | "
          f"{'resp  d  #s   seg':>19}")
    tot = [0.0, 0.0, 0.0]
    for k in [int(x) for x in a.ks.split(",")]:
        centro = round(k * d / m)
        fila = []
        for etq, fn in (("todo", lambda: via_barrido(A, k, d + 1, a.limite, a.workers)),
                        ("vent", lambda: via_barrido(A, k, d + 1, a.limite, a.workers,
                                                     ventana=3, centro=centro)),
                        ("var", lambda: via_variable(A, k, a.limite, a.workers))):
            r, di, ns, seg = fn()
            fila.append((r, di, ns, seg))
        # (D-2) coherencia entre los tres donde los tres deciden
        vs = [f[0] for f in fila if f[0] is not None]
        if len(set(vs)) > 1:
            # la ventana puede dar False por no haber barrido el d bueno: no es bug
            assert fila[0][0] is None or fila[2][0] is None or fila[0][0] == fila[2][0], \
                "(D-2) TODO-d y d-variable discrepan: BUG"
        for i, f in enumerate(fila):
            tot[i] += f[3]
        def fmt(f):
            r = {True: "SAT", False: "UNS", None: "---"}[f[0]]
            return f"{r:>4} {str(f[1]):>3} {f[2]:>3} {f[3]:>7.1f}"
        print(f"{k:>4} {centro:>11} | {fmt(fila[0]):>19} | {fmt(fila[1]):>19} | "
              f"{fmt(fila[2]):>19}")
    print()
    print(f"{'TOTAL segundos':>17}   todo-d {tot[0]:8.1f}   ventana {tot[1]:8.1f}   "
          f"variable {tot[2]:8.1f}")
    mejor = ["todo-d", "ventana", "d variable"][min(range(3), key=lambda i: tot[i])]
    print(f"(D-3) el mas rapido hasta la primera respuesta: {mejor}")


if __name__ == "__main__":
    main()
