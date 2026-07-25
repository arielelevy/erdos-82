"""
selfreference_attack.py — ATACAR LA AUTORREFERENCIA, el obstaculo que queda.

CONTEXTO. La absorcion por suma cero (Davenport) aguanta Omega(n) vertices malos con
absorbedor solo un factor ~3 mas grande (medido en zerosum_absorption.py). Lo que faltaba era
la autorreferencia. Haciendo la cuenta con cuidado, se parte en dos formulaciones:

  (a) R es lo que se QUITA:  U = S0 \\ R. Las condiciones son solo para v NO en R, asi que la
      autorreferencia se elimina por FORTALECIMIENTO (imponerlas para todo v en S0 es una
      condicion suficiente). Pero el fortalecimiento mata la libertad: quedan m condiciones con
      m incognitas y Davenport necesita ~3m. MUERTA, y por una razon precisa.

  (b) R es lo que se AGREGA: U = P union R, con P carga fija y R incluido en W:
        v en P:  |N(v) cap R| ≡ -deg_P(v)  (mod 4)   <- |P| condiciones; esto es lo que la
                                                        suma cero maneja con |W| ~ 3|P|
        v en R:  |N(v) cap P| + deg_R(v) ≡ 0 (mod 4)  <- LA AUTORREFERENCIA
      Pre-filtrando W a los w con |N(w) cap P| ≡ 0 (mod 4) (cuesta factor 4), la segunda se
      vuelve deg_R(v) ≡ 0 (mod 4): R debe ser mod-4-regular INTERNAMENTE. Eso no es
      circularidad, es RECURSION -- el mismo problema en W, y la torre (§9) absorbe recursiones
      con perdida de factor controlada.

LO QUE MIDE ESTE TEST. Cuanto CUESTA la autorreferencia. Se resuelve la misma instancia en tres
regimenes y se comparan las tasas de exito:

  MODO 1 "solo P"     : solo las condiciones de P (= el test de suma cero puro, el piso)
  MODO 2 "completo"   : condiciones de P Y las autorreferenciales de R  (lo que hace falta)
  MODO 3 "prefiltrado": modo 2 pero W restringido a |N(w) cap P| ≡ 0 (mod 4).
                        MEDIDO: EMPEORA (0/10). El filtro achica W por factor 4, o sea |W|
                        efectivo cae de 16 a ~4 y se pierde toda la libertad de suma cero.
                        El filtro cuesta mas de lo que ahorra. Se mantiene en el test como
                        control negativo.

Una instancia solo se cuenta como negativa si el solver DEMUESTRA infactibilidad. Un limite de
tiempo no decide nada y se reporta por separado. Las corridas decisivas no usan limite.

Todo R devuelto se VERIFICA contra TODAS las condiciones del modo antes de contarse como exito.
"""
import json
import numpy as np
import pulp

OUT = "resultados_funsearch/selfreference_attack.json"
FEASIBLE = "feasible"
INFEASIBLE = "infeasible"
UNKNOWN = "unknown"


def solve(G, P, W, mode, time_limit=None):
    """
    Busca R incluido en W. mode in {"soloP", "completo", "prefiltrado"}.
    Devuelve (estado, R), con estado feasible/infeasible/unknown. El R se verifica
    explicitamente. Por defecto resuelve sin limite de tiempo.
    """
    P = list(P)
    if mode == "prefiltrado":
        W = [w for w in W if sum(1 for u in P if G[w, u]) % 4 == 0]
    W = list(W)
    if not W:
        R = []
        ok = all(sum(1 for u in P if G[v, u]) % 4 == 0 for v in P)
        return (FEASIBLE, R) if ok else (INFEASIBLE, None)
    n4 = len(W) // 4 + 2

    prob = pulp.LpProblem("selfref", pulp.LpMinimize)
    x = {u: pulp.LpVariable("x%d" % u, cat="Binary") for u in W}
    # Es un problema de existencia. Objetivo constante: cualquier R factible cierra el MIP;
    # minimizar |R| exigia probar optimalidad innecesaria y producia falsos negativos por timeout.
    prob += 0

    # condiciones de P: |N(v) cap R| ≡ -deg_P(v) (mod 4)
    for v in P:
        degP = sum(1 for u in P if G[v, u])
        tgt = (-degP) % 4
        nb = [u for u in W if G[v, u]]
        kv = pulp.LpVariable("kp%d" % v, lowBound=0, upBound=n4, cat="Integer")
        prob += pulp.lpSum(x[u] for u in nb) - 4 * kv == tgt

    # condiciones autorreferenciales: para v en R, |N(v) cap P| + deg_R(v) ≡ 0 (mod 4)
    if mode in ("completo", "prefiltrado"):
        M = len(W) + 4
        for v in W:
            cP = sum(1 for u in P if G[v, u]) % 4
            nb = [u for u in W if G[v, u] and u != v]
            kv = pulp.LpVariable("kr%d" % v, lowBound=0, upBound=n4, cat="Integer")
            expr = pulp.lpSum(x[u] for u in nb) + cP - 4 * kv
            # activa solo si x_v = 1
            prob += expr <= M * (1 - x[v])
            prob += -expr <= M * (1 - x[v])

    slv = pulp.HiGHS(msg=False) if time_limit is None else pulp.HiGHS(
        msg=False, timeLimit=time_limit)
    prob.solve(slv)
    # Una x completamente ausente de restricciones queda en None; elegirla como 0 es valido.
    # Las variables presentes en el modelo deben tener valor entero si hay incumbent MIP.
    values = {u: (0.0 if x[u].value() is None else x[u].value()) for u in W}
    integral = all(abs(value - round(value)) < 1e-7 for value in values.values())
    R = [u for u in W if values[u] > 0.5] if integral else None

    # ---- verificacion explicita (nunca confiar en el estado del solver) ----
    if R is not None:
        valid = True
        for v in P:
            degP = sum(1 for u in P if G[v, u])
            if (degP + sum(1 for u in R if G[v, u])) % 4 != 0:
                valid = False
        if mode in ("completo", "prefiltrado"):
            for v in R:
                deg = sum(1 for u in P if G[v, u]) + sum(
                    1 for u in R if G[v, u] and u != v)
                if deg % 4 != 0:
                    valid = False
        if valid:
            return FEASIBLE, R
    if prob.sol_status == pulp.LpSolutionInfeasible:
        return INFEASIBLE, None
    return UNKNOWN, None


