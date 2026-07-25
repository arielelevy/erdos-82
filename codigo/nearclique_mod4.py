"""
nearclique_mod4.py — Gallai mod 4 en CASI-CLIQUES (el tipo de cluster del Lema 2.5 de FK).

Pregunta: ¿todo casi-clique tiene un subconjunto de tamano Omega(s) con todos los grados
≡ 0 (mod 4)?  Si si, el hueco de la rama |L| chico es de DEMOSTRACION; si no, la rama esta
rota y MD queda en duda.

CUATRO SESGOS QUE HUBO QUE ELIMINAR (cada version del test revelo el de la anterior):
 1. Complemento REGULAR: llenar el complemento hasta un tope uniforme lo deja casi regular,
    con lo cual el grafo queda casi regular y mod 4 es trivial (una instancia dio 1.000).
    -> los C-grados deben VARIAR.
 2. CLIQUE ESCONDIDO: con C-grados uniformes en [0,cap], una fraccion 1/cap de vertices tiene
    C-grado 0; esos forman un clique en G, y un clique de orden k ≡ 1 (mod 4) resuelve mod 4
    gratis. -> los C-grados deben ser >= 1.
 3. CAP FIJO: con cap constante, al crecer s el complemento queda mas disperso que el regimen
    de FK (donde Delta_C ≈ 0.15 s CRECE con s), y los cliques se vuelven grandes.
    -> cap debe ESCALAR: cap = 0.15 s.
 4. PISO INVALIDO: devolver 0 cuando el ILP no verifica nada confunde fallo del solver con
    decaimiento real. -> usar piso valido (conjunto independiente, y la cota del clique).

Esta version incorpora las cuatro correcciones. Conclusion al correrla: a los tamanos que el
ILP alcanza (s <= 56) el resultado esta DOMINADO por el termino del clique (|U| ≈ omega), asi
que el test NO decide la pregunta en el regimen relevante. Para eso hace falta Gurobi.
"""
import numpy as np
import pulp


def near_clique(s, comp_frac, rng):
    """
    Casi-clique fiel a FK: complemento con grados VARIADOS en [1, cap], cap = comp_frac*s.
    Sin vertices de C-grado 0 (evita el clique escondido) y con cap escalando con s.
    """
    cap = max(2, int(round(comp_frac * s)))
    targets = rng.integers(1, cap + 1, size=s)
    G = np.ones((s, s), dtype=int)
    np.fill_diagonal(G, 0)
    cd = np.zeros(s, dtype=int)
    idx = [(i, j) for i in range(s) for j in range(i + 1, s)]
    rng.shuffle(idx)
    for i, j in idx:                       # garantizar C-grado >= 1
        if cd[i] == 0 and cd[j] == 0 and G[i, j]:
            G[i, j] = G[j, i] = 0
            cd[i] += 1
            cd[j] += 1
    for v in range(s):
        if cd[v] == 0:
            for u in range(s):
                if u != v and G[v, u] and cd[u] < cap:
                    G[v, u] = G[u, v] = 0
                    cd[v] += 1
                    cd[u] += 1
                    break
    for i, j in idx:                       # completar hasta los targets
        if G[i, j] and cd[i] < targets[i] and cd[j] < targets[j]:
            G[i, j] = G[j, i] = 0
            cd[i] += 1
            cd[j] += 1
    return G, cap


def omega_greedy(G, tries=300, rng=None):
    rng = rng or np.random.default_rng(0)
    s = G.shape[0]
    best = 1
    for _ in range(tries):
        cl = []
        for v in rng.permutation(s):
            if all(G[v, u] for u in cl):
                cl.append(v)
        best = max(best, len(cl))
    return best


def clique_mod4_floor(G, rng):
    """Piso valido: un clique de orden k tiene grados k-1, asi que k ≡ 1 (mod 4) es 4-modular."""
    w = omega_greedy(G, rng=rng)
    return max(0, w - ((w - 1) % 4))


def gallai_mod4(G, tlim, floor):
    """Mayor U con todos los grados ≡ 0 (mod 4). Verificado; nunca por debajo del piso."""
    n = G.shape[0]
    best = floor
    prob = pulp.LpProblem("g4", pulp.LpMaximize)
    x = [pulp.LpVariable("x%d" % v, cat="Binary") for v in range(n)]
    k = [pulp.LpVariable("k%d" % v, lowBound=0, upBound=n // 4 + 1, cat="Integer")
         for v in range(n)]
    prob += pulp.lpSum(x)
    for v in range(n):
        deg = pulp.lpSum(x[u] for u in range(n) if G[v, u])
        prob += deg - 4 * k[v] <= n * (1 - x[v])
        prob += 4 * k[v] - deg <= n * (1 - x[v])
    prob.solve(pulp.PULP_CBC_CMD(msg=0, timeLimit=tlim))
    try:
        U = [v for v in range(n) if (x[v].value() or 0) > 0.5]
    except Exception:
        return best
    if U and np.all(G[np.ix_(U, U)].sum(1) % 4 == 0):
        best = max(best, len(U))
    return best


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("Gallai mod 4 en casi-cliques fieles a FK (C-grados en [1, 0.15s], cap escala con s)")
    print("Columna clave: |U| vs el piso del clique. Si |U| ≈ piso, el ILP no halla nada")
    print("mejor que un clique y el test no decide la pregunta.")
    print()
    print("%5s %5s %12s | %6s %10s | %6s %8s | %s" %
          ("s", "cap", "C-grados", "omega", "piso cliq", "|U|", "|U|/s", "veredicto"))
    print("-" * 80)
    for s in [20, 32, 44, 56]:
        G, cap = near_clique(s, 0.15, rng)
        C = (1 - G - np.eye(s, dtype=int)).astype(int)
        cd = C.sum(1)
        w = omega_greedy(G, rng=rng)
        floor = clique_mod4_floor(G, rng)
        u = gallai_mod4(G, 90.0, floor)
        verdict = "supera al clique" if u > floor + 1 else "≈ solo el clique"
        print("%5d %5d %12s | %6d %10d | %6d %8.3f | %s" %
              (s, cap, "%d..%d" % (int(cd.min()), int(cd.max())), w, floor, u, u / s, verdict),
              flush=True)
