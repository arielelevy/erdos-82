"""¿DE DONDE sale F? El perfil de F_d = mayor inducido d-regular, grado por grado.

LA PREGUNTA. Todo el repo mide F = max_d F_d, un solo numero. Pero las rutas que el proyecto
probo y que quedaron CAPEADAS a log n son, todas, rutas de grado EXTREMO:
    d = 0        conjunto independiente     alpha  <= C log n   (Ramsey)
    d = k-1      clique                     omega  <= C log n   (Ramsey)
    d = 1        matching inducido          ¿?  -- nadie lo midio en este repo
mientras que el unico resultado que da algo POLINOMIAL, KSW (F(G(n,1/2)) = n^{2/3+o(1)}),
vive en el grado MEDIO.

HIPOTESIS A TESTEAR (H-perfil): el salto de log n a polinomial vive ENTERO en los grados
medios, y los grados bajos (0, 1, 2) estan capeados al orden de hom. Si es asi, queda dicho
con precision por que todo se capea: **toda herramienta de homogeneidad/estructura que el
repo uso es una herramienta de grado EXTREMO**, y el problema vive en el medio.

CRITERIOS FIJADOS ANTES DE MIRAR
 (H-1) VERDAD: cada F_d se calcula con testigo verificado a mano (|U|=k, todos los grados
       inducidos == d) y su tope con infactibilidad certificada. Timeout => se marca y no
       se lee como valor.
 (H-2) EL DISCRIMINANTE, prefijado: sea d* = argmax_d F_d y R = F_{d*} / max(F_0, F_1).
       R >= 1,5 en 4/4 ordenes y creciendo con m   -> SOSTIENE (H-perfil)
       R ~ 1 (el maximo se alcanza en d <= 1)      -> REFUTA (H-perfil): el medio no aporta
 (H-3) CONTROL: se mide en DOS familias -- G(m,1/2) (donde KSW predice el medio) y los
       minimizadores certificados de la grilla (que es donde importa).
 (H-4) se reporta d*/k, o sea DONDE cae el optimo en unidades del tamano del propio testigo:
       si (H-perfil) vale, d*/k debe estar cerca de 1/2 y no cerca de 0.
 (H-5) ALCANCE: m <= 40. Es el regimen pre-asintotico de siempre; el perfil se lee como
       forma, no como exponente.
"""

import argparse
import json
import time

import numpy as np

from R2_minimizadores import decodificar


