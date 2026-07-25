"""
modular_ladder.py — Experimento nuevo: la ESCALERA MODULAR M_q(G).

Motivado por el candidato dyadic-modular-lifting (Ramos-Hulak-de Queiroz 2026): reducen #82
a levantar regularidad modular mod q -> 2q. La pregunta empírica que ningún paper responde:
en los grafos EXTREMALES (F mínimo), ¿cuánto más grande es el mayor subgrafo inducido
"mod-q-regular" (todos los grados internos ≡ mismo valor mod q) que el exacto F?

M_q(G) = max |U| tal que ∃ c: deg_U(v) ≡ c (mod q) ∀ v∈U.
Nota: M_q = F cuando q > Δ (mod q equivale a igualdad si grados < q).
Escalera: M_2 ≥ M_4 ≥ M_8 ≥ ... ≥ F. La TASA de colapso = "pérdida por paso de lifting".
Si la pérdida por paso es un factor constante, el programa diádico daría cota poly. Si
colapsa de golpe, no.
"""
import sys, json, io
import numpy as np
import pulp


def is_q_modular(G, U, q):
    """¿G[U] tiene todos los grados internos ≡ mismo valor mod q?"""
    if len(U) == 0:
        return True
    U = list(U)
    sub = G[np.ix_(U, U)]
    return len(set((sub.sum(1) % q).tolist())) == 1


def compute_Mq(G, q, time_limit=20.0, solver="HiGHS", require_optimal=False):
    """
    Mayor subgrafo inducido con todos los grados internos ≡ mismo c (mod q).

    IMPORTANTE: la solución devuelta por el ILP se VERIFICA antes de aceptarse. Sin esa
    verificación, un timeout hace que PuLP entregue la relajación LP, donde la variable
    auxiliar k_v es fraccionaria; con k_v continuo la restricción deg = c + q*k_v se
    satisface para CUALQUIER grado, así que la relajación acepta todo V y se reportaría
    M_q = n (basura). Con verificación, el valor devuelto es siempre una cota inferior
    válida de M_q (posiblemente subóptima si el ILP no cerró, nunca una sobreestimación).

    SOLVER: por defecto HiGHS, no CBC. Medido en bench_solvers.py, con el mismo presupuesto
    HiGHS halla conjuntos estrictamente más grandes (s=44: 20 vs 17 ; s=56: 24 vs 21), y CBC
    reportaba estado "Optimal" devolviendo el valor peor — su flag no sirve de certificado.
    Consecuencia: todo M_q medido con CBC es una SUBESTIMACIÓN y conviene recalcularlo.
    """
    n = G.shape[0]
    M = n
    # Piso SIEMPRE válido: un conjunto independiente tiene todos los grados 0 ≡ 0 (mod q),
    # así que M_q >= alpha(G) >= 1. Sin este piso, un ILP que no logra verificar nada
    # devolvería 0 — valor imposible que además una búsqueda adversarial explotaría
    # (minimizaría el fallo del solver en vez de M_q).
    from erdos82_core import greedy_independent
    best = max(1, greedy_independent(G))
    for c in range(q):
        prob = pulp.LpProblem("Mq", pulp.LpMaximize)
        x = [pulp.LpVariable(f"x_{v}", cat="Binary") for v in range(n)]
        k = [pulp.LpVariable(f"k_{v}", lowBound=0, upBound=n // q + 1, cat="Integer")
             for v in range(n)]
        prob += pulp.lpSum(x)
        for v in range(n):
            deg = pulp.lpSum(x[u] for u in range(n) if G[v, u])
            # si x_v=1: deg - q*k_v = c   (=> deg ≡ c mod q)
            prob += deg - q * k[v] - c <= M * (1 - x[v])
            prob += c + q * k[v] - deg <= M * (1 - x[v])
        if solver == "HiGHS":
            slv = pulp.HiGHS(msg=False) if time_limit is None else pulp.HiGHS(
                msg=False, timeLimit=time_limit)
            prob.solve(slv)
        else:
            slv = pulp.PULP_CBC_CMD(msg=0) if time_limit is None else pulp.PULP_CBC_CMD(
                msg=0, timeLimit=time_limit)
            prob.solve(slv)
        closed = prob.sol_status in (pulp.LpSolutionOptimal, pulp.LpSolutionInfeasible)
        if require_optimal and not closed:
            raise RuntimeError(
                "el solver no cerro M_%d, residuo %d: status=%s, solution=%s" %
                (q, c, pulp.LpStatus[prob.status], pulp.LpSolution[prob.sol_status]))
        try:
            U = [v for v in range(n) if (x[v].value() or 0) > 0.5]
        except Exception:
            continue
        if len(U) > best and is_q_modular(G, U, q):   # <-- verificación imprescindible
            best = len(U)
    return best


def compute_Mq_exact(G, q, solver="HiGHS"):
    """M_q exacto, sin limite de tiempo y exigiendo cierre en cada residuo."""
    return compute_Mq(G, q, time_limit=None, solver=solver, require_optimal=True)


def load(path):
    d = json.load(io.open(path, encoding="utf-8"))
    up = np.array(d["best_graph_upper"], dtype=int)
    return up + up.T, d.get("best_F", d.get("best_F_upper"))


if __name__ == "__main__":
    files = [
        ("resultados_funsearch/polished_n16.json", 16),
        ("resultados_funsearch/frontier_n18.json", 18),
        ("resultados_funsearch/frontier_n20.json", 20),
        ("resultados_funsearch/frontier_n24.json", 24),
        ("resultados_funsearch/frontier_n26_pipeline.json", 26),
    ]
    print(f"{'n':>3} | {'M2':>3} {'M4':>3} {'M8':>3} {'M16':>3} | {'F':>3} | escalera (colapso M2->F)")
    print("-" * 64)
    rows = []
    for path, n in files:
        try:
            G, Fexact = load(path)
        except Exception as e:
            print(f"{n:>3} | (no encontrado: {path})")
            continue
        vals = {}
        for q in [2, 4, 8, 16]:
            vals[q] = compute_Mq(G, q, time_limit=15.0)
        F = Fexact
        ladder = f"{vals[2]}→{vals[4]}→{vals[8]}→{vals[16]}→{F}"
        print(f"{n:>3} | {vals[2]:>3} {vals[4]:>3} {vals[8]:>3} {vals[16]:>3} | {F:>3} | {ladder}", flush=True)
        rows.append({"n": n, "M2": vals[2], "M4": vals[4], "M8": vals[8],
                     "M16": vals[16], "F": F})
    json.dump(rows, open("resultados_funsearch/modular_ladder.json", "w"), indent=2)
    print("\nInterpretación: si M2 >> F pero cada paso /q solo pierde factor chico,")
    print("el lifting diádico es prometedor. Si M2 ya ≈ F, no hay 'holgura modular' que explotar.")


def absorber_can_fix(G, W, bad, targets):
    """
    ¿Existe R subconjunto de W con |N(v) cap R| ≡ targets[i] (mod 4) para cada bad[i]?
    Fuerza bruta sobre los subconjuntos de W (usar solo con |W| chico).
    Es el test del nucleo del Lema 7.1 (absorcion por vecinos privados).
    """
    W = list(W)
    rows = [[1 if G[v, u] else 0 for u in W] for v in bad]
    for mask in range(1 << len(W)):
        ok = True
        for i in range(len(bad)):
            s = 0
            for j, a in enumerate(rows[i]):
                if a and (mask >> j) & 1:
                    s += 1
            if s % 4 != targets[i]:
                ok = False
                break
        if ok:
            return True
    return False
