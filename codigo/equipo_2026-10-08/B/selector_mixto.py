"""Independent bounded controls for the mixed selector; no corpus imports."""
import itertools
import json
import math
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def spread(rows, mask):
    degrees = [(rows[u] & mask).bit_count() for u in vertices(mask)]
    if not degrees:
        raise ValueError("spread requires a nonempty selection")
    return max(degrees) - min(degrees)


def validate(rows):
    n = len(rows)
    if not 1 <= n <= 18:
        raise ValueError("bounded controls require 1 <= n <= 18")
    for u, row in enumerate(rows):
        if row < 0 or row >> n or row & (1 << u):
            raise ValueError("invalid simple graph row")
        for v in range(n):
            if bool(row & (1 << v)) != bool(rows[v] & (1 << u)):
                raise ValueError("adjacency is not symmetric")


def exact_stats(rows):
    validate(rows)
    full = (1 << len(rows)) - 1
    target = spread(rows, full) // 2
    regular_order = 0
    best_mask = 1
    for mask in range(1, full + 1):
        size = mask.bit_count()
        if size <= regular_order and size <= best_mask.bit_count():
            continue
        value = spread(rows, mask)
        if value == 0:
            regular_order = max(regular_order, size)
        if value <= target and size > best_mask.bit_count():
            best_mask = mask
    return {"n": len(rows), "F": regular_order, "spread": spread(rows, full),
            "target": target, "B": best_mask.bit_count(), "witness": list(vertices(best_mask))}


def complement(rows):
    full = (1 << len(rows)) - 1
    return tuple(full ^ row ^ (1 << u) for u, row in enumerate(rows))


def combine(parts, joins):
    sizes = [len(part) for part in parts]
    offsets = list(itertools.accumulate([0] + sizes))[:-1]
    rows = [0] * sum(sizes)
    for part, offset in zip(parts, offsets):
        for u, row in enumerate(part):
            rows[offset + u] = row << offset
    for left, right in joins:
        leftmask = ((1 << sizes[left]) - 1) << offsets[left]
        rightmask = ((1 << sizes[right]) - 1) << offsets[right]
        for u in vertices(leftmask):
            rows[u] |= rightmask
        for u in vertices(rightmask):
            rows[u] |= leftmask
    return tuple(rows)


def quota_certificate(rows, carrier, quotas):
    validate(rows)
    if not carrier or carrier >> len(rows):
        raise ValueError("carrier must be a nonempty subset")
    groups = {}
    for u in vertices(carrier):
        groups.setdefault(rows[u].bit_count(), []).append(u)
    if set(quotas) != set(groups):
        raise ValueError("quotas must specify every carrier class")
    for degree, group in groups.items():
        quota = quotas[degree]
        if not isinstance(quota, int) or not 0 <= quota <= len(group):
            raise ValueError("invalid integer quota")
    profile = []
    for u in vertices(carrier):
        expectation = Fraction(0)
        noise_parameter = 0
        for degree, group in groups.items():
            population, sample = len(group), quotas[degree]
            neighbours = sum(bool(rows[u] & (1 << v)) for v in group)
            expectation += Fraction(neighbours * sample, population)
            noise_parameter += min(sample, population - sample, neighbours, population - neighbours)
        tau = math.sqrt(noise_parameter * math.log(4 * carrier.bit_count()) / 2)
        profile.append((u, expectation, noise_parameter, tau))
    upper = max(float(z) + tau for _, z, _, tau in profile)
    lower = min(float(z) - tau for _, z, _, tau in profile)
    target = spread(rows, (1 << len(rows)) - 1) // 2
    return {"T": sum(quotas.values()), "target": target, "interval_width": upper - lower,
            "sufficient": upper - lower <= target,
            "profile": [{"u": u, "z": str(z), "q": q, "tau": tau} for u, z, q, tau in profile]}


def full_lp(rows):
    n = len(rows)
    target = spread(rows, (1 << n) - 1) / 2
    matrix = np.array([[bool(rows[u] & (1 << v)) for v in range(n)] for u in range(n)], dtype=float)
    inequalities = np.vstack((np.column_stack((matrix, -np.ones(n))),
                              np.column_stack((-matrix, np.ones(n)))))
    result = linprog([-1.0] * n + [0.0], A_ub=inequalities,
                     b_ub=np.full(2 * n, target / 2),
                     bounds=[(0, 1)] * n + [(None, None)], method="highs",
                     options={"threads": 1})
    if not result.success:
        raise RuntimeError(f"LP status {result.status}: {result.message}")
    return {"mass": -float(result.fun), "x": result.x[:-1].tolist(),
            "status": int(result.status), "note": "floating LP optimum, not an exact certificate"}


def graph_from_edges(n, edges):
    rows = [0] * n
    for u, v in edges:
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return tuple(rows)


def complement_lp_probe():
    edges = list(itertools.combinations(range(4), 2))
    for mask in range(1 << len(edges)):
        rows = graph_from_edges(4, [edge for j, edge in enumerate(edges) if mask & (1 << j)])
        left, right = full_lp(rows), full_lp(complement(rows))
        if abs(left["mass"] - right["mass"]) > 1e-7:
            return {"rows": rows, "complement_rows": complement(rows), "lp": left,
                    "complement_lp": right, "graphs_examined": mask + 1}
    return {"graphs_examined": 64, "counterexample_found": False, "scope": "order 4 only"}



