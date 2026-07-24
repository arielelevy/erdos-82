"""
modular_fixed.py — compute_Mq CORREGIDO + test del corazón de L1a.

BUG hallado en modular_ladder.compute_Mq: al hacer timeout, PuLP devuelve la relajación LP,
donde k_v es FRACCIONARIO. Con k_v continuo, deg = c + q*k_v se satisface para cualquier
grado ⟹ la relajación acepta todo V ⟹ reporta M_q = n (basura). Explica todos los valores
que violaban monotonía (M4=24>M2=19, etc.).

Arreglo: VERIFICAR que el conjunto devuelto sea realmente q-modular antes de aceptarlo.
"""
import numpy as np
import pulp
from itertools import combinations


def is_q_modular(G, U, q):
    """Verificación honesta: ¿G[U] tiene todos los grados internos ≡ mismo valor mod q?"""
    if len(U) == 0:
        return True
    U = list(U)
    sub = G[np.ix_(U, U)]
    degs = sub.sum(1) % q
    return len(set(degs.tolist())) == 1


def compute_Mq_safe(G, q, time_limit=20.0):
    """M_q(G) con verificación de la solución (descarta basura de relajación LP)."""
    n = G.shape[0]
    M = n
    best = 0
    for c in range(q):
        prob = pulp.LpProblem("Mq", pulp.LpMaximize)
        x = [pulp.LpVariable(f"x_{v}", cat="Binary") for v in range(n)]
        k = [pulp.LpVariable(f"k_{v}", lowBound=0, upBound=n // q + 1, cat="Integer")
             for v in range(n)]
        prob += pulp.lpSum(x)
        for v in range(n):
            deg = pulp.lpSum(x[u] for u in range(n) if G[v, u])
            prob += deg - q * k[v] - c <= M * (1 - x[v])
            prob += c + q * k[v] - deg <= M * (1 - x[v])
        prob.solve(pulp.PULP_CBC_CMD(msg=0, timeLimit=time_limit))
        try:
            U = [v for v in range(n) if (x[v].value() or 0) > 0.5]
        except Exception:
            continue
        # *** LA VERIFICACIÓN QUE FALTABA ***
        if is_q_modular(G, U, q) and len(U) > best:
            best = len(U)
    return best


# ---------------------------------------------------------------------------
# El corazón de L1a: ¿puede un absorbedor W corregir k vértices malos?
# ---------------------------------------------------------------------------
# Conteo: hay 2^|W| subconjuntos R⊆W y 4^k combinaciones de residuos objetivo mod 4.
# Si 2^|W| >> 4^k  (es decir |W| >> 2k), por conteo se ESPERA que exista R con
# |N(v)∩R| ≡ t_v (mod 4) para los k malos. Este es el contenido cuantitativo de la
# condición de no-singularidad de Hensel. Lo testeamos por fuerza bruta.

def absorber_can_fix(G, W, bad, targets):
    """¿Existe R⊆W con |N(v)∩R| ≡ targets[i] (mod 4) para todo bad[i]? (fuerza bruta)"""
    W = list(W)
    nb = len(bad)
    rows = [[1 if G[v, u] else 0 for u in W] for v in bad]
    for mask in range(1 << len(W)):
        ok = True
        for i in range(nb):
            s = 0
            m = mask
            for j, a in enumerate(rows[i]):
                if a and (m >> j) & 1:
                    s += 1
            if s % 4 != targets[i]:
                ok = False
                break
        if ok:
            return True
    return False


def test_absorption(G, k_bad, w_size, trials=30, seed=0):
    """Tasa de éxito: absorbedor de tamaño w_size corrigiendo k_bad malos con targets random."""
    rng = np.random.default_rng(seed)
    n = G.shape[0]
    succ = 0
    done = 0
    for _ in range(trials):
        perm = rng.permutation(n)
        W = perm[:w_size].tolist()
        rest = perm[w_size:].tolist()
        if len(rest) < k_bad:
            continue
        bad = rest[:k_bad]
        targets = [int(t) for t in rng.integers(0, 4, size=k_bad)]
        done += 1
        if absorber_can_fix(G, W, bad, targets):
            succ += 1
    return succ, done


if __name__ == "__main__":
    import json, io, sys
    from erdos82_core import random_graph

    print("=== 1. compute_Mq CORREGIDO (con verificación) ===", flush=True)
    from modular_ladder import compute_Mq as compute_Mq_buggy
    for path, n in [("resultados_funsearch/frontier_n22.json", 22),
                    ("resultados_funsearch/frontier_n24.json", 24)]:
        d = json.load(io.open(path, encoding="utf-8"))
        up = np.array(d["best_graph_upper"], dtype=int); G = up + up.T
        vals = {q: compute_Mq_safe(G, q, time_limit=25.0) for q in [2, 4, 8]}
        mono = vals[2] >= vals[4] >= vals[8]
        print(f"  n={n}: M2={vals[2]} M4={vals[4]} M8={vals[8]} | monotono={mono} | "
              f"2->4={vals[2]/max(vals[4],1):.2f} 4->8={vals[4]/max(vals[8],1):.2f}", flush=True)

    print("\n=== 2. Corazón de L1a: absorbedor vs k malos (conteo |W| vs 2k) ===", flush=True)
    print("   (predicción: éxito cuando |W| >~ 2k, por conteo 2^|W| >> 4^k)", flush=True)
    G = random_graph(24, 0.5, seed=7)
    for k_bad in [1, 2, 3]:
        for w in [4, 6, 8, 10]:
            if w > 20:
                continue
            s, t = test_absorption(G, k_bad, w, trials=25, seed=k_bad * 10 + w)
            ratio = w / (2 * k_bad)
            print(f"   k={k_bad} |W|={w:2d} (|W|/2k={ratio:.1f}): éxito {s}/{t}", flush=True)
