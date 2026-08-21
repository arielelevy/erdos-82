"""¿Está el host DENTRO de la clase C-Ramsey?  En modo DECISIÓN, no maximización.

POR QUE DECISION Y NO MAXIMIZACION
----------------------------------
`certificar_hom.py` MAXIMIZA omega y alpha. Eso es lo correcto si querés el valor, pero es
mucho más caro que lo que la pregunta «¿está en clase?» necesita, porque el solver tiene que
cerrar el gap hasta el óptimo. La pregunta de clase es

    hom(G) <= cap ?      <=>      NO existe clique NI independiente de tamaño cap+1

y para eso alcanza una decisión: **UNSAT en las dos direcciones certifica que está DENTRO**
(regla del repo: para acotar hom por ARRIBA hace falta infactibilidad, no un testigo). Y si
sale SAT, el testigo se verifica arista por arista y certifica que está FUERA. Las dos
salidas son certificados; sólo el timeout no decide.

Esto es lo que resolvió las seis filas de R1_cap_worstcase a m = 128 y 256 en < 180 s, así
que a m = 256 la pregunta de clase es LOCAL aunque el ILP de F no lo sea.

USO
    python certificar_clase.py <limite_s> <archivo.txt> [<archivo.txt> ...]
    python certificar_clase.py --cap 20 900 j3_m256_d11.txt
(el cap por defecto es 2,5*log2(m), el que usa el corpus)
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np


def leer(path):
    ls = [l.strip() for l in open(path) if l.strip()]
    m = int(ls[0])
    A = np.zeros((m, m), dtype=np.int8)
    for i, ln in enumerate(ls[1:1 + m]):
        for j, ch in enumerate(ln[:m]):
            if ch == '1':
                A[i, j] = 1
    A = np.maximum(A, A.T)
    np.fill_diagonal(A, 0)
    return A


def decidir(A, k, clique, limite_s):
    """¿Existe clique (o independiente) de tamaño >= k?  UNSAT certifica que no."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if bool(A[i, j]) != clique:
                mod.Add(x[i] + x[j] <= 1)
    mod.Add(sum(x) >= k)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = limite_s
    sol.parameters.num_search_workers = os.cpu_count() or 8
    t0 = time.time()
    est = sol.Solve(mod)
    dt = time.time() - t0
    if est == cp_model.INFEASIBLE:
        return "UNSAT", None, dt
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [i for i in range(m) if sol.Value(x[i])]
        for a in range(len(S)):
            for b in range(a + 1, len(S)):
                assert bool(A[S[a], S[b]]) == clique, "el solver devolvio conjunto INVALIDO"
        return "SAT", S, dt
    return "TIMEOUT", None, dt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("limite", type=float)
    ap.add_argument("archivos", nargs="+")
    ap.add_argument("--cap", type=float, default=None,
                    help="cap absoluto; por defecto 2,5*log2(m)")
    ap.add_argument("--salida", default="certificacion_clase.json")
    a = ap.parse_args()

    out = []
    for path in a.archivos:
        A = leer(path)
        m = A.shape[0]
        cap = a.cap if a.cap is not None else 2.5 * math.log2(m)
        k = int(math.floor(cap)) + 1
        print(f"\n=== {os.path.basename(path)}   m = {m}   cap = {cap:.2f}   pregunta: >= {k}?",
              flush=True)
        fila = {"host": os.path.basename(path), "m": m, "cap": cap, "k": k}
        for clique in (True, False):
            nom = "omega" if clique else "alpha"
            est, S, dt = decidir(A, k, clique, a.limite)
            fila[nom] = est
            fila[nom + "_s"] = round(dt, 1)
            if S is not None:
                fila[nom + "_testigo"] = S
            print(f"    {nom:>5} >= {k} ?  {est}"
                  f"{'' if S is None else f'  TESTIGO de tamano {len(S)} (verificado)'}"
                  f"   [{dt:.1f} s]", flush=True)
        if fila["omega"] == "UNSAT" and fila["alpha"] == "UNSAT":
            fila["veredicto"] = "DENTRO de la clase (certificado por infactibilidad)"
        elif "SAT" in (fila["omega"], fila["alpha"]):
            fila["veredicto"] = "FUERA de la clase (testigo verificado)"
        else:
            fila["veredicto"] = "SIN DECIDIR (timeout)"
        print(f"    ==> {fila['veredicto']}", flush=True)
        out.append(fila)
        with open(a.salida, "w") as fh:
            json.dump(out, fh, indent=1)
    print(f"\nguardado en {a.salida}")


if __name__ == "__main__":
    sys.exit(main())