if __name__ == "__main__":
    from joblock import single_instance
    single_instance(__file__)
    rng = np.random.default_rng(4242)
    print("ATAQUE A LA AUTORREFERENCIA: cuanto cuesta imponer las condiciones de R", flush=True)
    print(flush=True)
    print("modo soloP      = suma cero pura (el piso, ya medido: umbral razon ~3)", flush=True)
    print("modo completo   = + las condiciones autorreferenciales de R (lo que hace falta)",
          flush=True)
    print("modo prefiltrado= completo, con W restringido a |N(w) cap P| ≡ 0 (mod 4)", flush=True)
    print(flush=True)
    print("%4s %6s %5s | %8s %11s %13s" %
          ("|P|", "ratio", "|W|", "soloP", "completo", "prefiltrado"), flush=True)
    print("-" * 60, flush=True)
    rows = []
    TRIALS = 10
    for p in [4, 6, 8]:
        for ratio in [4.0, 6.0, 9.0, 12.0]:
            w = int(round(ratio * p))
            n = p + w + 10
            cnt = {m: {FEASIBLE: 0, INFEASIBLE: 0, UNKNOWN: 0}
                   for m in ("soloP", "completo", "prefiltrado")}
            for t in range(TRIALS):
                A = (rng.random((n, n)) < 0.5).astype(int)
                A = np.triu(A, 1)
                G = A + A.T
                perm = rng.permutation(n)
                P = perm[:p].tolist()
                W = perm[p:p + w].tolist()
                for mode in ("soloP", "completo", "prefiltrado"):
                    status, R = solve(G, P, W, mode)
                    cnt[mode][status] += 1
            print("%4d %6.1f %5d | %5d/%2d %8d/%2d %10d/%2d" %
                  (p, ratio, w, cnt["soloP"][FEASIBLE], TRIALS,
                   cnt["completo"][FEASIBLE], TRIALS,
                   cnt["prefiltrado"][FEASIBLE], TRIALS), flush=True)
            rows.append({"P": p, "ratio": ratio, "W": w, "trials": TRIALS,
                         "soloP": cnt["soloP"], "completo": cnt["completo"],
                         "prefiltrado": cnt["prefiltrado"]})
            json.dump(rows, open(OUT, "w"), indent=2)

    print(flush=True)
    print("=== VEREDICTO ===", flush=True)
    for r in rows:
        base = r["soloP"][FEASIBLE] / r["trials"]
        full = r["completo"][FEASIBLE] / r["trials"]
        pre = r["prefiltrado"][FEASIBLE] / r["trials"]
        print("  |P|=%2d ratio=%.1f: piso %.0f%% -> completo %.0f%% -> prefiltrado %.0f%%" %
              (r["P"], r["ratio"], 100 * base, 100 * full, 100 * pre), flush=True)
    print(flush=True)
    best_full = max((r["completo"][FEASIBLE] / r["trials"] for r in rows), default=0)
    if best_full >= 0.8:
        print("Se hallaron testigos con razon constante en estas instancias.", flush=True)
        print("Esto es evidencia computacional, no una cota uniforme en |P|.", flush=True)
    elif best_full > 0.2:
        print("Hay instancias factibles y no factibles en la muestra; no hay veredicto asintotico.",
              flush=True)
    else:
        print("La muestra tiene pocos testigos, pero no prueba crecimiento del umbral.", flush=True)
