"""Identidades XOR/assortativity y certificados del puente de ronda 3.

Criterio previo: igualdad exacta; mismo F/spread/degrees no debe confundirse
con mismo leverage. El LP fraccional controla TODOS los vértices, no sólo
el support de x, y no es el problema combinatorio de halving.
"""
import itertools
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path


def rows_from_edges(n, edges):
    rows = [0] * n
    for u, v in edges:
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return rows


def terms(rows):
    n = len(rows)
    degrees = [row.bit_count() for row in rows]
    total = sum(degrees)
    qn = [n * sum(degrees[v] for v in range(n) if row & (1 << v))
          - total * degrees[u] for u, row in enumerate(rows)]
    for u, row in enumerate(rows):
        pair_sum = sum(n - 2 * (row ^ other).bit_count() for other in rows)
        assert 4 * qn[u] == n * pair_sum - (n * n - 2 * total) * (n - 2 * degrees[u])
    triples = [0, 0]
    for i, j, k in itertools.combinations(range(n), 3):
        if rows[i] ^ rows[j] ^ rows[k] == 0:
            edge = int(bool(rows[i] & (1 << j)))
            assert bool(rows[i] & (1 << k)) == bool(edge)
            assert bool(rows[j] & (1 << k)) == bool(edge)
            triples[edge] += 1
    odd = all(degree % 2 for degree in degrees)
    if odd:
        assert triples == [0, 0]
    return degrees, qn, triples, odd


def induced_statistics(rows):
    stats = []
    for mask in range(1, 1 << len(rows)):
        degrees = [(row & mask).bit_count() for u, row in enumerate(rows) if mask & (1 << u)]
        stats.append((len(degrees), max(degrees) - min(degrees), mask))
    return stats


def affine_constraints(rows):
    degrees, qn, _, _ = terms(rows)
    n = len(rows)
    spread = max(degrees) - min(degrees)
    if spread == 0:
        raise ValueError("El LP exige spread positivo")
    f = [Fraction(d * n - sum(degrees), n * spread) for d in degrees]
    constraints = []
    for value in f:
        constraints.extend([(Fraction(1), -value, Fraction(1)),
                            (Fraction(-1), value, Fraction(0))])
    for u, v in itertools.permutations(range(n), 2):
        constraints.append((Fraction(degrees[u] - degrees[v]),
                            Fraction(qn[v] - qn[u], n * spread), Fraction(spread, 2)))
    return constraints


def affine_all_vertices_optimum(rows):
    """LP exacto en (rho, alpha), con rango(Ax) <= spread/2 en TODO V."""
    constraints = affine_constraints(rows)
    best = None
    for (a, b, c), (d, e, f) in itertools.combinations(constraints, 2):
        determinant = a * e - d * b
        if determinant == 0:
            continue
        rho = (c * e - f * b) / determinant
        alpha = (a * f - d * c) / determinant
        if all(i * rho + j * alpha <= k for i, j, k in constraints):
            if best is None or rho > best[0]:
                best = (rho, alpha)
    if best is None:
        raise AssertionError("Uniforme rho=1/2 debe ser factible")
    return best


