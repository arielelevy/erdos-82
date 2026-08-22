"""¿«CONGRUENTES ENTRE SI» es mas facil que «DIVISIBLES»?  La unica rendija que le queda a la
escalera modular.

EL PROBLEMA
-----------
La lectura de literatura (22/08) dio un hecho duro: la pregunta de Caro-Krasikov-Roditty
--¿hay c(q) tal que todo grafo se parte en c(q) clases, cada una induciendo grados DIVISIBLES
por q?-- esta «very much open» para q >= 3. Por palomar, una respuesta afirmativa daria
M_q^{(0)} >= n/c(q).

⟹ el primer peldano de la escalera (2 -> 4) pide M_4 = Omega(n), que es una version de ese
abierto. Malo: no es una idea fresca, es un problema de 30 anos.

LA RENDIJA
----------
Nuestro M_q pide que los grados sean CONGRUENTES ENTRE SI mod q -- o sea uno ELIGE el residuo
comun r. CKR pide r = 0. Formalmente

    M_q  =  max_r  M_q^{(r)}   >=   M_q^{(0)}  =  el objeto de CKR

o sea el nuestro es >=, y tiene q veces mas libertad. Si la brecha es grande, el nuestro
podria ser Omega(n) sin que CKR lo sea, y la escalera vive. Si la brecha es chica, la
escalera hereda el abierto de 30 anos y hay que decirlo.

⚠ Nadie en el repo midio esto, y no encontre literatura sobre la version «congruentes entre
si» (la literatura habla de «divisible by k» y de «congruent to 1 mod k»).

CRITERIOS, FIJADOS ANTES
  (D-1) VERDAD. M_q >= M_q^{(0)} en todo grafo y todo q (es max sobre r contra r = 0).
        Si falla, el modelo esta mal.
  (D-2) LA BRECHA. Medir el cociente M_q / M_q^{(0)} para q = 3,4,5,8 sobre hosts variados.
  (D-3) EL DISCRIMINANTE, prefijado: si la brecha es >= 1,5 en la mayoria de las celdas,
        la version congruente es SUSTANCIALMENTE mas facil y la rendija esta abierta.
        Si la brecha es <= 1,15 en la mayoria, la escalera HEREDA el abierto de CKR y hay
        que decirlo sin vueltas.
  (D-4) ⚠ Y el control que importa: ¿cual es el r que gana? Si siempre gana r = 0, la
        libertad extra es ilusoria. Si gana un r != 0 seguido, hay contenido.
  (D-5) ALCANCE: n <= 20, exacto. NO es asintotica.

USO
    python escalera_congruente_vs_divisible.py
"""

import math

import numpy as np

RNG = np.random.default_rng(82)


def M_q(A, q, residuo=None, limite_s=60.0):
    """mayor |U| con todos los grados de G[U] congruentes mod q.
    residuo=None -> se elige el mejor r (nuestro M_q);  residuo=0 -> el objeto de CKR."""
    from ortools.sat.python import cp_model
    n = A.shape[0]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(n)]
    if residuo is None:
        r = mod.NewIntVar(0, q - 1, "r")
    else:
        r = mod.NewConstant(residuo)
    for v in range(n):
        vec = [x[u] for u in range(n) if u != v and A[v, u]]
        d = mod.NewIntVar(0, n, f"d{v}")
        mod.Add(d == (sum(vec) if vec else 0))
        k = mod.NewIntVar(0, n, f"k{v}")
        mod.Add(d == r + q * k).OnlyEnforceIf(x[v])
    mod.Maximize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = limite_s
    s.parameters.num_search_workers = 8
    s.Solve(mod)
    U = [v for v in range(n) if s.Value(x[v])]
    rr = s.Value(r) if U else None
    if U:
        ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
        assert len({d % q for d in ds}) == 1, "conjunto INVALIDO"
        if residuo is not None:
            assert all(d % q == residuo for d in ds), "residuo INVALIDO"
    return len(U), rr


def gnp(n, p=0.5):
    U = RNG.random((n, n)); A = (U < p).astype(np.int8); A = np.triu(A, 1); return A + A.T


def aks(n):
    p = 0.25 + np.arange(n) / (2.0 * n)
    U = RNG.random((n, n)); A = (U < np.outer(p, p)).astype(np.int8)
    A = np.triu(A, 1); return A + A.T


def umbral(n):
    idx = np.arange(n)
    A = ((idx[:, None] + idx[None, :]) < n).astype(np.int8)
    np.fill_diagonal(A, 0); return A


def estrella_mas(n):
    """estrella con un emparejamiento: grados muy desparejos, el peor caso intuitivo."""
    A = np.zeros((n, n), dtype=np.int8)
    A[0, 1:] = 1; A[1:, 0] = 1
    for i in range(1, n - 1, 2):
        A[i, i + 1] = A[i + 1, i] = 1
    return A


print("¿«CONGRUENTES ENTRE SI» es mas facil que «DIVISIBLES»?")
print("=" * 92)
print(f"{'host':>10} {'n':>4} {'q':>3} | {'M_q (elige r)':>14} {'r*':>3} | "
      f"{'M_q^(0) (CKR)':>14} | {'brecha':>7}")
print("-" * 92)
brechas = []
gana_cero = 0
tot = 0
for nb, f in [("gnp", gnp), ("aks", aks), ("umbral", umbral), ("estrella+", estrella_mas)]:
    for n in (16, 20):
        A = f(n)
        for q in (3, 4, 5, 8):
            a, r = M_q(A, q)
            b, _ = M_q(A, q, residuo=0)
            br = a / b if b else float('inf')
            brechas.append(br)
            tot += 1
            if r == 0:
                gana_cero += 1
            print(f"{nb:>10} {n:>4} {q:>3} | {a:>14} {str(r):>3} | {b:>14} | {br:>7.2f}",
                  flush=True)

print()
gr = sum(1 for b in brechas if b >= 1.5)
ch = sum(1 for b in brechas if b <= 1.15)
print(f"[D-2] brecha: mediana {sorted(brechas)[len(brechas)//2]:.2f}   "
      f"max {max(brechas):.2f}   min {min(brechas):.2f}")
print(f"[D-3] >= 1,50 en {gr}/{tot} celdas   ·   <= 1,15 en {ch}/{tot}")
if gr > tot / 2:
    print("      ==> LA RENDIJA ESTA ABIERTA: elegir el residuo cambia sustancialmente el")
    print("          objeto, asi que la escalera NO hereda automaticamente el abierto de CKR.")
elif ch > tot / 2:
    print("      ==> LA ESCALERA HEREDA EL ABIERTO DE CKR. Elegir el residuo casi no ayuda,")
    print("          asi que el primer peldano es un problema abierto de ~30 anos.")
else:
    print("      ==> INDECISO a estos n. Se declara.")
print(f"[D-4] el maximo se alcanza en r = 0 en {gana_cero}/{tot} celdas"
      f"  ({'la libertad extra es ILUSORIA' if gana_cero > 0.8*tot else 'hay contenido en elegir r'})")
print()
print("⚠ (D-5) n <= 20, exacto. NO es asintotica.")
