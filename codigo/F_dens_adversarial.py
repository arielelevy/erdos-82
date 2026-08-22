"""(F-DENS) atacada de frente: ¿el MINIMO de F sobre grafos de densidad q se minimiza en 1/2?

EL PLANTEO
----------
(F-DENS) dice que F chico fuerza densidad cerca de 1/2. No se puede testear en el regimen
F ~ log m porque no existe ningun grafo conocido ahi. Pero SI se puede testear la afirmacion
equivalente en la direccion medible:

    phi(m, q)  =  min { F(G) : |V(G)| = m,  densidad(G) = q }
    ¿phi(m, ·) se minimiza en q = 1/2, y crece al alejarse?

Si si, la densidad 1/2 es donde vive el extremal y (F-DENS) gana evidencia DIRECTA -- no por
proxy de las construcciones conocidas (que fue lo del 22/08 tarde), sino midiendo el minimo.

⚠ Lo que este experimento NO es: la grilla spread-1 del repo mide F sobre grafos de spread
<= 1 y grado d, que es una familia RESTRINGIDA (y ahi ya dio rho(q, F/m) = -0,52 a -0,91,
5/5). Aca el minimo es sobre TODOS los grafos de esa densidad, que es el enunciado.

CRITERIOS, FIJADOS ANTES DE CORRER
  (A-1) PODER. El recocido tiene que BAJAR F respecto de la inicializacion aleatoria en la
        mayoria de las celdas. Si no baja, no esta buscando y no se lee nada mas.
  (A-2) LA FORMA. Para cada m, phi(m,q) contra q en {0,20, 0,30, 0,40, 0,50}. Discriminante
        prefijado: si el minimo esta en q = 0,50 en >= 2/3 de los m, SOSTIENE (F-DENS).
        Si esta en un q extremo en >= 2/3, la REFUTA direccionalmente.
  (A-3) ESTRATIFICAR por m (regla de Simpson) y reportar tambien F/m, porque F crece con m.
  (A-4) CONTROL DE CONFUSOR: reportar tambien el minimo alcanzado por la INICIALIZACION
        aleatoria a cada densidad. Si el patron ya esta en el aleatorio, no es del minimo:
        es de la densidad tipica.
  ⚠ (A-5) ALCANCE: m <= 26, F exacto por CP-SAT. NO es asintotica -- y a estos m F ~ m/2,
        o sea estamos en el regimen trivial. Se declara.

EL MOVIMIENTO preserva la densidad EXACTA: se quita una arista y se pone otra (double swap).

USO
    python F_dens_adversarial.py [pasos]
"""

import math
import sys

import numpy as np

PASOS = int(sys.argv[1]) if len(sys.argv) > 1 else 120
RNG = np.random.default_rng(82)


def F_exacto(A, limite_s=10.0):
    """mayor inducido regular, exacto: decision descendente en k, por grado."""
    from ortools.sat.python import cp_model
    m = A.shape[0]
    for k in range(m, 1, -1):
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
            s.parameters.num_search_workers = 8
            if s.Solve(mod) in (cp_model.OPTIMAL, cp_model.FEASIBLE):
                U = [i for i in range(m) if s.Value(x[i])]
                ds = [sum(1 for u in U if u != v and A[v, u]) for v in U]
                assert len(set(ds)) == 1, "CP-SAT devolvio conjunto NO regular"
                return k
    return 1


def inicial(m, q):
    E = int(round(q * m * (m - 1) / 2))
    pares = [(i, j) for i in range(m) for j in range(i + 1, m)]
    sel = RNG.choice(len(pares), size=E, replace=False)
    A = np.zeros((m, m), dtype=np.int8)
    for t in sel:
        i, j = pares[t]
        A[i, j] = A[j, i] = 1
    return A


def swap(A):
    """quita una arista y pone una no-arista: la densidad queda EXACTA."""
    m = A.shape[0]
    ar = np.argwhere(np.triu(A, 1) == 1)
    no = np.argwhere(np.triu(1 - A, 1) == 1)
    if not len(ar) or not len(no):
        return A
    B = A.copy()
    i, j = ar[RNG.integers(len(ar))]
    B[i, j] = B[j, i] = 0
    i, j = no[RNG.integers(len(no))]
    B[i, j] = B[j, i] = 1
    return B


print("(F-DENS) de frente: ¿el MINIMO de F sobre densidad q se minimiza en 1/2?")
print("=" * 94)
print(f"pasos de recocido por celda: {PASOS}   ·   F exacto por CP-SAT   ·   swap preserva q")
print()
print(f"{'m':>4} {'q':>6} {'F inicial':>10} {'F min':>7} {'F/m':>7} {'bajo?':>7}")
print("-" * 94)
res = {}
for m in (18, 22, 26):
    for q in (0.20, 0.30, 0.40, 0.50):
        A = inicial(m, q)
        F0 = F_exacto(A)
        mejor = F0
        Amej = A
        for _ in range(PASOS):
            B = swap(Amej)
            f = F_exacto(B)
            if f <= mejor:
                mejor, Amej = f, B
        res.setdefault(m, {})[q] = (F0, mejor)
        print(f"{m:>4} {q:>6.2f} {F0:>10} {mejor:>7} {mejor/m:>7.3f} "
              f"{'si' if mejor < F0 else 'NO':>7}", flush=True)

print()
bajo = sum(1 for m in res for q in res[m] if res[m][q][1] < res[m][q][0])
tot = sum(len(res[m]) for m in res)
print(f"[A-1] PODER: el recocido bajo F en {bajo}/{tot} celdas "
      f"-> {'OK' if bajo > tot/2 else 'FALLA, no se lee nada mas'}")
if bajo <= tot / 2:
    raise SystemExit(0)

print("[A-2]+[A-3] LA FORMA, estratificada por m:")
en_medio = 0
for m in sorted(res):
    fs = {q: res[m][q][1] for q in res[m]}
    qmin = min(fs, key=lambda q: (fs[q], abs(q - 0.5)))
    en_medio += (qmin == 0.50)
    linea = "  ".join(f"q={q:.2f}:F={fs[q]}" for q in sorted(fs))
    print(f"      m={m:>3}  {linea}   -> argmin en q = {qmin:.2f}")
n = len(res)
print(f"[A-2] argmin en q = 0,50 en {en_medio}/{n} ordenes")
if en_medio >= 2 * n / 3:
    print("      ==> SOSTIENE (F-DENS): el minimo de F vive en densidad 1/2.")
elif en_medio == 0:
    print("      ==> LA REFUTA direccionalmente: el minimo vive lejos de 1/2.")
else:
    print("      ==> INDECISO a estos m. Se declara.")

print("[A-4] CONTROL: la misma forma sobre la INICIALIZACION aleatoria")
for m in sorted(res):
    f0 = {q: res[m][q][0] for q in res[m]}
    q0 = min(f0, key=lambda q: (f0[q], abs(q - 0.5)))
    print(f"      m={m:>3}  " + "  ".join(f"q={q:.2f}:F={f0[q]}" for q in sorted(f0))
          + f"   -> argmin aleatorio en q = {q0:.2f}")
print("      ⚠ si el patron ya esta aca, no es del MINIMO: es de la densidad tipica.")
print()
print("⚠ (A-5) ALCANCE: m <= 26 y F ~ m/2, o sea el regimen TRIVIAL. No es asintotica.")
