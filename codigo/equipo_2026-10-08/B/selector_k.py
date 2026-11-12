"""K controls: exhaustive n<=4, explicit star and bimodal n=6; conditional quotas."""
import itertools
import json
import math
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from selector_mixto import complement, exact_stats, full_lp, graph_from_edges, spread, validate, vertices


def lp_k(rows, activated=False):
    validate(rows)
    n = len(rows)
    adjacency = np.array([[bool(rows[u] & (1 << v)) for v in range(n)] for u in range(n)], dtype=float)
    matrix = adjacency + np.eye(n) / 2
    h = spread(rows, (1 << n) - 1) / 4
    penalty = n if activated else 0
    upper = np.column_stack((matrix + penalty * np.eye(n), -np.ones(n)))
    lower = np.column_stack((-matrix + penalty * np.eye(n), np.ones(n)))
    result = linprog([-1.0] * n + [0.0], A_ub=np.vstack((upper, lower)),
                     b_ub=np.full(2 * n, h + penalty),
                     bounds=[(0, 1)] * n + [(None, None)],
                     method="highs", options={"threads": 1})
    if not result.success:
        raise RuntimeError(f"K LP status {result.status}: {result.message}")
    return {"mass": -float(result.fun), "x": result.x[:-1].tolist(),
            "activated": activated, "status": int(result.status)}


def exact_dual_k(rows, mu):
    if sum(mu) != 0:
        raise ValueError("dual measure must be balanced")
    image = [sum(mu[v] for v in vertices(row)) + mu[u] / 2 for u, row in enumerate(rows)]
    cost = Fraction(spread(rows, (1 << len(rows)) - 1), 4) * sum(abs(x) for x in mu)
    cost += sum(max(Fraction(0), 1 - value) for value in image)
    return {"cost": cost, "image": image}


def groups_of(rows, carrier):
    validate(rows)
    if carrier <= 0 or carrier >> len(rows):
        raise ValueError("nonempty carrier inside the graph required")
    groups = {}
    for u in vertices(carrier):
        groups.setdefault(rows[u].bit_count(), []).append(u)
    return groups


def group_parameters(rows, u, group, quota):
    own = u in group
    population = len(group) - int(own)
    sample = quota - int(own)
    successes = sum(bool(rows[u] & (1 << v)) for v in group)
    mean = Fraction(successes * sample, population) if population else Fraction(0)
    low = max(0, sample - population + successes)
    high = min(sample, successes)
    q = min(sample, population - sample, successes, population - successes)
    return {"mean": mean, "low": low, "high": high, "q": q}


def conditional_parameters(rows, carrier, quotas):
    groups = groups_of(rows, carrier)
    if set(groups) != set(quotas):
        raise ValueError("all carrier classes must have a quota")
    for degree, group in groups.items():
        if not isinstance(quotas[degree], int) or not 0 <= quotas[degree] <= len(group):
            raise ValueError("quota outside its class")
    mass = sum(quotas.values())
    if mass == 0:
        raise ValueError("positive total quota required")
    result = {}
    for u in vertices(carrier):
        own_degree = rows[u].bit_count()
        if quotas[own_degree] == 0:
            continue
        laws = [group_parameters(rows, u, group, quotas[degree]) for degree, group in groups.items()]
        mean = sum((law["mean"] for law in laws), Fraction(0))
        low, high = sum(law["low"] for law in laws), sum(law["high"] for law in laws)
        q = sum(law["q"] for law in laws)
        tau = math.sqrt(q * math.log(4 * mass) / 2)
        result[u] = {"theta": Fraction(quotas[own_degree], len(groups[own_degree])),
                     "mean": mean, "low": low, "high": high, "q": q, "tau": tau,
                     "interval_low": max(low, float(mean) - tau),
                     "interval_high": min(high, float(mean) + tau)}
    width = max(item["interval_high"] for item in result.values()) - min(item["interval_low"] for item in result.values())
    target = spread(rows, (1 << len(rows)) - 1) // 2
    return {"mass": mass, "profile": result, "width": width, "target": target, "sufficient": width <= target}


def quota_samples(rows, carrier, quotas):
    groups = groups_of(rows, carrier)
    choices = [tuple(itertools.combinations(group, quotas[degree])) for degree, group in groups.items()]
    return [sum(1 << u for chosen in parts for u in chosen) for parts in itertools.product(*choices)]


