"""
gallai_mod4_truth.py — ¿ES CIERTO Gallai mod 4?

Todo lo medido hasta ahora fue M_4 (CUALQUIER residuo), y M_4 >= alpha(G) siempre, porque un
conjunto independiente tiene todos los grados 0. Con n moderado alpha es grande, asi que las
mediciones de M_4 pueden estar DOMINADAS por el conjunto independiente y no decir nada sobre la
estructura que el argumento realmente necesita.

Este test separa las dos cosas. Mide, EXACTO por ILP (HiGHS):

  M4_0(G) = mayor U inducido con TODOS los grados ≡ 0 (mod 4)   <- el enunciado de Gallai mod 4
  M_4(G)  = mayor U inducido con todos los grados ≡ mismo c     <- lo que pide MD
  alpha(G), omega(G)                                            <- los pisos triviales

La pregunta decisiva NO es si M4_0/n es grande (podria ser solo alpha), sino:

        ¿es M4_0 GENUINAMENTE mayor que max(alpha, piso del clique)?

Mod 2 la respuesta es un si rotundo: Gallai da n/2, y alpha en un grafo de Ramsey es log n.
Ese abismo entre n/2 y alpha es lo que hace util el teorema. Si mod 4 el optimo colapsa a
~max(alpha, clique), entonces mod 4 es cualitativamente distinto de mod 2 y la ruta L1 muere.
Si se mantiene muy por encima, la pelea por la prueba vale.

Familias (las que importan: poca simetria, alpha chico):
  - aleatorio G(n,1/2)          : el caso pseudoaleatorio
  - Paley                        : pseudoaleatorio explicito, tipo Ramsey
  - testigos extremales del repo : los grafos con F minimo que ya tenemos
  - casi-clique                  : la familia de la rama abierta

Guardado incremental. Todo conjunto devuelto se VERIFICA antes de contarse.
"""
import json
import io
import time
import numpy as np
import pulp

OUT = "resultados_funsearch/gallai_mod4_truth.json"
TLIM = None


# ---------------------------------------------------------------- familias

def g_random(n, seed):
    rng = np.random.default_rng(seed)
    up = (rng.random((n, n)) < 0.5).astype(int)
    up = np.triu(up, 1)
    return up + up.T


def g_paley(q):
    """Paley: i~j si i-j es residuo cuadratico mod q. Requiere q primo ≡ 1 (mod 4)."""
    qr = set((x * x) % q for x in range(1, q))
    G = np.zeros((q, q), dtype=int)
    for i in range(q):
        for j in range(i + 1, q):
            if (i - j) % q in qr:
                G[i, j] = G[j, i] = 1
    return G


def g_near_clique(s, seed, comp_frac=0.15):
    """Casi-clique con C-grados variados en [1, comp_frac*s] (la familia de la rama abierta)."""
    rng = np.random.default_rng(seed)
    cap = max(2, int(round(comp_frac * s)))
    targets = rng.integers(1, cap + 1, size=s)
    G = np.ones((s, s), dtype=int)
    np.fill_diagonal(G, 0)
    cd = np.zeros(s, dtype=int)
    idx = [(i, j) for i in range(s) for j in range(i + 1, s)]
    rng.shuffle(idx)
    for i, j in idx:                                   # nadie con C-grado 0
        if cd[i] == 0 and cd[j] == 0 and G[i, j]:
            G[i, j] = G[j, i] = 0
            cd[i] += 1
            cd[j] += 1
    for i, j in idx:
        if G[i, j] and cd[i] < targets[i] and cd[j] < targets[j]:
            G[i, j] = G[j, i] = 0
            cd[i] += 1
            cd[j] += 1
    return G


def g_extremal(n):
    for p in ["resultados_funsearch/certify_n%d.json" % n,
              "resultados_funsearch/frontier_n%d.json" % n,
              "resultados_funsearch/polished_n%d.json" % n]:
        try:
            d = json.load(io.open(p, encoding="utf-8"))
            up = np.array(d["best_graph_upper"], dtype=int)
            return up + up.T
        except Exception:
            continue
    return None


# ---------------------------------------------------------------- pisos y exactos

def alpha_greedy(G, tries=400, rng=None):
    rng = rng or np.random.default_rng(1)
    n = G.shape[0]
    best = 1
    for _ in range(tries):
        S = []
        for v in rng.permutation(n):
            if not any(G[v, u] for u in S):
                S.append(v)
        best = max(best, len(S))
    return best


def omega_greedy(G, tries=400, rng=None):
    rng = rng or np.random.default_rng(2)
    n = G.shape[0]
    best = 1
    for _ in range(tries):
        cl = []
        for v in rng.permutation(n):
            if all(G[v, u] for u in cl):
                cl.append(v)
        best = max(best, len(cl))
    return best


