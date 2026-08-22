"""[VM-4] gamma en spread <= 1: F con INTERVALO CERTIFICADO, a m >~ 120.  80 cores.

⚠⚠ REDISENO (22/08, segunda version). La primera version buscaba F por DECISION DESCENDENTE
desde k = m, probando todo d en cada k. Eso es catastrofico y el dato lo mostro: TODAS las
celdas a m >= 48 salieron NO certificadas.

  por que: por ENCIMA de F hay que probar INFACTIBILIDAD -- la direccion cara -- y son
           ~m^2 pruebas UNSAT antes de siquiera llegar a F (2304 a m=48, 14400 a m=120)
  y ademas: en un grafo de grados {d, d+1}, un inducido de tamano k tiene grado
           <= min(k-1, d+1). Probar d hasta k-1 es tirar trabajo.

EL DISENO CORRECTO: separar las dos direcciones, que tienen costos opuestos.

  COTA INFERIOR  (barata): buscar TESTIGO. Un SAT da «existe un inducido regular de tamano
                 k» y se verifica a mano. Se sube mientras haya testigo.
  COTA SUPERIOR  (cara):   probar INFACTIBILIDAD para TODOS los d admisibles en k = lo+1.
                 Se intenta UNA vez, con presupuesto, y si no cierra se declara.

⟹ el resultado de cada celda es un INTERVALO [lo, hi]: lo = mayor k con testigo verificado,
hi = menor k probado infactible (o «sin cerrar»). Si lo+1 == hi, F es exacto.
★ Y para (Q) la cota que importa es la INFERIOR, que es la barata: (Q) pregunta si
F >= c m^gamma. Asi que aun sin cerrar el intervalo, la corrida entrega lo que se necesita.

CRITERIOS, FIJADOS ANTES
  (V-1) VERDAD, endurecido tras el bug del generador: spread EXACTAMENTE 1 y grados en
        {d, d+1}, verificado a mano. (La v1 pedia spread <= 1, que incluye el 0, y por eso
        no cazo que los grafos salian REGULARES -- F = m en la primera fila.)
  (V-2) DIRECCION DEL SOLVER. Todo testigo se verifica a mano (regular de tamano k). Un
        timeout NUNCA se lee como «no existe»: se reporta hi = «sin cerrar».
  (V-3) EL AJUSTE se hace sobre la cota INFERIOR (que es certificada por testigo) y, por
        separado, sobre F exacto donde el intervalo cierre. Discriminante prefijado sobre la
        pendiente log-log: <= 0,58 favorece gamma = 1/2; >= 0,62 favorece 2/3; en medio
        INDECISO y se declara.
  (V-4) REFERENCIAS en cada fila: m^{1/2}, m^{2/3}, m/2 y 2log2 m.
  ⚠ (V-5) esto mide F de un grafo spread-1 TIPICO (4 muestras), NO el minimo adversarial.
        La serie vieja del repo (12, 13, 14 a m = 24, 28, 32) es de un experimento distinto
        --minimizacion sobre la clase de grados-- y se reporta por separado.

GUARDADO INCREMENTAL por celda.

USO
    ~/venv/bin/python vm_gamma_spread1.py --ns 24,32,48,64,80,100,120 --muestras 4
"""

import argparse
import json
import math
import os
import time
from multiprocessing import Pool

import numpy as np


def spread1_graph(m, d, seed, sweeps=40):
    """grados en {d, d+1}, spread EXACTAMENTE 1."""
    rng = np.random.default_rng(seed)
    hi = m // 2
    seq = [d + 1] * hi + [d] * (m - hi)
    if sum(seq) % 2:
        hi += 1
        seq = [d + 1] * hi + [d] * (m - hi)
    A = np.zeros((m, m), dtype=np.int8)
    resid = list(enumerate(seq))
    for _ in range(m):
        resid.sort(key=lambda t: -t[1])
        v, dv = resid[0]
        if dv <= 0:
            break
        resid[0] = (v, 0)
        for k in range(1, min(dv, len(resid) - 1) + 1):
            u, du = resid[k]
            A[v, u] = A[u, v] = 1
            resid[k] = (u, du - 1)
    for _ in range(sweeps * m):
        ar = np.argwhere(np.triu(A, 1) == 1)
        if len(ar) < 2:
            break
        a, b = ar[rng.integers(len(ar))]
        c, e = ar[rng.integers(len(ar))]
        if len({a, b, c, e}) < 4 or A[a, c] or A[b, e]:
            continue
        A[a, b] = A[b, a] = A[c, e] = A[e, c] = 0
        A[a, c] = A[c, a] = A[b, e] = A[e, b] = 1
    return A