def anchored_statistics(rows):
    degrees, qn, _, _ = terms(rows)
    n = len(rows)
    center = Fraction(sum(degrees), n)
    f = [Fraction(d) - center for d in degrees]
    distances = [sum((row ^ other).bit_count() for other in rows) for row in rows]
    distance_mean = Fraction(sum(distances), n)
    anchored = [Fraction(value) - distance_mean for value in distances]
    variance_sum = sum(value * value for value in f)
    q = [Fraction(value, n) for value in qn]
    q_mean = variance_sum / n
    for u in range(n):
        assert q[u] == q_mean + ((n - 2 * center) * f[u] - anchored[u]) / 2
    covariance = sum(f[u] * anchored[u] for u in range(n))
    energy = sum(f[u] * q[u] for u in range(n))
    assert energy == ((n - 2 * center) * variance_sum - covariance) / 2
    assert energy == 2 * sum(f[u] * f[v] for u, v in itertools.combinations(range(n), 2)
                             if rows[u] & (1 << v))
    envelope = {str(d): [str(min(anchored[u] for u in range(n) if degrees[u] == d)),
                         str(max(anchored[u] for u in range(n) if degrees[u] == d))]
                for d in sorted(set(degrees))}
    fibers = Counter(rows[u] ^ rows[v] for u, v in itertools.combinations(range(n), 2)
                     if rows[u] & (1 << v))
    spread = max(degrees) - min(degrees)
    if spread:
        coefficient = energy / variance_sum
        residual = [q[u] - q_mean - coefficient * f[u] for u in range(n)]
        residual_range = max(residual) - min(residual)
        normalized = abs(coefficient) / spread
        alignment = (normalized - residual_range / (spread * spread)) / max(Fraction(1), normalized)
    else:
        coefficient = residual_range = alignment = Fraction(0)
    return {"M": distances, "M_mean": str(distance_mean),
            "S_vector": [str(value) for value in anchored], "degree_envelope": envelope,
            "S_covariance": str(covariance), "f_A_f": str(energy),
            "lambda": str(coefficient), "residual_range": str(residual_range),
            "S_alignment": str(alignment),
            "edge_fiber_energy": sum(count * count for count in fibers.values())}


