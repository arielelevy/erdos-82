"""¿Los hosts EN CLASE a m = 128 se sientan en el PISO de Ramsey, o lo superan?

DE DONDE SALE. perfil_en_clase midio que a m <= 40 los minimizadores de la grilla estan EN
CLASE (hom certificado, C_G ~ 1,7) y tienen F/(2 log2 m) = 1,04..1,16, o sea PEGADO al piso
de Ramsey -- el escenario pesimista del que habla la reformulacion "¿puede un C-Ramsey ser
pobre en el medio?". Pero a m <= 48 las dos hipotesis distan < 1,2x: ilegible.

    m = 128:  2 log2 m = 14,0   contra   m^(2/3) = 25,4    razon 1,81   <- YA se separan

⟹ LA PREGUNTA AQUI: en los hosts EN CLASE certificados que el paper usa a m = 128, ¿F esta
en 14 (piso de Ramsey) o en 25 (la escala de KSW)?

★ Y LA DIRECCION ES LA BARATA, que es lo que hace esto factible. Mostrar que F es GRANDE
pide solo un TESTIGO (SAT, y se verifica a mano). Mostrar que es CHICO pediria
infactibilidad, que a m = 128 no cierra. Como la hipotesis "pobre en el medio" dice F CHICO,
un testigo grande la REFUTA en ese host -- y los testigos son la direccion barata.

CRITERIOS FIJADOS ANTES DE MIRAR
 (P-1) VERDAD: todo testigo se verifica a mano (|U| = k, grados inducidos todos iguales) y
       ademas se re-verifica que el host esta EN CLASE con el hom que el repo le certifico.
 (P-2) EL DISCRIMINANTE, prefijado:
         F >= 20  (o sea > 1,4 x el piso 14)  -> el host NO esta en el piso: la hipotesis
                                                 "pobre en el medio" FALLA ahi
         F <= 16  con testigos agotados        -> compatible con el piso (no probado: haria
                                                 falta infactibilidad, que no cierra)
         17..19                                -> INDECISO, se declara
 (P-3) DIRECCION: un timeout buscando testigo NO prueba que no exista. Se reporta el mayor
       testigo VERIFICADO y se dice explicitamente que es cota inferior.
 (P-4) CONTROL DE PODER: el mismo barrido en G(128,1/2), donde KSW predice F grande. Si ahi
       tampoco encuentra testigos, el instrumento no tiene poder y no se lee nada.
 (P-5) se reporta el grado d del testigo: si cae en el MEDIO (d/k ~ 1/2) confirma el perfil.
"""

import argparse
import glob
import json
import math
import os
import time

import numpy as np


def leer_txt(ruta):
    with open(ruta) as fh:
        txt = fh.read().split()
    m = int(txt[0])
    bits = "".join(txt[1:])
    assert len(bits) >= m * m, f"{ruta}: {len(bits)} bits para m={m}"
    A = np.array([[1 if bits[i * m + j] == "1" else 0 for j in range(m)]
                  for i in range(m)], dtype=np.int8)
    assert (A == A.T).all(), f"{ruta}: adyacencia no simetrica"
    assert A.diagonal().sum() == 0, f"{ruta}: hay lazos"
    return A