def solve_mod4(G, residue, time_limit=None, floor=0, require_optimal=True):
    """
    Mayor U con todos los grados internos ≡ residue (mod 4), por ILP exacto (HiGHS).
    residue=None => cualquier residuo comun (se prueban los 4 y se toma el mejor).
    Devuelve (tamano verificado, cerro_a_optimo).
    El conjunto se VERIFICA siempre; nunca se devuelve por debajo del piso.
    """
    n = G.shape[0]
    residues = range(4) if residue is None else [residue]
    best = floor
    opt = True
    for c in residues:
        prob = pulp.LpProblem("m4", pulp.LpMaximize)
        x = [pulp.LpVariable("x%d" % v, cat="Binary") for v in range(n)]
        k = [pulp.LpVariable("k%d" % v, lowBound=0, upBound=n // 4 + 1, cat="Integer")
             for v in range(n)]
        prob += pulp.lpSum(x)
        for v in range(n):
            deg = pulp.lpSum(x[u] for u in range(n) if G[v, u])
            prob += deg - 4 * k[v] - c <= n * (1 - x[v])
            prob += c + 4 * k[v] - deg <= n * (1 - x[v])
        slv = pulp.HiGHS(msg=False) if time_limit is None else pulp.HiGHS(
            msg=False, timeLimit=time_limit)
        prob.solve(slv)
        closed = prob.sol_status in (pulp.LpSolutionOptimal, pulp.LpSolutionInfeasible)
        if not closed:
            opt = False
            if require_optimal:
                raise RuntimeError(
                    "HiGHS no cerro residuo %d: status=%s, solution=%s" %
                    (c, pulp.LpStatus[prob.status], pulp.LpSolution[prob.sol_status]))
        try:
            U = [v for v in range(n) if (x[v].value() or 0) > 0.5]
        except Exception:
            opt = False
            continue
        if len(U) > best:
            degs = G[np.ix_(U, U)].sum(1)
            if len(set((degs % 4).tolist())) == 1 and degs[0] % 4 == c:   # verificacion
                best = len(U)
    return best, opt


# ---------------------------------------------------------------- main

def clique_floor_mod4(w, residue):
    """Un clique de orden k tiene todos los grados k-1. Piso valido para el residuo pedido."""
    if residue is None:
        return w
    k = residue + 1
    while k + 4 <= w:
        k += 4
    return k if k <= w else 0


if __name__ == "__main__":
    from joblock import single_instance
    single_instance(__file__)
    cases = []
    for n in [30, 40, 50, 60]:
        cases.append(("aleatorio n=%d" % n, g_random(n, 11 + n)))
    for q in [29, 37, 53, 61]:
        cases.append(("Paley q=%d" % q, g_paley(q)))
    for n in [22, 23, 24, 26]:
        G = g_extremal(n)
        if G is not None:
            cases.append(("extremal n=%d" % n, G))
    for s in [40, 56, 70]:
        cases.append(("casi-clique s=%d" % s, g_near_clique(s, 3 + s)))

    print("¿ES CIERTO GALLAI MOD 4? M4_0 exacto (HiGHS, sin limite)", flush=True)
    print()
    print("Pregunta: ¿es M4_0 genuinamente > max(alpha, piso clique)?", flush=True)
    print("Mod 2 el abismo es enorme (n/2 vs alpha). Si mod 4 colapsa al piso, L1 muere.", flush=True)
    print()
    print("%-18s %4s | %5s %5s %8s | %6s %7s %6s | %7s %7s | %s" %
          ("familia", "n", "alpha", "omega", "piso", "M4_0", "M4_0/n", "opt?",
           "M_4", "M_4/n", "veredicto"), flush=True)
    print("-" * 116, flush=True)
    rows = []
    t0 = time.time()
    for name, G in cases:
        n = G.shape[0]
        a = alpha_greedy(G)
        w = omega_greedy(G)
        floor0 = max(a, clique_floor_mod4(w, 0))          # piso valido para residuo 0
        floorA = max(a, clique_floor_mod4(w, None))       # piso valido para cualquier residuo
        m40, opt0 = solve_mod4(G, 0, TLIM, floor0)
        m4a, _ = solve_mod4(G, None, TLIM, floorA)
        # el veredicto que importa: ¿supera al piso trivial?
        if m40 > floor0:
            verd = "SUPERA piso (+%d)" % (m40 - floor0)
        else:
            verd = "= piso trivial"
        print("%-18s %4d | %5d %5d %8d | %6d %7.3f %6s | %7d %7.3f | %s" %
              (name, n, a, w, floor0, m40, m40 / n, str(opt0), m4a, m4a / n, verd), flush=True)
        rows.append({"familia": name, "n": n, "alpha": int(a), "omega": int(w),
                     "piso_res0": int(floor0), "M4_0": int(m40), "ratio_M4_0": m40 / n,
                     "cerro_optimo": bool(opt0), "M_4_any": int(m4a), "ratio_M_4": m4a / n,
                     "supera_piso": bool(m40 > floor0), "min": round((time.time() - t0) / 60, 1)})
        json.dump(rows, open(OUT, "w"), indent=2)

    print(flush=True)
    print("=== VEREDICTO ===", flush=True)
    sup = [r for r in rows if r["supera_piso"]]
    print("  supera el piso trivial en %d/%d casos" % (len(sup), len(rows)), flush=True)
    for r in rows:
        print("    %-18s M4_0/n=%.3f  alpha/n=%.3f  factor sobre alpha: %.1fx" %
              (r["familia"], r["ratio_M4_0"], r["alpha"] / r["n"],
               r["M4_0"] / max(r["alpha"], 1)), flush=True)
    print(flush=True)
    print("Lectura: si M4_0/alpha crece con n, Gallai mod 4 tiene contenido real mas alla del", flush=True)
    print("conjunto independiente, y la ruta L1 vale la pelea. Si M4_0 ~ alpha, mod 4 es otra", flush=True)
    print("cosa que mod 2 y hay que replantear el marco.", flush=True)
    print("total: %.1f min" % ((time.time() - t0) / 60), flush=True)
