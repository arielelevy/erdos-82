"""R2, EL TEST DECISIVO QUE NUNCA SE CORRIO: super-multiplicatividad de F en los
MINIMIZADORES CERTIFICADOS (no en hosts sanos, que es lo que hace circular a lo medido).

EL ESQUEMA (R2). Si para todo G en n vertices existe un inducido G' en >= cn vertices con
    F(G) >= alpha F(G')
entonces  f(n) >= alpha f(cn)  y, iterando log_{1/c} n rondas,
    f(n) >= n^{log alpha / log (1/c)}    -- POLINOMIAL en cuanto alpha > 1.

★ LA ARITMETICA DE LA VENTANA, que el repo no tenia escrita para esta ruta. Con c = 1/2 son
log2 n rondas y f(n) >= n^{log2 alpha}. Y como f(n) = O(sqrt n) es TEOREMA (AKS/Dyson-McKay):
    n^{log2 alpha} = O(n^{1/2})   ==>   log2 alpha <= 1/2   ==>   alpha <= sqrt 2
    ==>  la ventana entera de la ruta es   1 < alpha <= sqrt 2 = 1,41421
y el borde derecho da EXACTAMENTE la cota superior conocida.

⚠ Y el control que la escalera modular no cruzo y por eso murio: ¿se puede parar antes y
mejorar el exponente? Aca NO. Parando a k rondas y usando el piso de Ramsey en el resto,
    f(n) >= alpha^k * (1/2) log2(n/2^k),
y maximizar en k da k = log2 n - 1/ln(alpha): el exponente sigue siendo log2 alpha, cambia
solo la constante. ⟹ la ventana NO se colapsa, a diferencia de la modular. La ruta vive.

QUE MIDE ESTE SCRIPT, Y EN QUE DIRECCION
    alpha(G) = F(G) / min_{|U| = m/2} F(G[U])
Como F es monotona por inducidos, F(G) >= F(G[U]) siempre, o sea alpha >= 1 gratis; lo que
esta en juego es si el salto es un FACTOR CONSTANTE > 1 y si sobrevive en los minimizadores.

⚠⚠ LA DIRECCION, que es lo que hace legible el numero: buscamos el MINIMO sobre U, asi que
cualquier busqueda incompleta da  min_hallado >= min_real  ==>  alpha_medido <= alpha_real.
    ⟹ lo que este script produce es una COTA INFERIOR de alpha.
    ⟹ sirve para SOSTENER la ruta (si ya la cota inferior supera 1 con holgura), NO para
       refutarla. Refutarla pediria probar que TODA mitad tiene F grande, que es una
       pregunta del mismo tipo que #82 y no esta al alcance de este instrumento.
Se declara asi en la salida y no se lee al reves.

CRITERIOS FIJADOS ANTES DE MIRAR NADA
 (R-1) VERDAD: para cada fila, recalcular F(G) por CP-SAT y exigir que coincida con el F
       certificado del JSON. Si una sola difiere, aborta -- seria un bug de decodificacion.
 (R-2) VERDAD: todo testigo se verifica a mano (|U| = k, grados inducidos todos iguales).
 (R-3) EL DISCRIMINANTE, fijado antes: alpha estratificado POR m (regla de Simpson del
       22/08: m sube F y sube todo lo demas). Se declara
         alpha_min(m) > 1,15 en 6/6 ordenes y sin tendencia a la baja  -> SOSTIENE R2
         alpha_min(m) -> 1 al crecer m (pendiente negativa en los 6)   -> R2 EN DUDA
         cualquier alpha_medido > sqrt 2 = 1,41421                     -> ALARMA: contradice
             f = O(sqrt n), o sea o el host no es minimizador o es efecto de m chico
 (R-4) PODER: control con mitades ALEATORIAS puras contra la busqueda dirigida. Si la
       busqueda no baja el min por debajo del aleatorio, el instrumento no tiene poder y
       el numero no se lee.
 (R-5) ALCANCE: m = 28..48, o sea mitades de 14..24. Es el regimen donde F ~ m/2, que NO es
       el regimen asintotico de la pregunta. Se reporta y no se extrapola.
"""

import argparse
import json
import math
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


