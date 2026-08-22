"""¿F en el PISO de Ramsey o por encima? A m = 128 y 256, por BUSQUEDA LOCAL + verificacion.

POR QUE NO CP-SAT. El primer intento (piso_ramsey_m128.py) preguntaba a CP-SAT «¿existe
inducido d-regular de tamano >= k?» y a m = 128 no cerro ni el primer host en 15 minutos.
⚠ Es un error de instrumento MIO, y el tercero del dia de la misma familia: para la direccion
BARATA no hace falta un solver COMPLETO. Un testigo no hay que PROBARLO optimo: hay que
ENCONTRARLO y verificarlo. CP-SAT gasta su tiempo en poder decir «no existe», que es
justamente lo que aca no se necesita.

⟹ busqueda local sobre el conjunto, con verificacion exacta a mano. Barata y suficiente.

QUE DECIDE. perfil_en_clase midio que a m <= 40 los minimizadores EN CLASE tienen
F/(2 log2 m) = 1,04..1,16, o sea pegados al piso de Ramsey. Pero a m <= 48 el piso 2log2 m y
la escala de KSW m^{2/3} distan < 1,2x: ilegible. A m = 128 distan 1,81x y a m = 256, 2,4x.

    la hipotesis «pobre en el medio» dice F CHICO
    ⟹ un TESTIGO grande la REFUTA en ese host, y los testigos son la direccion barata

CRITERIOS FIJADOS ANTES DE MIRAR
 (B-1) VERDAD: todo testigo se verifica a mano: |U| = k y TODOS los grados inducidos iguales.
       Un conjunto que no pasa la verificacion no se cuenta, pase lo que pase el buscador.
 (B-2) EL DISCRIMINANTE, prefijado sobre F/(2 log2 m) con F = mayor testigo verificado:
         >= 1,5   -> el host NO esta en el piso: «pobre en el medio» FALLA ahi
         <= 1,1   -> compatible con el piso (NO probado: seria cota inferior)
         entre    -> INDECISO, se declara
 (B-3) DIRECCION: F es COTA INFERIOR. Que la busqueda se detenga no prueba nada.
 (B-4) CONTROL DE PODER: el mismo buscador en G(m,1/2), donde KSW predice F ~ m^{2/3}. Si ahi
       no llega, el instrumento no tiene poder y no se lee ninguna fila.
 (B-5) CONTROL DE CLASE: se recertifica hom de cada host por CP-SAT en modo decision antes de
       leer su fila. Un host fuera de clase no dice nada sobre C-Ramsey.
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
        t = fh.read().split()
    m = int(t[0])
    bits = "".join(t[1:])
    A = np.array([[1 if bits[i * m + j] == "1" else 0 for j in range(m)]
                  for i in range(m)], dtype=np.int8)
    assert (A == A.T).all() and A.diagonal().sum() == 0, ruta
    return A


def verificar(A, U, d=None):
    """(B-1) verificacion a mano, sin confiar en el buscador."""
    U = list(U)
    if len(set(U)) != len(U):
        return False, None
    ds = [int(sum(A[v, u] for u in U if u != v)) for v in U]
    if len(set(ds)) != 1:
        return False, None
    return (d is None or ds[0] == d), ds[0]


def _recocer(A, k, d, rng, iteraciones, T0):
    """|U| = k con objetivo FIJO d: minimizar sum_v (g_v - d)^2. Devuelve U o None.

    ⚠ Tercera version. La 1a hacia descenso estricto (control (B-4): 0 en el aleatorio).
    La 2a recocia la VARIANZA alrededor de la media flotante -- mal condicionada, porque el
    objetivo se mueve con el estado. Con d FIJO el paisaje es mucho mas limpio, y ademas
    permite dirigir el movimiento al vertice que mas se desvia."""
    m = A.shape[0]
    U = list(rng.choice(m, size=k, replace=False))
    dentro = np.zeros(m, dtype=np.int64)
    for u in U:
        dentro += A[u]
    enU = np.zeros(m, dtype=bool)
    enU[U] = True
    coste = float(((dentro[U] - d) ** 2).sum())
    for t in range(iteraciones):
        if coste == 0.0:
            return list(U)
        T = max(0.05, T0 * (0.9999 ** (t % (iteraciones // 5 + 1))))
        g = dentro[U] - d
        i = (int(np.argmax(np.abs(g))) if rng.random() < 0.7
             else int(rng.integers(k)))       # 70% dirigido al peor, 30% al azar
        v = U[i]
        fuera = np.where(~enU)[0]
        if len(fuera) == 0:
            return None
        w = int(fuera[rng.integers(len(fuera))])
        Ub = U[:i] + U[i + 1:]
        db = dentro - A[v]
        cn = float(((db[Ub] + A[w][Ub] - d) ** 2).sum() + (db[w] - d) ** 2)
        if cn <= coste or rng.random() < math.exp(-(cn - coste) / T):
            enU[v] = False
            enU[w] = True
            dentro = db + A[w]
            U = Ub + [w]
            coste = cn
    return None


def buscar(A, k, rng, iteraciones, reinicios, T0=4.0, semilla=None):
    """Barre d en VENTANA alrededor del grado inducido esperado q*k y recoce con d FIJO."""
    m = A.shape[0]
    q = float(A.sum()) / (m * (m - 1))
    centro = max(0, min(k - 1, int(round(q * (k - 1)))))
    ds = sorted(range(max(0, centro - 3), min(k - 1, centro + 3) + 1),
                key=lambda d: abs(d - centro))
    for d in ds:
        if (k * d) % 2:
            continue                      # k*d = 2 e(U) tiene que ser PAR
        for _ in range(max(1, reinicios // len(ds) + 1)):
            U = _recocer(A, k, d, rng, iteraciones, T0)
            if U is not None:
                ok, dd = verificar(A, U)
                if ok and dd == d:
                    return list(U), d
    return None


def hom_decision(A, cap, limite, workers):
    """(B-5) ¿hom <= cap? UNSAT en las dos direcciones = SI, certificado."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    for clique in (True, False):
        mod = cp_model.CpModel()
        x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
        mod.Add(sum(x) >= cap + 1)
        for i in range(m):
            for j in range(i + 1, m):
                if bool(A[i, j]) != clique:
                    mod.AddBoolOr([x[i].Not(), x[j].Not()])
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = limite
        s.parameters.num_search_workers = workers
        est = s.Solve(mod)
        if est != cp_model.INFEASIBLE:
            return False if est in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--iteraciones", type=int, default=4000)
    ap.add_argument("--reinicios", type=int, default=40)
    ap.add_argument("--cap-C", type=float, default=2.5)
    ap.add_argument("--limite", type=float, default=60.0)
    ap.add_argument("--workers", type=int, default=14)
    ap.add_argument("--out", default="resultados_funsearch/piso_ramsey_busqueda.json")
    a = ap.parse_args()

    hosts = [(os.path.basename(r).replace(".txt", ""), leer_txt(r))
             for r in sorted(glob.glob("j3_m*.txt"))]
    rng = np.random.default_rng(82)
    for m in (128, 256):
        M = (rng.random((m, m)) < 0.5).astype(np.int8)
        M = np.triu(M, 1)
        hosts.append((f"G({m},1/2) [control]", M + M.T))

    print("¿F en el PISO de Ramsey o por encima?  busqueda local + verificacion a mano")
    print(f"{'host':>22} {'m':>4} {'piso':>6} {'m^2/3':>7} {'F testigo':>10} {'d':>4} "
          f"{'d/k':>6} {'F/piso':>7} {'en clase':>9} {'veredicto':>12} {'seg':>6}")
    res = []
    for nombre, A in hosts:
        t0 = time.time()
        m = A.shape[0]
        piso = 2 * math.log2(m)
        cap = int(a.cap_C * math.log2(m))
        enclase = hom_decision(A, cap, a.limite, a.workers)
        F, dF, Uprev = 0, None, None
        k = 6
        fallos = 0
        while k <= m:
            r = buscar(A, k, rng, a.iteraciones, a.reinicios, semilla=Uprev)
            if r is None:
                fallos += 1
                if fallos >= 3:            # tolerar huecos: F_k no es monotona en k
                    break
                k += 1
                continue
            fallos = 0
            U, d = r
            Uprev = U
            ok, dd = verificar(A, U)
            assert ok and len(U) == k, "(B-1) testigo NO verifica"
            F, dF = k, dd
            k += 1
        sp = F / piso if F else 0
        ver = "NO en piso" if sp >= 1.5 else ("compat piso" if sp <= 1.1 else "INDECISO")
        r = {"host": nombre, "m": m, "piso": round(piso, 1),
             "m23": round(m ** (2 / 3), 1), "F": F, "d": dF,
             "d_sobre_k": round(dF / F, 3) if F else None,
             "F_sobre_piso": round(sp, 3), "en_clase": enclase, "veredicto": ver,
             "segundos": round(time.time() - t0, 1)}
        res.append(r); json.dump(res, open(a.out, "w"), indent=1)
        print(f"{nombre:>22} {m:>4} {r['piso']:>6} {r['m23']:>7} {F:>10} {str(dF):>4} "
              f"{str(r['d_sobre_k']):>6} {sp:>7.3f} {str(enclase):>9} {ver:>12} "
              f"{r['segundos']:>6.0f}", flush=True)

    ctrl = [r for r in res if "control" in r["host"]]
    print(f"\n(B-4) PODER: los controles G(m,1/2) llegaron a "
          f"{[(r['m'], r['F'], r['m23']) for r in ctrl]}  (m, F hallado, KSW predice)")
    if all(r["F_sobre_piso"] < 1.5 for r in ctrl):
        print("  ⚠⚠ SIN PODER: ni en el aleatorio el buscador supera 1,5x el piso.")
        print("     NO SE LEE NINGUNA FILA. Hace falta un buscador mejor, no una conclusion.")
    else:
        print("  ✓ el buscador encuentra en el aleatorio lo que KSW predice ⟹ hay poder.")
        for r in res:
            if "control" not in r["host"]:
                print(f"    {r['host']:>18}: F >= {r['F']} = {r['F_sobre_piso']}x piso, "
                      f"en clase {r['en_clase']}  -> {r['veredicto']}")
    print("\n(B-3) ⚠ todos los F son COTAS INFERIORES por testigo verificado.")


if __name__ == "__main__":
    main()
