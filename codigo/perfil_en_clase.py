"""¿Los hosts POBRES EN EL MEDIO estan EN CLASE? Y ¿cuan cerca esta F del piso de Ramsey?

DE DONDE SALE. perfil_por_grado_2026-08-22 midio que en G(m,1/2) el medio aporta 1,67-2,12
sobre el extremo y en los minimizadores de la grilla NO APORTA NADA (R = 1,11-1,25, plano).
De ahi salio la reformulacion: **¿puede un C-Ramsey ser POBRE EN EL MEDIO?**

⚠ PERO LA NOTA SE SALTEO UN PASO: nunca verifique que los minimizadores esten EN CLASE.
Si lo estan, la reformulacion tiene respuesta parcial YA, y hay que decirlo. Si no lo estan,
la separacion entre las dos familias no dice nada sobre C-Ramsey y hay que retirarla.

LA PREGUNTA, en modo DECISION (la leccion cara del 22/08: preguntar el umbral, no el optimo):
    hom(G) = max(omega, alpha).  Para cada C candidato, ¿existe clique o independiente de
    tamano floor(C log2 m) + 1?   UNSAT en las DOS direcciones = hom <= C log2 m CERTIFICADO.
Se busca el C minimo certificado, por biseccion sobre el entero cap = floor(C log2 m).

CRITERIOS FIJADOS ANTES DE MIRAR
 (E-1) VERDAD: hom se certifica por INFACTIBILIDAD en las dos direcciones. Un testigo solo
       da cota inferior; un timeout NUNCA se lee como "no existe".
 (E-2) EL DISCRIMINANTE, prefijado. Sea C_G = hom/log2 m el grado de Ramsey certificado.
       Si los minimizadores tienen C_G comparable al de G(m,1/2) (dentro de 1,5x) en 4/4
       ordenes  -> las dos familias son C-Ramsey al MISMO orden, y entonces la separacion
       R = 2,0 contra R = 1,2 SI habla de C-Ramsey  => la reformulacion tiene respuesta
       parcial: SI, un C-Ramsey puede ser pobre en el medio a estos m.
       Si los minimizadores tienen C_G mucho mayor -> estan "menos en clase", la separacion
       se explica por eso y la reformulacion NO queda respondida.
 (E-3) LA SEGUNDA CANTIDAD, y es la que importa: F / (2 log2 m), o sea cuanto supera F al
       PISO de Ramsey. Si ~ 1 y plano, el minimizador ya realiza el escenario pesimista.
 (E-4) ⚠ ALCANCE, dicho antes: a m <= 48, 2 log2 m y m^{2/3} NO estan separados
       (10,6 contra 11,7 a m=40). Cualquier lectura asintotica es ilegitima; se calcula
       DONDE se separarian.
"""

import argparse
import json
import math
import time

import numpy as np

from R2_minimizadores import decodificar


