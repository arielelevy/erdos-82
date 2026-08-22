"""★★★ LA ESCALERA MODULAR: el frente de #82 con el caso base PROBADO.

LA IDEA
-------
M_q(G) = mayor |U| tal que TODOS los grados de G[U] son congruentes entre si mod q.

    q = 2      M_2 >= n/2                      TEOREMA (Gallai): el conjunto de vertices se
                                               parte en dos, cada parte induce grados pares
    q > Delta  M_q = F                         grados congruentes mod q > Delta  <=>  iguales
    siempre    M_q >= F

⟹ #82 sale de SUBIR LA ESCALERA 2 -> 4 -> 8 -> ... -> q* > Delta reteniendo.

LA ARITMETICA, y es lo que vuelve decisiva la medicion
------------------------------------------------------
Si vale la hipotesis de COCIENTE   M_{2q} >= M_q / C   para todo q diadico, entonces
iterando desde q=2 hasta q* ~ n hay log2(n) pasos y

    F = M_{q*} >= M_2 / C^{log2 n} >= (n/2) * n^{-log2 C}  =  n^{1 - log2 C} / 2

    ⟹  POLINOMIAL  si y solo si  log2 C < 1,  o sea  C < 2.

★ ASI QUE EL DISCRIMINANTE ES UN NUMERO: C < 2. Y no hace falta retencion constante: basta
que el cociente por nivel se mantenga por debajo de 2.
⚠ Y ojo: C = 2 es exactamente «perder la mitad por nivel», que es lo que uno esperaria de un
argumento ingenuo (elegir la clase de congruencia mas popular de las 2 nuevas). O sea el
enunciado que hace falta es «hacerlo MEJOR que el palomar trivial», por poco que sea.

CRITERIOS, FIJADOS ANTES DE CORRER
  (L-1) VERDAD. M_2 >= ceil(n/2) en TODO grafo (Gallai). Si falla, el modelo esta mal y no
        se lee nada mas.
  (L-2) CONSISTENCIA. M_q >= F para todo q, y M_q = F en cuanto q > Delta. Y M_q es
        no-creciente en la escalera diadica (mas fino = mas restrictivo).
  (L-3) EL DISCRIMINANTE. Los cocientes r_q = M_q / M_{2q} sobre toda la escalera y todos
        los hosts. Si max r_q < 2 => la escalera da POLINOMIAL en los hosts medidos.
        Si algun r_q >= 2 => ahi esta el paso que rompe, y hay que mirarlo.
  (L-4) ESTRATIFICAR por n (regla de Simpson del repo) y reportar el peor cociente por n,
        no el promedio pooled.
  (L-5) ⚠ ALCANCE: n <= 26 por fuerza bruta / CP-SAT exacto. NO es una asintotica. La
        trampa del m chico mordio ocho veces en este repo.

USO
    python escalera_modular.py [n_max]
"""

import itertools
import math
import sys

import numpy as np

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 22
RNG = np.random.default_rng(82)


def M_q(A, q, limite_s=60.0):
    """mayor |U| con todos los grados de G[U] congruentes entre si mod q. CP-SAT exacto."""
    from ortools.sat.python import cp_model
    n = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(n)]
    r = mod.NewIntVar(0, q - 1, "r")
    for v in range(n):
        vec = [x[u] for u in range(n) if u != v and A[v, u]]
        d = mod.NewIntVar(0, n, f"d{v}")
        mod.Add(d == (sum(vec) if vec else 0))
        k = mod.NewIntVar(0, n, f"k{v}")
        # si v esta adentro:  d = r + q*k
        mod.Add(d == r + q * k).OnlyEnforceIf(x[v])
    mod.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite_s
    s.parameters.num_search_workers = 8
    est = s.Solve(mod)
    U = [v for v in range(n) if s.Value(x[v])]
    # verificacion a mano
    if U:
        ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
        assert len({d % q for d in ds}) == 1, "CP-SAT devolvio conjunto INVALIDO"
    return len(U), (est == cp_model.OPTIMAL)