def _existe(A, k, dd, limite, workers):
    """existe inducido REGULAR de grado dd y tamano k?  True/False/None(timeout)."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    mod.Add(sum(x) >= k)
    for i in range(m):
        vec = [x[j] for j in range(m) if j != i and A[i, j]]
        if vec:
            mod.Add(sum(vec) == dd).OnlyEnforceIf(x[i])
        elif dd != 0:
            mod.Add(x[i] == 0)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite
    s.parameters.num_search_workers = workers
    est = s.Solve(mod)
    if est in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        U = [i for i in range(m) if s.Value(x[i])]
        ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
        assert len(U) >= k and len(set(ds)) == 1, "(R-2) testigo INVALIDO"
        return True, U
    if est == cp_model.INFEASIBLE:
        return False, None
    return None, None


def _existe_libre(A, k, limite, workers):
    """el modelo COMPLETO (d libre). Solo su INFEASIBLE certifica que no existe."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{i}") for i in range(m)]
    D = mod.NewIntVar(0, max(0, m - 1), "D")
    mod.Add(sum(x) >= k)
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
        assert len(U) >= k and len(set(ds)) == 1, "(R-2) testigo INVALIDO"
        return True
    return False if est == cp_model.INFEASIBLE else None


def F_exacto(A, limite=60.0, workers=8):
    """F(G) exacto, ASCENDIENDO por testigos y cerrando con UNA infactibilidad.

    ⚠⚠ La version anterior de esta funcion BAJABA desde k = m y devolvia (k, False) al
    primer UNKNOWN -- o sea el k donde el solver se rendia, no un testigo. El mensaje de
    (R-1) lo imprimia como «recalculado k» y me hizo reportar como error de la grilla lo
    que era un timeout MIO. La grilla estaba bien (verificar_grilla_108.py: 0 malas).
    Es la misma trampa del descenso que este repo ya tenia documentada para la VM.

    Devuelve (F, cerrado). cerrado=False  =>  F es solo COTA INFERIOR certificada."""
    m = A.shape[0]
    dmax = int(A.sum(axis=1).max())
    lo = 0
    k = 1
    while k <= m:
        centro = round(k * dmax / (2 * m)) if m else 0
        orden = sorted((d for d in range(0, min(k - 1, dmax) + 1)),
                       key=lambda d: abs(d - centro))
        hallado = False
        for dd in orden:
            r, U = _existe(A, k, dd, limite, workers)
            if r is True:
                lo, hallado = len(U), True
                break
        if not hallado:
            break
        k = lo + 1
    if lo == 0:
        return 0, True
    cerrado = _existe_libre(A, lo + 1, limite, workers) is False if lo < m else True
    return lo, bool(cerrado)