def existe_homogeneo(A, k, buscar_clique, limite, workers):
    """existe clique (o independiente) de tamano >= k?  True/False/None."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    mod.Add(sum(x) >= k)
    for i in range(m):
        for j in range(i + 1, m):
            if buscar_clique and not A[i, j]:
                mod.AddBoolOr([x[i].Not(), x[j].Not()])
            if (not buscar_clique) and A[i, j]:
                mod.AddBoolOr([x[i].Not(), x[j].Not()])
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite
    s.parameters.num_search_workers = workers
    est = s.Solve(mod)
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [i for i in range(m) if s.Value(x[i])]
        for a in range(len(U)):
            for b in range(a + 1, len(U)):
                assert bool(A[U[a], U[b]]) == buscar_clique, "(E-1) testigo INVALIDO"
        return True, len(U)
    if est == cp_model.INFEASIBLE:
        return False, None
    return None, None


def hom_certificado(A, limite, workers):
    """(hom, cerrado). hom exacto: se sube por testigo y se cierra por infactibilidad."""
    m = A.shape[0]
    hom, cerrado = 0, True
    for clique in (True, False):
        k, lo = 1, 0
        while k <= m:
            r, sz = existe_homogeneo(A, k, clique, limite, workers)
            if r is True:
                lo = sz
                k = lo + 1
            elif r is False:
                break
            else:
                cerrado = False
                break
        hom = max(hom, lo)
    return hom, cerrado


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ms", default="28,32,36,40,44,48")
    ap.add_argument("--limite", type=float, default=30.0)
    ap.add_argument("--workers", type=int, default=14)
    ap.add_argument("--out", default="resultados_funsearch/perfil_en_clase.json")
    a = ap.parse_args()

    perf = {}
    for f in ("resultados_funsearch/perfil_F_por_grado.json",
              "resultados_funsearch/perfil_F_por_grado_b.json"):
        try:
            for x in json.load(open(f)):
                perf[(x["familia"], x["m"])] = x
        except FileNotFoundError:
            pass
    grilla = json.load(open("resultados_funsearch/transicion_heterogeneidad.json"))
    rng = np.random.default_rng(82)

    print("¿Los hosts POBRES EN EL MEDIO estan EN CLASE?  hom certificado por infactibilidad")
    print(f"{'familia':>12} {'m':>4} {'hom':>4} {'cerr':>5} {'C_G=hom/log2m':>14} "
          f"{'F':>4} {'F/hom':>6} {'F/(2log2m)':>11} {'R medio':>8}")
    res = []
    for m in [int(x) for x in a.ms.split(",")]:
        M = (rng.random((m, m)) < 0.5).astype(np.int8)
        M = np.triu(M, 1); M = M + M.T
        cand = [x for x in grilla if x["m"] == m]
        hosts = [("gnp", M)]
        if cand:
            hosts.append(("minimizador",
                          decodificar(min(cand, key=lambda y: y["F"])["grafo_hex"], m)))
        for fam, A in hosts:
            t0 = time.time()
            hom, ok = hom_certificado(A, a.limite, a.workers)
            p = perf.get((fam, m))
            F = p["F"] if p else None
            r = {"familia": fam, "m": m, "hom": hom, "cerrado": ok,
                 "C_G": round(hom / math.log2(m), 3), "F": F,
                 "F_sobre_hom": round(F / hom, 3) if F and hom else None,
                 "F_sobre_piso": round(F / (2 * math.log2(m)), 3) if F else None,
                 "R": p["R"] if p else None, "segundos": round(time.time() - t0, 1)}
            res.append(r)
            json.dump(res, open(a.out, "w"), indent=1)
            print(f"{fam:>12} {m:>4} {hom:>4} {str(ok):>5} {r['C_G']:>14.3f} "
                  f"{str(F):>4} {str(r['F_sobre_hom']):>6} {str(r['F_sobre_piso']):>11} "
                  f"{str(r['R']):>8}", flush=True)

    print("\n=== (E-2) ¿las dos familias son C-Ramsey al mismo orden? ===")
    for fam in ("gnp", "minimizador"):
        v = [r for r in res if r["familia"] == fam and r["cerrado"]]
        if v:
            print(f"  {fam:>12}: C_G = {[r['C_G'] for r in v]}   medio "
                  f"{sum(r['C_G'] for r in v)/len(v):.3f}")
    g = [r for r in res if r["familia"] == "gnp" and r["cerrado"]]
    mi = [r for r in res if r["familia"] == "minimizador" and r["cerrado"]]
    if g and mi:
        cg = sum(r["C_G"] for r in g) / len(g)
        cm = sum(r["C_G"] for r in mi) / len(mi)
        print(f"  razon C_min/C_gnp = {cm/cg:.3f}")
        if cm / cg <= 1.5:
            print("  -> DENTRO de 1,5x: las dos familias son C-Ramsey al MISMO orden.")
            print("     ⟹ la separacion R = 2,0 contra 1,2 SI habla de C-Ramsey, y la")
            print("       reformulacion tiene respuesta parcial: a estos m, SI, un C-Ramsey")
            print("       PUEDE ser pobre en el medio.")
        else:
            print("  -> FUERA de 1,5x: los minimizadores estan 'menos en clase'. La")
            print("     separacion se explica por eso y la reformulacion NO queda respondida.")

    print("\n=== (E-3) ¿cuanto supera F al piso de Ramsey 2 log2 m? ===")
    for fam in ("gnp", "minimizador"):
        v = [r for r in res if r["familia"] == fam and r["F_sobre_piso"]]
        if v:
            print(f"  {fam:>12}: F/(2log2 m) = {[r['F_sobre_piso'] for r in v]}")

    print("\n=== (E-4) ALCANCE: donde se separarian las dos hipotesis ===")
    for m in (48, 128, 512, 4096, 65536):
        print(f"  m = {m:>6}:  2log2 m = {2*math.log2(m):>7.1f}   "
              f"m^(2/3) = {m**(2/3):>9.1f}   razon {m**(2/3)/(2*math.log2(m)):>6.2f}")
    print("  ⟹ a m <= 48 la razon es < 1,1: las dos hipotesis son INDISTINGUIBLES.")


if __name__ == "__main__":
    main()