def certificate(name, rows):
    degrees, qn, triples, odd = terms(rows)
    stats = induced_statistics(rows)
    spread = max(degrees) - min(degrees)
    regular = max((size, mask) for size, width, mask in stats if width == 0)
    halving = max((size, mask) for size, width, mask in stats if width <= spread // 2)
    high_q = [qn[u] for u, d in enumerate(degrees) if d == max(degrees)]
    low_q = [qn[u] for u, d in enumerate(degrees) if d == min(degrees)]
    rho, alpha = affine_all_vertices_optimum(rows)
    profile = Counter((rows[i] ^ rows[j] ^ rows[k]).bit_count()
                      for i, j, k in itertools.combinations(range(len(rows)), 3))
    pairs = Counter((rows[i] ^ rows[j]).bit_count()
                    for i, j in itertools.combinations(range(len(rows)), 2))
    cumulative = [sum(count for weight, count in profile.items() if weight <= h)
                  for h in range(len(rows) + 1)]
    anchored = anchored_statistics(rows)
    return {"name": name, "rows": rows, "degrees": degrees, "n": len(rows),
            "F": regular[0], "regular_mask": regular[1], "spread": spread,
            "T0": triples[0], "T1": triples[1], "all_odd": odd,
            "q": [str(Fraction(q, len(rows))) for q in qn],
            "extreme_q_gap": str(Fraction(min(high_q) - max(low_q), len(rows))),
            "affine_all_vertices_rho": str(rho), "affine_alpha": str(alpha),
            "triple_weight_profile": dict(sorted(profile.items())), "C3_cumulative": cumulative,
            "pair_weight_profile": dict(sorted(pairs.items())),
            "anchored": anchored,
            "actual_halving_size": halving[0], "actual_halving_mask": halving[1]}


def parity_moments(rows):
    n = len(rows)
    _, _, triples, _ = terms(rows)
    values = [sum(1 if (row & mask).bit_count() % 2 == 0 else -1 for row in rows)
              for mask in range(1 << n)]
    isolates = rows.count(0)
    assert sum(value ** 3 for value in values) == (1 << n) * (6 * sum(triples) + (3 * n - 2) * isolates)
    epsilon = Fraction(1, 3)
    probability = (1 + epsilon) / 2
    biased = sum(probability ** mask.bit_count() * (1 - probability) ** (n - mask.bit_count())
                 * values[mask] ** 3 for mask in range(1 << n))
    signed = sum((-epsilon) ** (rows[i] ^ rows[j] ^ rows[k]).bit_count()
                 for i, j, k in itertools.combinations(range(n), 3)) * 6
    signed += (3 * n - 2) * sum((-epsilon) ** row.bit_count() for row in rows)
    assert biased == signed
    return {"n": n, "T0_plus_T1": sum(triples),
            "fair_cube": str(Fraction(sum(v ** 3 for v in values), 1 << n)),
            "fair_absolute_cube": str(Fraction(sum(abs(v) ** 3 for v in values), 1 << n)),
            "fair_square": str(Fraction(sum(v ** 2 for v in values), 1 << n)),
            "biased_cube_epsilon_1_over_3": str(biased)}


def examples():
    clique = list(itertools.combinations(range(4), 2))
    first = rows_from_edges(6, clique + [(4, 5)])
    second = rows_from_edges(6, [edge for edge in clique if edge != (0, 1)] + [(0, 4), (1, 5)])
    x = certificate("K4 union K2", first)
    y = certificate("K4 menos una arista, con hojas en sus extremos", second)
    for key in ("n", "F", "spread", "T0", "T1"):
        assert x[key] == y[key]
    assert sorted(x["degrees"]) == sorted(y["degrees"])
    assert x["triple_weight_profile"] == y["triple_weight_profile"] == {1: 4, 3: 12, 5: 4}
    assert x["C3_cumulative"] == y["C3_cumulative"]
    assert x["pair_weight_profile"] == y["pair_weight_profile"] == {2: 7, 4: 8}
    assert x["extreme_q_gap"] == "10/3" and y["extreme_q_gap"] == "-2/3"
    assert x["affine_all_vertices_rho"] == "7/9"
    assert y["affine_all_vertices_rho"] == "1/2"
    assert y["actual_halving_size"] == 5
    assert x["anchored"]["S_covariance"] == "-32/3"
    assert y["anchored"]["S_covariance"] == "16/3"
    assert x["anchored"]["f_A_f"] == "80/9"
    assert y["anchored"]["f_A_f"] == "8/9"
    assert x["anchored"]["edge_fiber_energy"] == y["anchored"]["edge_fiber_energy"] == 7
    assert x["anchored"]["S_alignment"] == "5/6"
    assert y["anchored"]["S_alignment"] == "-5/12"
    return [x, y]


def exhaustive():
    records = []
    for n in range(1, 7):
        pairs = list(itertools.combinations(range(n), 2))
        graphs = odd_graphs = 0
        for mask in range(1 << len(pairs)):
            rows = rows_from_edges(n, [edge for bit, edge in enumerate(pairs) if mask & (1 << bit)])
            _, _, _, odd = terms(rows)
            graphs += 1
            odd_graphs += int(odd)
        record = {"n": n, "graphs": graphs, "all_odd_graphs": odd_graphs, "identity_failures": 0}
        records.append(record)
        print(json.dumps(record), flush=True)
    return records


def graph_family(max_n):
    graphs = []
    for n in range(1, max_n + 1):
        pairs = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            graphs.append(rows_from_edges(n, [edge for bit, edge in enumerate(pairs) if mask & (1 << bit)]))
    return graphs


def band_profile(rows):
    return Counter((rows[i] ^ rows[j] ^ rows[k]).bit_count()
                   for i, j, k in itertools.combinations(range(len(rows)), 3))


def band_checks():
    balls = complement_checks = 0
    for rows in graph_family(5):
        n = len(rows)
        stats = induced_statistics(rows)
        regular = max(size for size, width, _ in stats if width == 0)
        for center in range(1 << n):
            distances = [(row ^ center).bit_count() for row in rows]
            for h in range(n + 1):
                assert sum(distance <= h for distance in distances) <= (2 * h + 1) * regular
                balls += 1
        reverse = [((1 << n) - 1) ^ row ^ (1 << u) for u, row in enumerate(rows)]
        original_profile = band_profile(rows)
        reverse_profile = band_profile(reverse)
        for h in range(n + 1):
            near = sum(count for weight, count in reverse_profile.items() if weight <= h)
            anti = sum(count for weight, count in original_profile.items() if weight >= n - h - 3)
            assert near <= anti
            complement_checks += 1
    return {"ball_checks": balls, "complement_band_checks": complement_checks}


def graft_band_checks():
    checked = grafts = 0
    for core, block in itertools.product(graph_family(4), graph_family(3)):
        n, t = len(core), len(block)
        joined = core + [row << n for row in block]
        whole, first, second = band_profile(joined), band_profile(core), band_profile(block)
        core_f = max(size for size, width, _ in induced_statistics(core) if width == 0)
        block_f = max(size for size, width, _ in induced_statistics(block) if width == 0)
        for h in range(n + t + 1):
            cross = sum(count for weight, count in whole.items() if weight <= h)
            cross -= sum(count for weight, count in first.items() if weight <= h)
            cross -= sum(count for weight, count in second.items() if weight <= h)
            pc = sum((a ^ b).bit_count() <= h for a, b in itertools.combinations(core, 2))
            pb = sum((a ^ b).bit_count() <= h for a, b in itertools.combinations(block, 2))
            zc = sum(row.bit_count() <= h for row in core)
            zb = sum(row.bit_count() <= h for row in block)
            assert 0 <= cross <= pc * zb + pb * zc
            assert 2 * cross <= (n + t) * (2 * h + 1) * (h + 1) * core_f * block_f
            checked += 1
        grafts += 1
    return {"grafts": grafts, "mixed_band_checks": checked}


def alignment_checks():
    positive = checked = 0
    for rows in graph_family(5):
        data = anchored_statistics(rows)
        degrees, qn, _, _ = terms(rows)
        if max(degrees) == min(degrees):
            continue
        checked += 1
        margin = Fraction(data["S_alignment"])
        if margin <= 0:
            continue
        sigma = min(margin, Fraction(1, 4))
        rho = Fraction(1, 2) + sigma / 8
        coefficient = Fraction(data["lambda"])
        spread = max(degrees) - min(degrees)
        alpha_size = min(1 - rho, rho * spread / abs(coefficient))
        alpha = alpha_size if coefficient > 0 else -alpha_size
        average = Fraction(sum(degrees), len(rows))
        x = [rho - alpha * (d - average) / spread for d in degrees]
        assert all(0 <= value <= 1 for value in x)
        assert sum(x) == rho * len(rows)
        means = [sum(x[v] for v in range(len(rows)) if row & (1 << v)) for row in rows]
        assert max(means) - min(means) <= Fraction(spread, 2)
        positive += 1
    return {"nonregular_hosts": checked, "positive_alignment_fractional_certificates": positive,
            "rounding_noise": "zero only; no combinatorial halving inferred"}


def main():
    if not __debug__:
        raise RuntimeError("No ejecutar con asserts desactivados")
    witnesses = examples()
    for witness in witnesses:
        print(json.dumps(witness, ensure_ascii=False), flush=True)
    matching = rows_from_edges(8, [(0, 1), (2, 3), (4, 5), (6, 7)])
    moments = [parity_moments(witness["rows"]) for witness in witnesses] + [parity_moments(matching)]
    for moment in moments:
        print(json.dumps(moment), flush=True)
    result = {"examples": witnesses, "parity_moments": moments,
              "exhaustive": exhaustive(), "bands": band_checks(),
              "graft_bands": graft_band_checks(), "alignment_checks": alignment_checks(),
              "gate_independent": False}
    print(json.dumps({"bands": result["bands"], "graft_bands": result["graft_bands"],
                      "alignment_checks": result["alignment_checks"]}), flush=True)
    output = Path(__file__).resolve().parent / "C3_pruebas/resultados/puente_xor.json"
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("IDENTIDADES EXACTAS SIN FALLAS; no prueba ni refuta P_L bajo F chico.", flush=True)


if __name__ == "__main__":
    main()
