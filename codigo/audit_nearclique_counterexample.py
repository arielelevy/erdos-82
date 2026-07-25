"""Auditoria independiente del contraejemplo candidato al lema de extension densa."""
import hashlib
import json

import numpy as np
import pulp
import z3

from selfreference_attack import FEASIBLE, INFEASIBLE, solve
from selfreference_nearclique import make_instance


OUT = "resultados_funsearch/nearclique_counterexample_p8_trial1.json"


def verify(G, P, R):
    U = list(P) + list(R)
    return all(sum(int(G[v, u]) for u in U) % 4 == 0 for v in U)


def solve_cbc(G, P, W):
    """Modelo independiente con CBC, sin limite."""
    x = {u: pulp.LpVariable("x%d" % u, cat="Binary") for u in W}
    prob = pulp.LpProblem("nearclique_audit_cbc", pulp.LpMinimize)
    prob += 0
    n4 = len(P) + len(W)
    for v in P:
        kp = pulp.LpVariable("kp%d" % v, lowBound=0, upBound=n4, cat="Integer")
        prob += (sum(int(G[v, u]) for u in P) +
                 pulp.lpSum(x[u] for u in W if G[v, u]) == 4 * kp)
    big_m = len(P) + len(W) + 4
    for v in W:
        kr = pulp.LpVariable("kr%d" % v, lowBound=0, upBound=n4, cat="Integer")
        degree = (sum(int(G[v, u]) for u in P) +
                  pulp.lpSum(x[u] for u in W if u != v and G[v, u]))
        prob += degree - 4 * kr <= big_m * (1 - x[v])
        prob += 4 * kr - degree <= big_m * (1 - x[v])
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    if prob.sol_status == pulp.LpSolutionInfeasible:
        return INFEASIBLE, None
    if prob.sol_status != pulp.LpSolutionOptimal:
        raise RuntimeError("CBC no cerro: %s/%s" %
                           (pulp.LpStatus[prob.status], pulp.LpSolution[prob.sol_status]))
    R = [u for u in W if (x[u].value() or 0) > 0.5]
    if not verify(G, P, R):
        raise AssertionError("CBC devolvio un conjunto invalido")
    return FEASIBLE, R


def solve_z3(G, P, W):
    """SMT booleano con Mod, sin big-M ni variables auxiliares de cociente."""
    x = {u: z3.Bool("x%d" % u) for u in W}
    solver = z3.Solver()
    for v in P:
        degree = sum(int(G[v, u]) for u in P) + z3.Sum(
            [z3.If(x[u], 1, 0) for u in W if G[v, u]])
        solver.add(degree % 4 == 0)
    for v in W:
        degree = sum(int(G[v, u]) for u in P) + z3.Sum(
            [z3.If(x[u], 1, 0) for u in W if u != v and G[v, u]])
        solver.add(z3.Implies(x[v], degree % 4 == 0))
    result = solver.check()
    if result == z3.unsat:
        return INFEASIBLE, None
    if result != z3.sat:
        raise RuntimeError("Z3 devolvio %s" % result)
    model = solver.model()
    R = [u for u in W if z3.is_true(model.eval(x[u], model_completion=True))]
    if not verify(G, P, R):
        raise AssertionError("Z3 devolvio un conjunto invalido")
    return FEASIBLE, R


def main():
    G, P, W = make_instance(8, 1, "random-varied")
    assert G.shape == (80, 80)
    assert sorted(P + W) == list(range(80)) and set(P).isdisjoint(W)
    C = 1 - G - np.eye(80, dtype=int)
    assert int(C.sum(1).max()) == 12
    digest = hashlib.sha256(G.astype(np.int8).tobytes() + bytes(P) + bytes(W)).hexdigest()

    high_status, high_R = solve(G, P, W, "completo", time_limit=None)
    print("HiGHS:", high_status, flush=True)
    cbc_status, cbc_R = solve_cbc(G, P, W)
    print("CBC:  ", cbc_status, flush=True)
    z3_status, z3_R = solve_z3(G, P, W)
    print("Z3:   ", z3_status, flush=True)
    statuses = {high_status, cbc_status, z3_status}
    if statuses != {INFEASIBLE}:
        raise AssertionError("los tres solvers no coinciden: %s" % statuses)

    payload = {"family": "random-varied", "P_size": 8, "trial": 1, "n": 80,
               "max_complement_degree": 12, "sha256": digest, "P": P, "W": W,
               "graph_upper": np.triu(G, 1).astype(int).tolist(),
               "solvers": {"HiGHS": high_status, "CBC": cbc_status, "Z3": z3_status}}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print("CONTRAEJEMPLO COMPROBADO POR 3 SOLVERS", flush=True)
    print("sha256:", digest, flush=True)


if __name__ == "__main__":
    main()
