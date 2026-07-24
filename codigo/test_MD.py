"""
test_MD.py — Test de la Conjetura de Densidad Modular (MD) a ESCALA.

MD dice M_q(G) >= c·n/q. Con c=1 eso es una pregunta de FACTIBILIDAD ("¿existe un conjunto
q-modular de tamaño >= ceil(n/q)?"), no de optimización — y el ILP de factibilidad escala
mucho mejor que el de máximo, así que podemos testear MD en grafos bastante más grandes,
incluida la construcción extremal Bollobás-AKS (el caso duro).

El test es de un solo lado: si MD se cumple, el ILP encuentra el testigo (respuesta SI);
si no se cumple, tendría que PROBAR infactibilidad (lento) -> respuesta "?" no concluyente.
"""
import sys
import numpy as np
import pulp
from erdos82_core import random_graph
from construcciones_extremales import bollobas_aks_graph
from modular_ladder import is_q_modular


def exists_q_modular_of_size(G, q, target_size, time_limit=45.0):
    """¿Existe U q-modular con |U| >= target_size? -> (True|None, U). Verificado."""
    n = G.shape[0]
    M = n
    for c in range(q):
        prob = pulp.LpProblem("feas", pulp.LpMaximize)
        x = [pulp.LpVariable(f"x_{v}", cat="Binary") for v in range(n)]
        k = [pulp.LpVariable(f"k_{v}", lowBound=0, upBound=n // q + 1, cat="Integer")
             for v in range(n)]
        prob += pulp.lpSum(x)                      # maximizar ayuda a CBC a encontrar algo
        prob += pulp.lpSum(x) >= target_size       # la condición de MD
        for v in range(n):
            deg = pulp.lpSum(x[u] for u in range(n) if G[v, u])
            prob += deg - q * k[v] - c <= M * (1 - x[v])
            prob += c + q * k[v] - deg <= M * (1 - x[v])
        prob.solve(pulp.PULP_CBC_CMD(msg=0, timeLimit=time_limit))
        try:
            U = [v for v in range(n) if (x[v].value() or 0) > 0.5]
        except Exception:
            continue
        if len(U) >= target_size and is_q_modular(G, U, q):
            return True, U
    return None, []


if __name__ == "__main__":
    T = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
    NS = [int(a) for a in sys.argv[2:]] or [30, 40, 60]
    print("=== MD:  ¿existe conjunto q-modular de tamaño >= n/q? (c=1) ===")
    print(f"{'grafo':16s} {'n':>4} {'q':>3} {'objetivo':>9} | resultado")
    print("-" * 58)
    for n in NS:
        for name, G in [("Bollobas-AKS", bollobas_aks_graph(n, seed=1)),
                        ("G(n,1/2)", random_graph(n, 0.5, seed=2))]:
            for q in [2, 4, 8]:
                tgt = -(-n // q)   # ceil(n/q)
                ok, U = exists_q_modular_of_size(G, q, tgt, time_limit=T)
                res = f"SI  (|U|={len(U)}, MD ok)" if ok else "?   (no halló en el tiempo)"
                print(f"{name:16s} {n:>4} {q:>3} {tgt:>9} | {res}", flush=True)
