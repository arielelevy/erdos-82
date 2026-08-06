"""F exacto certificado con Gurobi y restricciones INDICADORAS, en vez de big-M.

Por que cambiar. Nuestra formulacion en HiGHS usa big-M:

    s - d <= n (1 - x_v)        s = suma de x_u sobre los vecinos de v
    d - s <= n (1 - x_v)

Con x_v = 0.5 esas restricciones casi no restringen, o sea que la relajacion lineal es muy floja y
el arbol de branch-and-bound explota. Eso es exactamente lo que agoto la RAM en m=48
(MemoryError: bad allocation en HiGHS con presupuesto de 4 h). Gurobi soporta indicadoras nativas,

    x_v = 1  ==>  s == d

que no son un solver mas rapido sino una FORMULACION distinta, con relajacion mucho mas fuerte y,
sobre todo, sin inflar el arbol. HiGHS no las tiene, por eso hay que usar gurobipy nativo y no pulp.

Bonus: construimos miles de modelos chicos y el overhead de pulp (armar texto y parsearlo) pesa mas
que el solve. Aca el modelo se arma UNA vez por (grafo, grado) y solo se mueve el lado derecho de la
restriccion de cardinalidad para cambiar k.

Licencia: la que viene con `pip install gurobipy` permite 2000 variables y 2000 restricciones.
Nuestro modelo mas grande, a m=300, usa 300 binarias y ~601 restricciones. Entra con margen.

DIRECCION DEL SOLVER, sin cambios respecto de exact_F_fast:
  * testigo devuelto -> se VERIFICA a mano (tamano y regularidad): cota inferior valida;
  * INFEASIBLE       -> queda PROBADO F_d < k, que es lo que necesita una minimizacion;
  * corte por tiempo -> indeciso, y el llamador debe descartar el candidato.
Nunca se lee un timeout como "no existe".
"""
import time

import gurobipy as gp
from gurobipy import GRB

_ENV = None


def _env():
    """Un unico entorno silencioso, reutilizado: crear uno por modelo es caro."""
    global _ENV
    if _ENV is None:
        _ENV = gp.Env(empty=True)
        _ENV.setParam("OutputFlag", 0)
        _ENV.start()
    return _ENV


def _modelo_por_grado(adj, n, d, threads=1):
    """Modelo con indicadoras para el grado d. Devuelve (modelo, x, restriccion de cardinalidad)."""
    m = gp.Model(env=_env())
    m.Params.Threads = threads
    x = m.addVars(n, vtype=GRB.BINARY, name="x")
    for v in range(n):
        nbrs = [u for u in range(n) if adj[v] >> u & 1]
        if len(nbrs) < d:
            m.addConstr(x[v] == 0)
            continue
        # x_v = 1  ==>  (numero de vecinos elegidos) == d.  Sin big-M.
        m.addGenConstrIndicator(x[v], True, gp.quicksum(x[u] for u in nbrs) == d)
    card = m.addConstr(gp.quicksum(x[v] for v in range(n)) >= 0)
    m.setObjective(gp.quicksum(x[v] for v in range(n)), GRB.MAXIMIZE)
    m.update()
    return m, x, card


def _verificar(adj, n, S, d):
    """Nunca se confia en el solver: se chequea tamano y regularidad a mano."""
    if not S:
        return False
    mask = 0
    for v in S:
        mask |= 1 << v
    return all((adj[v] & mask).bit_count() == d for v in S)


def at_least(adj, n, d, k, time_limit=60.0, modelo=None):
    """('testigo', S) | ('infactible', None) | ('indeciso', None) para el grado d y el umbral k."""
    degs = [adj[v].bit_count() for v in range(n)]
    if d >= n or k > n or sum(1 for g in degs if g >= d) < k:
        return "infactible", None          # razon combinatoria, sin solver
    if modelo is None:
        m, x, card = _modelo_por_grado(adj, n, d)
    else:
        m, x, card = modelo
    card.RHS = k
    m.Params.TimeLimit = time_limit
    m.optimize()
    S = None
    if m.SolCount > 0:
        S = [v for v in range(n) if x[v].X > 0.5]
        if len(S) >= k and _verificar(adj, n, S, d):
            return "testigo", S
    if m.Status == GRB.INFEASIBLE:
        return "infactible", None
    return "indeciso", None


def certified_F(adj, n, rng=None, time_limit=60.0, presupuesto=None, lb0=1):
    """(F, certificado, grado). certificado=True solo si todo grado cerro por infactibilidad.

    F es siempre cota inferior valida y verificada; con certificado=True es el valor exacto.
    """
    t0 = time.time()
    dmax = max(adj[v].bit_count() for v in range(n))
    modelos = {}
    lb, dbest = max(1, lb0), 0
    while True:
        k = lb + 1
        mejora = False
        indeciso = False
        # los regulares grandes viven en grados chicos-medios; ese orden hace que las mejoras
        # aparezcan temprano y los k siguientes arranquen mas alto
        for d in sorted(range(dmax + 1), key=lambda d: abs(d - dmax / 3)):
            if presupuesto is not None and time.time() - t0 > presupuesto:
                return lb, False, dbest
            if d not in modelos:
                modelos[d] = _modelo_por_grado(adj, n, d)
            r, S = at_least(adj, n, d, k, time_limit, modelos[d])
            if r == "testigo":
                lb, dbest, mejora = len(S), d, True
                break
            if r == "indeciso":
                indeciso = True
        if mejora:
            continue
        return lb, (not indeciso), dbest


def exists_regular_at_least(adj, n, k, time_limit=30.0, rng=None):
    """True / False / None. False exige infactibilidad certificada en TODOS los grados."""
    dmax = max(adj[v].bit_count() for v in range(n))
    indeciso = False
    for d in sorted(range(dmax + 1), key=lambda d: abs(d - dmax / 3)):
        r, S = at_least(adj, n, d, k, time_limit)
        if r == "testigo":
            return True
        if r == "indeciso":
            indeciso = True
    return None if indeciso else False