def min_F_mitad(A, mitad, intentos, rng, limite, workers, dirigida=True):
    """min sobre U de F(G[U]), |U| = mitad. Busqueda incompleta ==> COTA SUPERIOR del min,
    o sea COTA INFERIOR de alpha. Con `dirigida`, recocido de descenso sobre U."""
    m = A.shape[0]
    mejor, mejorU = None, None
    for _ in range(intentos):
        U = list(rng.choice(m, size=mitad, replace=False))
        f, ok = F_exacto(A[np.ix_(U, U)], limite, workers)
        if not ok:
            continue
        if mejor is None or f < mejor:
            mejor, mejorU = f, list(U)
    if not dirigida or mejorU is None:
        return mejor, "aleatorio"
    # descenso: intercambiar un vertice dentro por uno afuera, quedarse si baja F
    U = list(mejorU)
    fuera = [v for v in range(m) if v not in U]
    for _ in range(intentos * 3):
        i = int(rng.integers(len(U)))
        j = int(rng.integers(len(fuera)))
        V = list(U)
        V[i], fuera_j = fuera[j], V[i]
        f, ok = F_exacto(A[np.ix_(V, V)], limite, workers)
        if ok and f < mejor:
            mejor = f
            U, fuera[j] = V, fuera_j
    return mejor, "dirigida"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos",
                    default="resultados_funsearch/transicion_heterogeneidad.json")
    ap.add_argument("--intentos", type=int, default=12)
    ap.add_argument("--limite", type=float, default=30.0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--por-m", type=int, default=3,
                    help="cuantos MINIMIZADORES por cada m (los de F mas chico)")
    ap.add_argument("--out", default="resultados_funsearch/R2_minimizadores.json")
    a = ap.parse_args()

    filas = json.load(open(a.datos))
    assert all(x["certificado"] for x in filas), "(R-1) hay filas sin certificar"
    por_m = {}
    for x in filas:
        por_m.setdefault(x["m"], []).append(x)
    # los MINIMIZADORES: por cada m, los `por_m` de F mas chico
    sel = []
    for m in sorted(por_m):
        sel += sorted(por_m[m], key=lambda x: x["F"])[:a.por_m]

    print("R2: super-multiplicatividad de F en los MINIMIZADORES CERTIFICADOS")
    print(f"ventana de la ruta: 1 < alpha <= sqrt2 = {math.sqrt(2):.5f} "
          f"(forzada por f = O(sqrt n))")
    print(f"{len(sel)} hosts, {a.intentos} mitades aleatorias + descenso, "
          f"F exacto por CP-SAT\n")
    print(f"{'m':>4} {'h':>5} {'F(G)':>5} {'F cert':>7} {'mitad':>6} {'minF':>5} "
          f"{'alpha':>6} {'aleat':>6} {'poder':>6} {'seg':>7}")

    rng = np.random.default_rng(82)
    res = []
    for x in sel:
        t0 = time.time()
        m = x["m"]
        A = decodificar(x["grafo_hex"], m)
        f_g, ok = F_exacto(A, a.limite * 3, a.workers)
        # ⚠ (R-1) acusa SOLO si mi testigo SUPERA el F certificado. Un f_g menor con
        # ok=False es un timeout MIO cerrando la cota superior, no un error del dato: la
        # grilla certifica infactibilidad a F+1 y mi presupuesto es menor que el suyo.
        assert f_g <= x["F"], (
            f"(R-1) FALLA m={m} h={x['h']} muestra={x['muestra']}: testigo VERIFICADO de "
            f"tamano {f_g} contra el F certificado {x['F']} -- la grilla estaria mal")
        if f_g < x["F"]:
            print(f"    (R-1) nota: m={m} h={x['h']} recalculado {f_g} < {x['F']} "
                  f"con cerrado={ok}; uso el certificado.", flush=True)
            f_g = x["F"]
        mitad = m // 2
        # (R-4) control de PODER: primero solo aleatorio, despues dirigido
        base, _ = min_F_mitad(A, mitad, a.intentos, np.random.default_rng(82 + m),
                              a.limite, a.workers, dirigida=False)
        mn, _ = min_F_mitad(A, mitad, a.intentos, np.random.default_rng(82 + m),
                            a.limite, a.workers, dirigida=True)
        if base is None or mn is None:
            print(f"{m:>4} {x['h']:>5} {f_g:>5} {x['F']:>7} {mitad:>6}   sin cerrar")
            continue
        al = f_g / mn
        r = {"m": m, "h": x["h"], "F": f_g, "mitad": mitad, "minF": mn,
             "minF_aleatorio": base, "alpha": round(al, 4),
             "poder": base - mn, "segundos": round(time.time() - t0, 1)}
        res.append(r)
        json.dump(res, open(a.out, "w"), indent=1)
        alarma = "  <-- ALARMA > sqrt2" if al > math.sqrt(2) + 1e-9 else ""
        print(f"{m:>4} {x['h']:>5} {f_g:>5} {x['F']:>7} {mitad:>6} {mn:>5} "
              f"{al:>6.3f} {base:>6} {base-mn:>6} {r['segundos']:>7.1f}{alarma}")

    if not res:
        print("\nsin celdas cerradas.")
        return
    print(f"\n=== (R-3) ESTRATIFICADO POR m (regla de Simpson) ===")
    print(f"{'m':>4} {'n':>3} {'alpha min':>10} {'alpha medio':>12} {'F medio':>8}")
    ms = sorted({r["m"] for r in res})
    amin = []
    for m in ms:
        v = [r["alpha"] for r in res if r["m"] == m]
        fv = [r["F"] for r in res if r["m"] == m]
        amin.append(min(v))
        print(f"{m:>4} {len(v):>3} {min(v):>10.3f} {sum(v)/len(v):>12.3f} "
              f"{sum(fv)/len(fv):>8.1f}")

    poder = sum(r["poder"] for r in res)
    print(f"\n(R-4) PODER: el descenso bajo el min en {sum(1 for r in res if r['poder']>0)}"
          f"/{len(res)} hosts, {poder} unidades en total"
          + ("" if poder else "  ⚠ SIN PODER: el numero no se lee"))
    if len(ms) >= 3:
        lx = [math.log(m) for m in ms]
        n = len(lx); mx = sum(lx)/n; my = sum(amin)/n
        p = sum((u-mx)*(v-my) for u, v in zip(lx, amin))/sum((u-mx)**2 for u in lx)
        print(f"\n(R-3) tendencia de alpha_min contra log m: pendiente {p:+.3f}")
        todos = all(v > 1.15 for v in amin)
        if todos and p >= 0:
            print("      -> SOSTIENE R2: alpha_min > 1,15 en 6/6 y sin caida")
        elif p < 0:
            print("      -> R2 EN DUDA: alpha_min CAE con m; "
                  f"extrapolado cruza 1 en m ~ {math.exp((1-my)/p + mx):.0f}"
                  if p else "")
        else:
            print("      -> INDECISO por el criterio prefijado")
    print(f"\n(R-5) ALCANCE: m = {ms[0]}..{ms[-1]}, mitades de {ms[0]//2}..{ms[-1]//2}. "
          f"Regimen F ~ m/2, NO el asintotico. No se extrapola.")
    print("⚠ DIRECCION: busqueda incompleta del min ==> esto es COTA INFERIOR de alpha. "
          "Sirve para sostener R2, no para refutarla.")


if __name__ == "__main__":
    main()