def mayor_d_regular(A, d, limite, workers):
    """mayor k con inducido d-regular de tamano k. (k, cerrado). Ascendente por testigos."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    lo, cerrado = 0, True
    k = max(1, d + 1)
    while k <= m:
        mod = cp_model.CpModel()
        x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
        mod.Add(sum(x) >= k)
        for i in range(m):
            vec = [x[j] for j in range(m) if j != i and A[i, j]]
            if len(vec) < d:
                mod.Add(x[i] == 0)
            else:
                mod.Add(sum(vec) == d).OnlyEnforceIf(x[i])
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = limite
        s.parameters.num_search_workers = workers
        est = s.Solve(mod)
        if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            U = [i for i in range(m) if s.Value(x[i])]
            ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
            assert len(U) >= k and set(ds) == {d}, "(H-1) testigo INVALIDO"
            lo = len(U)
            k = lo + 1
        elif est == cp_model.INFEASIBLE:
            break
        else:
            cerrado = False
            break
    return lo, cerrado


def perfil(nombre, A, limite, workers):
    m = A.shape[0]
    dmax = int(A.sum(axis=1).max())
    fs = {}
    for d in range(0, dmax + 1):
        k, ok = mayor_d_regular(A, d, limite, workers)
        fs[d] = (k, ok)
        if k == 0 and d > dmax // 2:
            break
    F = max(k for k, _ in fs.values())
    ds = [d for d, (k, _) in fs.items() if k == F]
    dstar = ds[len(ds) // 2]
    bajo = max(fs.get(0, (0, True))[0], fs.get(1, (0, True))[0])
    R = F / bajo if bajo else float("inf")
    return {"host": nombre, "m": m, "F": F, "d_star": dstar, "F0": fs.get(0, (0,))[0],
            "F1": fs.get(1, (0,))[0], "F2": fs.get(2, (0,))[0], "R": round(R, 3),
            "d_star_sobre_k": round(dstar / F, 3) if F else None,
            "perfil": {d: k for d, (k, _) in fs.items()},
            "sin_cerrar": [d for d, (_, ok) in fs.items() if not ok]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ms", default="20,24,28,32")
    ap.add_argument("--limite", type=float, default=20.0)
    ap.add_argument("--workers", type=int, default=14)
    ap.add_argument("--out", default="resultados_funsearch/perfil_F_por_grado.json")
    a = ap.parse_args()

    print("PERFIL DE F POR GRADO: ¿de donde sale F, del extremo o del medio?")
    print(f"{'host':>22} {'m':>4} {'F0=alpha':>9} {'F1':>4} {'F2':>4} {'F':>4} "
          f"{'d*':>4} {'d*/k':>6} {'R=F/max(F0,F1)':>15} {'seg':>7}")
    res = []
    rng = np.random.default_rng(82)
    grilla = json.load(open("resultados_funsearch/transicion_heterogeneidad.json"))
    for m in [int(x) for x in a.ms.split(",")]:
        # (H-3) familia 1: G(m,1/2)
        M = (rng.random((m, m)) < 0.5).astype(np.int8)
        M = np.triu(M, 1); M = M + M.T
        t0 = time.time()
        r = perfil(f"G({m},1/2)", M, a.limite, a.workers)
        r["segundos"] = round(time.time() - t0, 1); r["familia"] = "gnp"
        res.append(r); json.dump(res, open(a.out, "w"), indent=1)
        print(f"{r['host']:>22} {m:>4} {r['F0']:>9} {r['F1']:>4} {r['F2']:>4} {r['F']:>4} "
              f"{r['d_star']:>4} {str(r['d_star_sobre_k']):>6} {r['R']:>15.2f} "
              f"{r['segundos']:>7.1f}")
        # (H-3) familia 2: el minimizador certificado de ese m, si existe
        cand = [x for x in grilla if x["m"] == m]
        if cand:
            x = min(cand, key=lambda y: y["F"])
            t0 = time.time()
            r = perfil(f"min grilla h={x['h']}", decodificar(x["grafo_hex"], m),
                       a.limite, a.workers)
            r["segundos"] = round(time.time() - t0, 1); r["familia"] = "minimizador"
            assert r["F"] == x["F"], f"(H-1) F={r['F']} contra certificado {x['F']}"
            res.append(r); json.dump(res, open(a.out, "w"), indent=1)
            print(f"{r['host']:>22} {m:>4} {r['F0']:>9} {r['F1']:>4} {r['F2']:>4} "
                  f"{r['F']:>4} {r['d_star']:>4} {str(r['d_star_sobre_k']):>6} "
                  f"{r['R']:>15.2f} {r['segundos']:>7.1f}")

    print("\n=== (H-2) DISCRIMINANTE, por familia ===")
    for fam in ("gnp", "minimizador"):
        v = [r for r in res if r["familia"] == fam]
        if not v:
            continue
        Rs = [r["R"] for r in v]
        print(f"  {fam:>12}: R = {[round(x,2) for x in Rs]}   "
              f"min {min(Rs):.2f}   d*/k = {[r['d_star_sobre_k'] for r in v]}")
        if min(Rs) >= 1.5:
            print(f"               -> SOSTIENE (H-perfil): el medio aporta >= 1,5x sobre "
                  f"el extremo en {len(Rs)}/{len(Rs)}")
        else:
            print("               -> REFUTA o INDECISO por el criterio prefijado")
    sc = [r for r in res if r["sin_cerrar"]]
    print(f"\n(H-1) hosts con algun grado sin cerrar: {len(sc)}/{len(res)}"
          + (f"  {[(r['host'], r['sin_cerrar']) for r in sc]}" if sc else ""))
    print(f"(H-5) ALCANCE: m <= {max(r['m'] for r in res)}, pre-asintotico. "
          f"El perfil se lee como FORMA, no como exponente.")


if __name__ == "__main__":
    main()
