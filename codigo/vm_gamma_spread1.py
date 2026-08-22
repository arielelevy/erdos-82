"""[VM-4] Separar gamma en spread <= 1 a m >~ 120, con F EXACTO certificado por CP-SAT.
Version PARALELA: 10 celdas en vuelo x 8 workers = 80 cores.

POR QUE ESTE Y NO (RANK-R)
--------------------------
(RANK-R) quedo fuera del alcance de computo certificado: la decision de clase pasa de 5 s a
>1800 s entre m = 256 y m = 512, y el cruce del simplectico esta justo en m ~ 512
(documentos/RANKR_no_es_computable_2026-08-22.md). Este item SI entra: es F sobre grafos de
spread <= 1, no hom sobre grafos densos.

QUE DECIDE
----------
(Q) es #82 LOCALIZADO. Hoy el repo tiene TRES puntos (m = 24, 28, 32, pendiente 0,536) y con
tres puntos gamma = 1/2 y 2/3 son indistinguibles. A m = 120 se separan por 2,2x:

    m = 120:   m^{1/2} = 11,0     m^{2/3} = 24,3     m/2 = 60     2 log2 m = 13,8

⚠⚠ BUG CAZADO POR EL DATO (22/08). La primera version calculaba
`resto = (d+1)*m - sum([d]*m) = m`, o sea TODOS los vertices con grado d+1: un grafo
REGULAR, spread 0. Salio F = 24 = m en la primera fila y quedo a la vista. El control (V-1)
no lo cazo porque pedia spread <= 1, que incluye el 0. Ahora pide spread == 1 EXACTO.

USO DE LOS CORES. CP-SAT no escala linealmente a 80 workers sobre UNA instancia; lo que
rinde es correr muchas celdas concurrentes. Se usan P procesos x W workers con P*W = cores.

CRITERIOS, FIJADOS ANTES DE CORRER
  (V-1) VERDAD, ENDURECIDO: cada grafo tiene que tener spread EXACTAMENTE 1 y grados en
        {d, d+1}, verificado a mano. Si falla, aborta.
  (V-2) DIRECCION DEL SOLVER. F por DECISION descendente en k; el testigo se verifica a mano.
        Un TIMEOUT no se lee como «no existe»: la celda se marca NO CERTIFICADA y no se usa.
  (V-3) EL AJUSTE sobre los puntos CERTIFICADOS. Discriminante prefijado: pendiente <= 0,58
        favorece gamma = 1/2; >= 0,62 favorece 2/3; en medio INDECISO y se declara.
  (V-4) PODER: se reporta F inicial contra F minimo sobre las muestras.
  ⚠ (V-5) la serie vieja (12, 13, 14 a m = 24, 28, 32) es de otro experimento; se reportan
        por separado.

GUARDADO INCREMENTAL por celda que termina (la VM se puede desalocar en cualquier momento).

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
    """grados en {d, d+1} con spread EXACTAMENTE 1: mitad y mitad, ajustando paridad."""
    rng = np.random.default_rng(seed)
    hi = m // 2                                   # cuantos llevan d+1
    seq = [d + 1] * hi + [d] * (m - hi)
    if sum(seq) % 2:                              # la suma tiene que ser par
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
    for _ in range(sweeps * m):                   # aleatorizar DENTRO de la clase de grados
        ar = np.argwhere(np.triu(A, 1) == 1)
        if len(ar) < 2:
            break
        (a, b) = ar[rng.integers(len(ar))]
        (c, e) = ar[rng.integers(len(ar))]
        if len({a, b, c, e}) < 4 or A[a, c] or A[b, e]:
            continue
        A[a, b] = A[b, a] = A[c, e] = A[e, c] = 0
        A[a, c] = A[c, a] = A[b, e] = A[e, b] = 1
    return A


def F_certificado(A, limite_s, workers, k_hi=None):
    """F exacto por DECISION descendente. Devuelve (F, certificado?)."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    for k in range(k_hi or m, 1, -1):
        for d in range(0, k):
            mod = cp_model.CpModel()
            x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
            mod.Add(sum(x) == k)
            for i in range(m):
                vec = [x[j] for j in range(m) if j != i and A[i, j]]
                if vec:
                    mod.Add(sum(vec) == d).OnlyEnforceIf(x[i])
                elif d != 0:
                    mod.Add(x[i] == 0)
            s = cp_model.CpSolver()
            s.parameters.max_time_in_seconds = limite_s
            s.parameters.num_search_workers = workers
            est = s.Solve(mod)
            if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                U = [i for i in range(m) if s.Value(x[i])]
                ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
                assert len(set(ds)) == 1, "CP-SAT devolvio conjunto NO regular"
                return k, True
            if est == cp_model.UNKNOWN:
                return k, False                   # timeout: NO certificado
    return 1, True


