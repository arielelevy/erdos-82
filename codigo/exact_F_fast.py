"""F exacto y CERTIFICADO por factibilidad con umbral, mucho mas barato que maximizar.

Idea. En vez de resolver, por cada grado d, el problema de optimizacion "maximizar |S| con S
inducido d-regular" (caro: el solver tiene que cerrar el gap de optimalidad), se resuelve la
pregunta de decision "existe un inducido d-regular de tamano >= k?" agregando la restriccion
sum x >= k. Las dos direcciones son utiles y ninguna requiere confiar en el solver:

  * status Optimal con testigo  -> se VERIFICA el testigo aca: cota inferior F >= |S|;
  * status Infeasible           -> queda PROBADO F_d < k, que es la direccion que necesita
                                   cualquier minimizacion de F;
  * corte por tiempo            -> indeciso, se propaga como no certificado.

F(G) = max_d F_d, asi que escalando k hasta que TODO d resulte Infeasible se obtiene F exacto
con certificado, sin pedirle optimalidad a ningun ILP. Es el mismo truco que dio el 65x en el
rechazo de candidatos, usado ahora tambien para el valor.

Advertencia de direccion (el fallo que produjo min_M4 = 0 en n=28): un timeout NUNCA puede
leerse como "no existe". Si algun d queda indeciso, certificado=False y el llamador debe
descartar el candidato en una minimizacion.
"""
import time

import pulp


def greedy_regular(adj, n, d, rng, tries=8):
    """Mayor inducido d-regular por peeling greedy. Cota inferior verificada."""
    best = 0
    cand0 = [v for v in range(n) if adj[v].bit_count() >= d]
    if len(cand0) <= best:
        return 0
    for _ in range(tries):
        S = list(cand0)
        rng.shuffle(S)
        S = set(S)
        for _ in range(n + 2):
            mask = 0
            for v in S:
                mask |= 1 << v
            peor, peor_v = 0, None
            for v in S:
                e = abs((adj[v] & mask).bit_count() - d)
                if e > peor:
                    peor, peor_v = e, v
            if peor_v is None:
                break
            S.discard(peor_v)
            if not S:
                break
        if S:
            mask = 0
            for v in S:
                mask |= 1 << v
            if all((adj[v] & mask).bit_count() == d for v in S):
                best = max(best, len(S))
    return best


def greedy_F(adj, n, rng, dmax=None):
    hi = dmax if dmax is not None else max(adj[v].bit_count() for v in range(n))
    best, best_d = 1, 0
    for d in range(hi + 1):
        g = greedy_regular(adj, n, d, rng)
        if g > best:
            best, best_d = g, d
    return best, best_d


def _at_least(adj, n, d, k, time_limit):
    """('testigo', tamano) | 'infactible' | 'indeciso' para el grado d y el umbral k."""
    nbrs = [[u for u in range(n) if adj[v] >> u & 1] for v in range(n)]
    degs = [len(x) for x in nbrs]
    if d >= n or sum(1 for g in degs if g >= d) < k or k > n:
        return "infactible", 0          # razon combinatoria, no hace falta solver
    prob = pulp.LpProblem(f"atl_d{d}_k{k}", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x{v}", cat="Binary") for v in range(n)]
    prob += pulp.lpSum(x)
    for v in range(n):
        s = pulp.lpSum(x[u] for u in nbrs[v])
        prob += s - d <= n * (1 - x[v])
        prob += d - s <= n * (1 - x[v])
        if degs[v] < d:
            prob += x[v] == 0
    prob += pulp.lpSum(x) >= k
    st = pulp.LpStatus[prob.solve(pulp.HiGHS(msg=False, timeLimit=time_limit))]
    mask = 0
    for v in range(n):
        val = x[v].value()
        if val is not None and round(val) == 1:
            mask |= 1 << v
    S = [v for v in range(n) if mask >> v & 1]
    if len(S) >= k and len({(adj[v] & mask).bit_count() for v in S}) == 1 \
            and (adj[S[0]] & mask).bit_count() == d:
        return "testigo", len(S)
    if st == "Infeasible":
        return "infactible", 0
    return "indeciso", 0


def certified_F(adj, n, rng, time_limit=20.0, presupuesto=None, lb0=None):
    """(F, certificado, grado). certificado=True solo si todo grado cerro por infactibilidad.

    F devuelto es siempre una cota inferior valida y verificada. Con certificado=True es el
    valor exacto: para k = F+1 se probo infactibilidad en TODOS los grados.
    """
    t0 = time.time()
    dmax = max(adj[v].bit_count() for v in range(n))
    if lb0 is None:
        lb, dbest = greedy_F(adj, n, rng, dmax)
    else:
        lb, dbest = lb0, 0
    while True:
        k = lb + 1
        mejora = False
        indeciso = False
        # los inducidos regulares grandes viven en grados chicos-medios; ese orden hace que
        # las mejoras aparezcan temprano y los k siguientes ya arranquen mas alto
        for d in sorted(range(dmax + 1), key=lambda d: abs(d - dmax / 3)):
            if presupuesto is not None and time.time() - t0 > presupuesto:
                return lb, False, dbest
            r, val = _at_least(adj, n, d, k, time_limit)
            if r == "testigo":
                lb, dbest, mejora = val, d, True
                break
            if r == "indeciso":
                indeciso = True
        if mejora:
            continue
        return lb, (not indeciso), dbest


def exists_regular_at_least(adj, n, k, time_limit=10.0, rng=None):
    """True / False / None: hay un inducido regular de tamano >= k?

    True es la direccion barata y alcanza para RECHAZAR un candidato en una minimizacion.
    False exige infactibilidad certificada en todos los grados. None = indeciso.
    """
    dmax = max(adj[v].bit_count() for v in range(n))
    if rng is not None:
        for d in range(dmax + 1):
            if greedy_regular(adj, n, d, rng, tries=3) >= k:
                return True
    indeciso = False
    for d in sorted(range(dmax + 1), key=lambda d: abs(d - dmax / 3)):
        r, _ = _at_least(adj, n, d, k, time_limit)
        if r == "testigo":
            return True
        if r == "indeciso":
            indeciso = True
    return None if indeciso else False