def _modelo_d_fijo(A, k, dd):
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    mod.Add(sum(x) == k)
    for i in range(m):
        vec = [x[j] for j in range(m) if j != i and A[i, j]]
        if vec:
            mod.Add(sum(vec) == dd).OnlyEnforceIf(x[i])
        elif dd != 0:
            mod.Add(x[i] == 0)
    return mod, x


def _modelo_d_libre(A, k):
    """d como variable: mas flojo para BUSCAR, pero COMPLETO -- es el unico de los dos
    cuyo INFEASIBLE prueba que no existe inducido regular de tamano k (con cualquier d)."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    D = mod.NewIntVar(0, k - 1, "D")
    mod.Add(sum(x) == k)
    for i in range(m):
        vec = [x[j] for j in range(m) if j != i and A[i, j]]
        gi = mod.NewIntVar(0, max(1, len(vec)), f"g{i}")
        mod.Add(gi == sum(vec)) if vec else mod.Add(gi == 0)
        mod.Add(gi == D).OnlyEnforceIf(x[i])
    return mod, x


def _correr(mod, x, A, k, limite, workers):
    from ortools.sat.python import cp_model
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite
    s.parameters.num_search_workers = workers
    est = s.Solve(mod)
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [i for i in range(A.shape[0]) if s.Value(x[i])]
        ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
        assert len(U) == k and len(set(ds)) == 1, "testigo INVALIDO"
        return True, ds[0]
    if est == cp_model.INFEASIBLE:
        return False, None
    return None, None


def hay_testigo(A, k, dgraf, limite, workers, ventana=3):
    """COTA INFERIOR, la barata. Barre d en VENTANA alrededor de k*dgraf/m, que es el
    grado inducido esperado, en orden de distancia creciente al centro.

    ⚠ Un False de esta funcion NO prueba que no exista: prueba que no existe con d EN LA
    VENTANA. Solo sirve para la direccion barata (testigo). Para la cara esta no_existe().

    Medido a m=48 (codigo/gamma_diseno_comparado.py, criterios (D-1)..(D-5)): ventana 83 s
    contra 476 s de barrer todo d y 100 s de d-variable, y encuentra testigo a k=19 donde
    barrer-todo se queda en UNKNOWN tras 19 solves."""
    m = A.shape[0]
    centro = round(k * dgraf / m)
    orden = sorted((d for d in range(0, min(k - 1, dgraf + 1) + 1)
                    if abs(d - centro) <= ventana), key=lambda d: abs(d - centro))
    incierto = False
    for dd in orden:
        mod, x = _modelo_d_fijo(A, k, dd)
        r, di = _correr(mod, x, A, k, limite, workers)
        if r is True:
            return True, di
        if r is None:
            incierto = True
    return (None if incierto else False), None


def no_existe(A, k, limite, workers):
    """COTA SUPERIOR, la cara. Usa el modelo COMPLETO (d libre): solo su INFEASIBLE
    certifica. Un timeout se reporta como «sin cerrar», nunca como «no existe» (V-2)."""
    mod, x = _modelo_d_libre(A, k)
    r, _ = _correr(mod, x, A, k, limite, workers)
    return r is False


def celda(arg):
    m, d, seed, limite, workers, techo = arg
    t0 = time.time()
    A = spread1_graph(m, d, seed)
    gr = A.sum(axis=1)
    assert gr.max() - gr.min() == 1, f"(V-1) FALLA m={m}: spread {gr.max()-gr.min()}"
    assert set(np.unique(gr).tolist()) <= {d, d + 1}, f"(V-1) FALLA m={m}"
    # --- cota INFERIOR por testigos, subiendo en pasos geometricos y luego finos
    lo = 1
    k = 4
    while k <= min(m, techo):
        ok, _ = hay_testigo(A, k, d, limite, workers)
        if ok is True:
            lo = k
            k = int(k * 1.5) + 1
        else:
            break
    k = lo + 1
    while k <= min(m, techo):
        ok, _ = hay_testigo(A, k, d, limite, workers)
        if ok is True:
            lo = k
            k += 1
        else:
            break
    # --- cota SUPERIOR: infactibilidad en lo+1, con el modelo COMPLETO
    hi = (lo + 1) if no_existe(A, lo + 1, limite, workers) else None
    return {"m": m, "d": d, "seed": seed, "lo": lo, "hi": hi,
            "exacto": bool(hi == lo + 1), "segundos": round(time.time() - t0, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="24,32,48,64,80,100,120")
    ap.add_argument("--muestras", type=int, default=4)
    ap.add_argument("--limite", type=float, default=300.0)
    ap.add_argument("--procesos", type=int, default=10)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--techo", type=int, default=10**9)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="gamma_spread1_vm3.json")
    a = ap.parse_args()

    tareas = []
    for m in [int(x) for x in a.ns.split(",")]:
        d = max(2, (m - 3) // 2)
        for s in range(a.muestras):
            tareas.append((m, d, a.seed + 1000 * m + s, a.limite, a.workers, a.techo))

    print("[VM-4] gamma en spread <= 1: F con INTERVALO certificado", flush=True)
    print(f"cores = {os.cpu_count()}  ·  {a.procesos}x{a.workers} = {a.procesos*a.workers}"
          f"  ·  {len(tareas)} celdas  ·  limite {a.limite}s por decision", flush=True)
    print(f"{'m':>5} {'d':>4} {'lo':>5} {'hi':>6} {'exacto':>7} {'m^0.5':>7} {'m^0.67':>7} "
          f"{'m/2':>6} {'2log2m':>7} {'seg':>7}", flush=True)

    res = []
    with Pool(processes=a.procesos) as pool:
        for r in pool.imap_unordered(celda, tareas):
            res.append(r)
            with open(a.out, "w") as fh:
                json.dump(res, fh, indent=1)
            m = r["m"]
            print(f"{m:>5} {r['d']:>4} {r['lo']:>5} {str(r['hi']):>6} "
                  f"{str(r['exacto']):>7} {m**0.5:>7.1f} {m**(2/3):>7.1f} {m/2:>6.1f} "
                  f"{2*math.log2(m):>7.1f} {r['segundos']:>7.1f}", flush=True)

    print("\n=== por m: cota inferior MINIMA sobre las muestras (la que importa para (Q)) ===",
          flush=True)
    por = {}
    for r in res:
        por.setdefault(r["m"], []).append(r)
    for m in sorted(por):
        los = [r["lo"] for r in por[m]]
        ex = [r for r in por[m] if r["exacto"]]
        print(f"  m = {m:>4}   lo min = {min(los):>4}   lo/m = {min(los)/m:.3f}   "
              f"exactos = {len(ex)}/{len(por[m])}"
              + (f"   F exacto min = {min(r['lo'] for r in ex)}" if ex else ""))
    if len(por) >= 3:
        ms = sorted(por)
        lx = [math.log(m) for m in ms]
        ly = [math.log(min(r["lo"] for r in por[m])) for m in ms]
        n = len(lx); mx, my = sum(lx)/n, sum(ly)/n
        den = sum((x-mx)**2 for x in lx)
        p = sum((x-mx)*(y-my) for x, y in zip(lx, ly))/den if den else float("nan")
        print(f"\n[V-3] pendiente log-log de la COTA INFERIOR sobre {n} ordenes: {p:.3f}")
        print("      " + ("favorece gamma = 1/2" if p <= 0.58 else
                          "favorece gamma = 2/3" if p >= 0.62 else
                          "INDECISO entre 1/2 y 2/3, se declara"))
        print("      ⚠ es la pendiente de una COTA INFERIOR: acota gamma por ABAJO.")


if __name__ == "__main__":
    main()