def testigo_regular(A, k, dcentro, ventana, limite, workers):
    """existe inducido regular de tamano >= k?  Ventana de grados alrededor de dcentro."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    dmax = int(A.sum(axis=1).max())
    orden = sorted((d for d in range(max(0, dcentro - ventana),
                                     min(dmax, dcentro + ventana) + 1)),
                   key=lambda d: abs(d - dcentro))
    for dd in orden:
        mod = cp_model.CpModel()
        x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
        mod.Add(sum(x) >= k)
        for i in range(m):
            vec = [x[j] for j in range(m) if j != i and A[i, j]]
            if len(vec) < dd:
                mod.Add(x[i] == 0)
            else:
                mod.Add(sum(vec) == dd).OnlyEnforceIf(x[i])
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = limite
        s.parameters.num_search_workers = workers
        est = s.Solve(mod)
        if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            U = [i for i in range(m) if s.Value(x[i])]
            ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
            assert len(U) >= k and set(ds) == {dd}, "(P-1) testigo INVALIDO"
            return len(U), dd
    return None, None


def barrido(nombre, A, limite, workers):
    m = A.shape[0]
    piso = 2 * math.log2(m)
    q = A.sum() / (m * (m - 1))
    mejor, mejord = 0, None
    k = int(piso)                      # arrancar en el piso de Ramsey
    while k <= m:
        dc = max(1, round(q * k))      # el grado inducido esperado: el MEDIO
        sz, dd = testigo_regular(A, k, dc, 4, limite, workers)
        if sz is None:
            break
        mejor, mejord = sz, dd
        k = sz + 1
    return {"host": nombre, "m": m, "q": round(float(q), 4),
            "piso_2log2m": round(piso, 1), "kSW_m23": round(m ** (2 / 3), 1),
            "F_testigo": mejor, "d_testigo": mejord,
            "d_sobre_k": round(mejord / mejor, 3) if mejor else None,
            "sobre_piso": round(mejor / piso, 3) if mejor else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limite", type=float, default=120.0)
    ap.add_argument("--workers", type=int, default=14)
    ap.add_argument("--out", default="resultados_funsearch/piso_ramsey_m128.json")
    a = ap.parse_args()

    hosts = []
    for ruta in sorted(glob.glob("j3_m128_*.txt")):
        hosts.append((os.path.basename(ruta).replace(".txt", ""), leer_txt(ruta)))
    rng = np.random.default_rng(82)                       # (P-4) control de poder
    M = (rng.random((128, 128)) < 0.5).astype(np.int8)
    M = np.triu(M, 1); hosts.append(("G(128,1/2) [control]", M + M.T))

    print("¿F en el PISO de Ramsey (14) o en la escala de KSW (25,4)?  m = 128")
    print("direccion BARATA: testigos verificados. Un testigo grande REFUTA 'pobre en el medio'.")
    print(f"\n{'host':>22} {'q':>7} {'piso':>6} {'m^2/3':>7} {'F testigo':>10} "
          f"{'d':>4} {'d/k':>6} {'F/piso':>7} {'veredicto':>12} {'seg':>7}")
    res = []
    for nombre, A in hosts:
        t0 = time.time()
        r = barrido(nombre, A, a.limite, a.workers)
        r["segundos"] = round(time.time() - t0, 1)
        F = r["F_testigo"]
        r["veredicto"] = ("NO en piso" if F >= 20 else
                          "compat piso" if F <= 16 else "INDECISO")
        res.append(r); json.dump(res, open(a.out, "w"), indent=1)
        print(f"{nombre:>22} {r['q']:>7.4f} {r['piso_2log2m']:>6} {r['kSW_m23']:>7} "
              f"{F:>10} {str(r['d_testigo']):>4} {str(r['d_sobre_k']):>6} "
              f"{str(r['sobre_piso']):>7} {r['veredicto']:>12} {r['segundos']:>7.1f}",
              flush=True)

    ctrl = [r for r in res if "control" in r["host"]][0]
    print(f"\n(P-4) PODER: el control G(128,1/2) llego a F >= {ctrl['F_testigo']} "
          f"(KSW predice ~{ctrl['kSW_m23']})"
          + ("" if ctrl["F_testigo"] >= 20 else
             "  ⚠ SIN PODER: el instrumento no encuentra ni lo que deberia. No se lee nada."))
    enclase = [r for r in res if "control" not in r["host"]]
    print(f"\n(P-2) sobre los {len(enclase)} hosts EN CLASE:")
    for r in enclase:
        print(f"    {r['host']:>18}: F >= {r['F_testigo']} = {r['sobre_piso']}x el piso, "
              f"grado {r['d_testigo']} (d/k = {r['d_sobre_k']})  -> {r['veredicto']}")
    print("\n(P-3) ⚠ todos los F son COTAS INFERIORES por testigo verificado. Que el barrido")
    print("      se detenga NO prueba que no haya uno mas grande.")


if __name__ == "__main__":
    main()
