"""Verificacion de las 108 filas de transicion_heterogeneidad.json, que el repo llama
«108/108 certificadas» y que alimentan R5 (documentos/R5_frontera_2026-08-22.md).

POR QUE. Corriendo R2 sobre los minimizadores, la fila m=44 h=0,3 fallo el control (R-1):
F almacenado 14, recalculado 16 CON TESTIGO VERIFICADO A MANO. Si eso se confirma, el F
de esa fila no es el maximo, y hay que ver cuantas mas estan asi -- porque el signo de R5
(rho(F, spread) = -0,625 estratificado) se calculo sobre estos numeros.

LA PREGUNTA, en modo DECISION (la leccion del 22/08: preguntar el umbral, no el optimo):
    para cada fila, ¿existe un inducido regular de tamano F_almacenado + 1?
    SAT con testigo verificado  ==>  el F almacenado esta MAL (es una cota inferior)
    INFEASIBLE                  ==>  el F almacenado es correcto, CERTIFICADO
    UNKNOWN                     ==>  sin decidir, se reporta aparte y NO se lee como OK

⚠ Un timeout NUNCA se lee como «no existe» (regla del repo). Las filas sin decidir se
cuentan por separado y no entran en el veredicto.

CRITERIOS FIJADOS ANTES
 (G-1) todo testigo se verifica a mano: |U| = F+1 y grados inducidos todos iguales.
 (G-2) el veredicto se da SOLO sobre las filas decididas, y se reporta cuantas quedaron sin
       decidir.
 (G-3) si hay filas malas, se reporta el sesgo: ¿F_real - F_almacenado correlaciona con m o
       con h? Porque eso es lo que decide si R5 se cae o solo se corre.
"""

import argparse
import json
import time

import numpy as np


def decodificar(hex_str, m):
    cod = int(hex_str, 16)
    A = np.zeros((m, m), dtype=np.int8)
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                A[i, j] = A[j, i] = 1
            k += 1
    return A


def existe_regular(A, k, limite, workers):
    """¿existe inducido regular de tamano exactamente k?  True / False / None(timeout)."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    if k > m:
        return False, None
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    D = mod.NewIntVar(0, max(0, k - 1), "D")
    mod.Add(sum(x) == k)
    for i in range(m):
        vec = [x[j] for j in range(m) if j != i and A[i, j]]
        gi = mod.NewIntVar(0, max(1, len(vec)), f"g{i}")
        mod.Add(gi == sum(vec)) if vec else mod.Add(gi == 0)
        mod.Add(gi == D).OnlyEnforceIf(x[i])
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite
    s.parameters.num_search_workers = workers
    est = s.Solve(mod)
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [i for i in range(m) if s.Value(x[i])]
        ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
        assert len(U) == k and len(set(ds)) == 1, "(G-1) testigo INVALIDO"
        return True, U
    if est == cp_model.INFEASIBLE:
        return False, None
    return None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos",
                    default="resultados_funsearch/transicion_heterogeneidad.json")
    ap.add_argument("--limite", type=float, default=120.0)
    ap.add_argument("--workers", type=int, default=14)
    ap.add_argument("--out", default="resultados_funsearch/verificar_grilla_108.json")
    a = ap.parse_args()

    filas = json.load(open(a.datos))
    print(f"verificando {len(filas)} filas: ¿existe inducido regular de tamano F+1?")
    print(f"limite {a.limite}s, {a.workers} workers\n")
    print(f"{'#':>4} {'m':>4} {'h':>5} {'F alm':>6} {'F+1?':>6} {'F real':>7} "
          f"{'veredicto':>12} {'seg':>7}")

    res, malas, sin = [], [], []
    for n, x in enumerate(filas, 1):
        t0 = time.time()
        m, F = x["m"], x["F"]
        A = decodificar(x["grafo_hex"], m)
        hay, U = existe_regular(A, F + 1, a.limite, a.workers)
        if hay is None:
            v, freal = "SIN DECIDIR", None
            sin.append(x)
        elif hay:
            # subir mientras haya testigo, para reportar el F real
            freal = F + 1
            while freal < m:
                h2, _ = existe_regular(A, freal + 1, a.limite, a.workers)
                if h2 is True:
                    freal += 1
                else:
                    break
            v = f"MAL (+{freal - F})"
            malas.append({**x, "F_real_min": freal})
        else:
            v, freal = "OK", F
        r = {"m": m, "h": x["h"], "F_alm": F, "F_real": freal, "veredicto": v,
             "segundos": round(time.time() - t0, 1)}
        res.append(r)
        json.dump(res, open(a.out, "w"), indent=1)
        marca = "" if v == "OK" else "   <---"
        print(f"{n:>4} {m:>4} {x['h']:>5} {F:>6} {str(hay):>6} {str(freal):>7} "
              f"{v:>12} {r['segundos']:>7.1f}{marca}", flush=True)

    dec = len(res) - len(sin)
    print(f"\n=== (G-2) VEREDICTO sobre las {dec} filas DECIDIDAS ===")
    print(f"  OK (F+1 infactible, certificado):  {dec - len(malas)}")
    print(f"  MAL (existe testigo mas grande):   {len(malas)}")
    print(f"  sin decidir (timeout, no se lee):  {len(sin)}")
    if malas:
        print(f"\n(G-3) SESGO de las {len(malas)} filas malas:")
        import collections
        pm = collections.Counter(x["m"] for x in malas)
        ph = collections.Counter(x["h"] for x in malas)
        print(f"  por m: {dict(sorted(pm.items()))}")
        print(f"  por h: {dict(sorted(ph.items()))}")
        d = [x["F_real_min"] - x["F"] for x in malas]
        print(f"  deficit F_real - F_alm: min {min(d)}, max {max(d)}, "
              f"medio {sum(d)/len(d):.2f}")
        print("\n  ⚠ si el sesgo depende de m o de h, R5 hay que RECALCULARLO: su signo")
        print("    estratificado se calculo sobre estos F.")


if __name__ == "__main__":
    main()