def check_conditional_laws(rows, carrier, quotas):
    prediction = conditional_parameters(rows, carrier, quotas)
    samples = quota_samples(rows, carrier, quotas)
    for u, law in prediction["profile"].items():
        values = [(rows[u] & mask).bit_count() for mask in samples if mask & (1 << u)]
        assert Fraction(sum(values), len(values)) == law["mean"]
        assert min(values) == law["low"] and max(values) == law["high"]
    other_quotas = {len(rows) - 1 - degree: quota for degree, quota in quotas.items()}
    other_prediction = conditional_parameters(complement(rows), carrier, other_quotas)
    for u, law in prediction["profile"].items():
        other_law = other_prediction["profile"][u]
        assert law["mean"] + other_law["mean"] == prediction["mass"] - 1
        assert law["low"] + other_law["high"] == prediction["mass"] - 1
        assert law["high"] + other_law["low"] == prediction["mass"] - 1
        assert law["q"] == other_law["q"]
    assert abs(prediction["width"] - other_prediction["width"]) < 1e-10
    if prediction["sufficient"]:
        assert any(spread(rows, mask) <= prediction["target"] for mask in samples)
    return len(prediction["profile"]), int(prediction["sufficient"])


def small_graphs():
    for n in range(1, 5):
        edges = list(itertools.combinations(range(n), 2))
        for graphmask in range(1 << len(edges)):
            yield graph_from_edges(n, [edge for j, edge in enumerate(edges) if graphmask & (1 << j)])


def exhaustive_conditional_controls():
    counts = {"graphs": 0, "quota_profiles": 0, "conditional_vertex_laws": 0, "sufficient_profiles": 0}
    for rows in small_graphs():
        n = len(rows)
        counts["graphs"] += 1
        carriers = [(1 << n) - 1]
        if n > 1:
            carriers.append(((1 << n) - 1) ^ 1)
        for carrier in carriers:
            groups = groups_of(rows, carrier)
            for values in itertools.product(*(range(len(group) + 1) for group in groups.values())):
                if not sum(values):
                    continue
                quotas = dict(zip(groups, values))
                laws, sufficient = check_conditional_laws(rows, carrier, quotas)
                counts["quota_profiles"] += 1
                counts["conditional_vertex_laws"] += laws
                counts["sufficient_profiles"] += sufficient
    return counts


def algebra_controls():
    count = 0
    for rows in small_graphs():
        n = len(rows)
        other = complement(rows)
        for activated in (False, True):
            left, right = lp_k(rows, activated), lp_k(other, activated)
            assert abs(left["mass"] - right["mass"]) < 1e-7
            if activated:
                assert left["mass"] + 1e-7 >= exact_stats(rows)["B"]
        s = spread(rows, (1 << n) - 1)
        if s:
            old, new = full_lp(rows)["mass"], lp_k(rows)["mass"]
            assert abs(old - new) <= n / (s + 1) + 1e-7
        count += 1
    return {"graphs_n_le_4": count, "LP_complement_pairs": 2 * count}


def prediction_controls():
    star = (14, 1, 1, 1)
    bimodal = (38, 21, 11, 4, 2, 1)
    star_dual = exact_dual_k(star, (Fraction(6, 5),) + (Fraction(-2, 5),) * 3)
    base_dual = exact_dual_k(bimodal, (Fraction(2, 3),) * 3 + (Fraction(-2, 3),) * 3)
    assert star_dual["cost"] == Fraction(14, 5) and base_dual["cost"] == 4
    assert abs(lp_k(star)["mass"] - 14 / 5) < 1e-7
    assert abs(lp_k(complement(star))["mass"] - 14 / 5) < 1e-7
    assert abs(lp_k(bimodal)["mass"] - 4) < 1e-7
    assert abs(lp_k(complement(bimodal))["mass"] - 4) < 1e-7
    rounded = {}
    for name, rows, quotas in (("star", star, {3: 1, 1: 2}),
                               ("bimodal", bimodal, {3: 1, 1: 3})):
        carrier = (1 << len(rows)) - 1
        certificate = conditional_parameters(rows, carrier, quotas)
        samples = quota_samples(rows, carrier, quotas)
        assert certificate["sufficient"]
        assert all(spread(rows, sample) <= certificate["target"] for sample in samples)
        assert all(spread(rows, sample) == spread(complement(rows), sample) for sample in samples)
        rounded[name] = {"certificate": certificate,
                         "samples": [{"vertices": list(vertices(mask)), "spread": spread(rows, mask)} for mask in samples]}
    return {"star_dual": star_dual, "bimodal_dual": base_dual, "rounded": rounded}


def main():
    start = time.perf_counter()
    data = {"predictions": prediction_controls(), "algebra": algebra_controls(),
            "conditional_controls": exhaustive_conditional_controls(),
            "elapsed_seconds": time.perf_counter() - start,
            "scope": "new finite K controls; no acceptance PASS or asymptotic availability"}
    target = Path(__file__).parent / "K_resultados"
    target.mkdir(exist_ok=True)
    (target / "controles.json").write_text(json.dumps(data, default=str, indent=2), encoding="utf-8")
    print(json.dumps(data, default=str, indent=2))


if __name__ == "__main__":
    main()