def celda(arg):
    m, d, seed, limite, workers = arg
    t0 = time.time()
    A = spread1_graph(m, d, seed)
    gr = A.sum(axis=1)
    assert gr.max() - gr.min() == 1, f"(V-1) FALLA m={m}: spread {gr.max()-gr.min()}"
    assert set(np.unique(gr)) <= {d, d + 1}, f"(V-1) FALLA m={m}: grados {np.unique(gr)}"
    f, ok = F_certificado(A, limite, workers)
    return {"m": m, "d": d, "seed": seed, "F": f, "certificado": bool(ok),
            "segundos": round(time.time() - t0, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="24,32,48,64,80,100,120")
    ap.add_argument("--muestras", type=int, default=4)
    ap.add_argument("--limite", type=float, default=120.0)
    ap.add_argument("--procesos", type=int, default=10)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="gamma_spread1_vm.json")
    a = ap.parse_args()

    tareas = []
    for m in [int(x) for x in a.ns.split(",")]:
        d = max(2, (m - 3) // 2)                  # el caso duro: d ~ m/2
        for s in range(a.muestras):
            tareas.append((m, d, a.seed + 1000 * m + s, a.limite, a.workers))

    print("[VM-4] gamma en spread <= 1, F exacto certificado por CP-SAT", flush=True)
    print(f"cores = {os.cpu_count()}   ·   {a.procesos} celdas en vuelo x {a.workers} workers "
          f"= {a.procesos*a.workers}   ·   {len(tareas)} celdas", flush=True)
    print(f"{'m':>5} {'d':>4} {'F':>5} {'cert':>6} {'m^0.5':>7} {'m^0.67':>7} {'m/2':>6} "
          f"{'seg':>7}", flush=True)

    res = []
    with Pool(processes=a.procesos) as pool:
        for r in pool.imap_unordered(celda, tareas):
            res.append(r)
            with open(a.out, "w") as fh:
                json.dump(res, fh, indent=1)      # INCREMENTAL, por celda
            m = r["m"]
            print(f"{m:>5} {r['d']:>4} {r['F']:>5} {str(r['certificado']):>6} "
                  f"{m**0.5:>7.1f} {m**(2/3):>7.1f} {m/2:>6.1f} {r['segundos']:>7.1f}",
                  flush=True)

    print("\n=== MINIMO por m, sobre las muestras ===", flush=True)
    por_m = {}
    for r in res:
        if r["certificado"]:
            por_m.setdefault(r["m"], []).append(r["F"])
    for m in sorted(por_m):
        print(f"  m = {m:>4}   F min = {min(por_m[m]):>4}   F/m = {min(por_m[m])/m:.3f}   "
              f"muestras certificadas = {len(por_m[m])}")
    if len(por_m) >= 3:
        lx = [math.log(m) for m in sorted(por_m)]
        ly = [math.log(min(por_m[m])) for m in sorted(por_m)]
        n = len(lx); mx, my = sum(lx)/n, sum(ly)/n
        den = sum((x-mx)**2 for x in lx)
        p = sum((x-mx)*(y-my) for x, y in zip(lx, ly))/den if den else float("nan")
        print(f"\n[V-3] pendiente log-log sobre {n} ordenes CERTIFICADOS: {p:.3f}")
        print("      " + ("favorece gamma = 1/2" if p <= 0.58 else
                          "favorece gamma = 2/3" if p >= 0.62 else
                          "INDECISO entre 1/2 y 2/3, se declara"))
    else:
        print(f"\n[V-3] solo {len(por_m)} ordenes certificados: no se ajusta nada.")


if __name__ == "__main__":
    main()