def exact_complement_counterexample():
    star = (14, 1, 1, 1)
    triangle_isolate = complement(star)
    left, right = full_lp(star), full_lp(triangle_isolate)
    assert abs(left["mass"] - 3) < 1e-7
    assert abs(right["mass"] - 2.5) < 1e-7
    return {"star_rows": star, "complement_rows": triangle_isolate,
            "spread": 2, "LP_star_exact": "3", "LP_complement_exact": "5/2",
            "integer_B_star": exact_stats(star)["B"],
            "integer_B_complement": exact_stats(triangle_isolate)["B"],
            "proof": "INFORME.md section 6; rational feasible points and matching upper bounds"}


def noisy_positive():
    rows = graph_from_edges(18, [(0, v) for v in range(1, 18)] + [(1, 2)])
    carrier = ((1 << 18) - 1) ^ 1
    certificate = quota_certificate(rows, carrier, {2: 1, 1: 10})
    assert certificate["sufficient"] and certificate["T"] == 11
    assert any(item["q"] > 0 for item in certificate["profile"])
    selection = sum(1 << u for u in [1] + list(range(3, 13)))
    assert selection.bit_count() == 11 and spread(rows, selection) == 0
    return {"rows": rows, "certificate": certificate, "witness": list(vertices(selection)),
            "F_lower_bound": 16, "scope": "positive control outside the F-small asymptotic regime"}



def bimodal_control():
    base = (38, 21, 11, 4, 2, 1)
    stats = exact_stats(base)
    assert (stats["F"], stats["B"], stats["spread"]) == (3, 4, 2)
    certificate = quota_certificate(base, 51, {3: 2, 1: 2})
    assert certificate["sufficient"] and certificate["T"] == 4
    outcomes = []
    for high in itertools.combinations((0, 1, 2), 2):
        for low in itertools.combinations((3, 4, 5), 2):
            mask = sum(1 << u for u in high + low)
            outcomes.append({"S": sorted(high + low), "spread": spread(base, mask)})
    mu = (1, 1, 1, -1, -1, -1)
    amu = [sum(mu[v] for v in vertices(row)) for row in base]
    assert sum(mu) == 0 and amu == [1] * 6
    dual = Fraction(stats["spread"], 4) * sum(abs(value) for value in mu)
    dual += sum(max(0, 1 - value) for value in amu)
    assert dual == 3
    lp = full_lp(base)
    assert abs(lp["mass"] - 3) < 1e-7
    return {"base": stats, "lp": lp, "exact_dual": str(dual), "anchored": certificate,
            "quota_outcomes": outcomes, "unanchored": quota_certificate(base, 63, {3: 2, 1: 2})}


def positive_control():
    rows = graph_from_edges(4, [(0, 1), (0, 2), (1, 2), (0, 3)])
    certificate = quota_certificate(rows, 11, {3: 1, 2: 1, 1: 1})
    assert certificate["sufficient"] and certificate["T"] == 3
    return {"deterministic": certificate, "interior_quotas": noisy_positive()}


def filter_controls():
    base = (38, 21, 11, 4, 2, 1)
    filters = {"copies_2": combine((base, base), ()),
               "complement": complement(base),
               "union_complement": combine((base, complement(base)), ()),
               "union_join": combine((base, base, base), ((1, 2),))}
    bounds = {"copies_2": 6, "complement": 3, "union_complement": 6, "union_join": 9}
    results = {}
    for name, rows in filters.items():
        stats = exact_stats(rows)
        assert stats["F"] <= bounds[name]
        witness = sum(1 << u for u in stats["witness"])
        assert spread(rows, witness) <= stats["target"]
        assert spread(complement(rows), witness) == spread(rows, witness)
        groups = {}
        for u in vertices(witness):
            degree = rows[u].bit_count()
            groups[degree] = groups.get(degree, 0) + 1
        certificate = quota_certificate(rows, witness, groups)
        assert certificate["sufficient"] and certificate["T"] == stats["B"]
        stats["quota_certificate"] = certificate
        results[name] = stats
    return results


def invalid_control():
    errors = []
    base = (38, 21, 11, 4, 2, 1)
    for carrier, quotas in ((0, {}), (51, {3: 3, 1: 2}), (51, {3: 2})):
        try:
            quota_certificate(base, carrier, quotas)
        except ValueError as error:
            errors.append(str(error))
        else:
            raise AssertionError("invalid quota was silently accepted")
    return errors


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--caso", choices=("todo", "positivo", "negativo", "borde"), default="todo")
    case = parser.parse_args().caso
    start = time.perf_counter()
    if case == "positivo":
        data = {"positive": positive_control(), "filters": filter_controls()}
    elif case == "negativo":
        data = {"bimodal": bimodal_control(), "complement_counterexample": exact_complement_counterexample()}
    elif case == "borde":
        data = {"invalid_inputs_rejected": invalid_control()}
    else:
        data = {"bimodal": bimodal_control(), "positive": positive_control(),
                "filters": filter_controls(), "invalid_inputs_rejected": invalid_control(),
                "complement_lp_probe": complement_lp_probe(),
                "complement_counterexample": exact_complement_counterexample()}
    data["scope"] = "finite independent controls; no acceptance PASS or asymptotic availability"
    data["elapsed_seconds"] = time.perf_counter() - start
    directory = Path(__file__).parent / "resultados"
    directory.mkdir(exist_ok=True)
    target = "controles.json" if case == "todo" else f"controles-{case}.json"
    (directory / target).write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