def F_exacto(A):
    n = A.shape[0]
    return M_q(A, n + 1)[0]          # congruentes mod q > Delta  <=>  iguales


def gnp(n, p=0.5):
    U = RNG.random((n, n))
    A = (U < p).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def aks(n):
    p = 0.25 + np.arange(n) / (2.0 * n)
    P = np.outer(p, p)                       # el kernel REAL de AKS: multiplicativo
    U = RNG.random((n, n))
    A = (U < P).astype(np.int8)
    A = np.triu(A, 1)
    return A + A.T


def umbral(n):
    idx = np.arange(n)
    A = ((idx[:, None] + idx[None, :]) < n).astype(np.int8)
    np.fill_diagonal(A, 0)
    return A


def main():
    print("LA ESCALERA MODULAR:  M_2 -> M_4 -> M_8 -> ... -> F")
    print("=" * 100)
    print("discriminante prefijado:  max_q M_q/M_{2q} < 2  =>  la escalera da POLINOMIAL")
    print()
    hosts = []
    for n in (14, 18, 22, 26):
        if n > NMAX:
            break
        hosts += [(f"gnp", n, gnp(n)), (f"aks", n, aks(n)), (f"umbral", n, umbral(n))]

    peor_por_n = {}
    print(f"{'host':>8} {'n':>4} {'D':>3} | " + " ".join(f"{'M_'+str(2**k):>6}" for k in range(1, 6))
          + f" {'F':>4} | {'cocientes M_q/M_2q':>28} {'peor':>6}")
    print("-" * 100)
    for nb, n, A in hosts:
        D = int(A.sum(axis=1).max())
        qs = [2 ** k for k in range(1, 6)]
        Ms = []
        for q in qs:
            m, ok = M_q(A, q)
            Ms.append(m if ok else -m)
        F = F_exacto(A)
        # (L-1) verdad
        assert Ms[0] >= math.ceil(n / 2), f"(L-1) FALLA: M_2 = {Ms[0]} < ceil({n}/2)"
        coc = []
        for a, b in zip(Ms, Ms[1:]):
            coc.append(abs(a) / abs(b) if b else float('inf'))
        peor = max(coc) if coc else float('nan')
        peor_por_n.setdefault(n, []).append((nb, peor))
        print(f"{nb:>8} {n:>4} {D:>3} | " + " ".join(f"{m:>6}" for m in Ms)
              + f" {F:>4} | " + " ".join(f"{c:>5.2f}" for c in coc) + f" {peor:>6.2f}", flush=True)

    print()
    print("[L-1] VERDAD (Gallai, M_2 >= ceil(n/2)): OK en todos (si no, habria abortado)")
    print("[L-3]+[L-4] EL DISCRIMINANTE, estratificado por n:")
    global_peor = 0.0
    for n in sorted(peor_por_n):
        p = max(x for _, x in peor_por_n[n])
        global_peor = max(global_peor, p)
        quien = max(peor_por_n[n], key=lambda t: t[1])[0]
        print(f"      n = {n:>3}:  peor cociente = {p:.2f}   (en `{quien}`)")
    print()
    if global_peor < 2.0:
        print(f"      ==> PEOR COCIENTE GLOBAL = {global_peor:.2f} < 2")
        print("          En los hosts medidos la escalera da POLINOMIAL. El enunciado que")
        print("          hace falta es exactamente «mejor que el palomar trivial».")
    else:
        print(f"      ==> PEOR COCIENTE GLOBAL = {global_peor:.2f} >= 2: hay un paso que rompe.")
    print()
    print("⚠ (L-5) ALCANCE: n <= 26, exacto. NO es una asintotica -- es el primer punto de")
    print("   una escalera que el repo nunca habia medido.")


if __name__ == "__main__":
    main()
