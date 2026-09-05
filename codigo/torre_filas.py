"""Conteo independiente de la torre de RAM a profundidad fija (stdlib, segundos).

No ejecuta ni modifica el DP de Julia. Enumera bits de arboles, verifica las
restricciones del testigo balanceado y lee los logs ya existentes por separado.
Protocolo: documentos/torre_filas_2026-09-04.md.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
from itertools import product
import json
import math
from pathlib import Path
import re


def coefficients(depth):
    row = [1, 1]
    for _ in range(depth):
        sq = [0] + [v * v for v in row] + [0]
        row = [a + b for a, b in zip(sq, sq[1:])]
    return row


def binary_paths(depth):
    if depth == 0:
        return [()]
    paths = []

    def visit(node, path, left):
        if left == 0:
            paths.append(path)
            return
        path = path + (node,)
        if left == 1:
            paths.append(path)
        else:
            visit(2 * node + 1, path, left - 1)
            visit(2 * node + 2, path, left - 1)

    visit(0, (), depth)
    return paths


def rows(paths):
    """Enumeration literal, sin llamar la recurrencia de coeficientes."""
    nbits = max((max(p, default=-1) for p in paths), default=-1) + 1
    for mask in range(1 << nbits):
        sums = [sum((mask >> j) & 1 for j in path) for path in paths]
        for deficit in range(max(sums), min(sums) + 2):
            yield deficit, mask


def enumerate_coefficients(depth):
    counts = [0] * (depth + 2)
    for deficit, _ in rows(binary_paths(depth)):
        counts[deficit] += 1
    return counts


def balanced_moments(paths):
    """Cada tipo de fila se usa una vez. Complementacion equilibra todo."""
    nbits = max(max(p) for p in paths) + 1
    depth = len(paths[0])
    records = list(rows(paths))
    recset = set(records)
    bit_totals = [0] * nbits
    low_totals = [0] * len(paths)
    deficits = 0
    for deficit, mask in records:
        assert (depth + 1 - deficit, ((1 << nbits) - 1) ^ mask) in recset
        deficits += deficit
        for j in range(nbits):
            bit_totals[j] += (mask >> j) & 1
        for j, path in enumerate(paths):
            low = deficit - sum((mask >> v) & 1 for v in path)
            assert low in (0, 1)
            low_totals[j] += low
    count = len(records)
    assert set(bit_totals) == {count // 2}
    assert set(low_totals) == {count // 2}
    assert 2 * deficits == (depth + 1) * count
    # Cada fila anterior se combina con los cuatro pares (A_au,A_bu).
    anchored_count = 4 * count
    anchor_totals = [sum(v for _, _mask in records for ab in product((0, 1), repeat=2)
                         for v in [ab[j]]) for j in (0, 1)]
    assert anchor_totals == [anchored_count // 2] * 2
    return {"bits": nbits, "leaves": len(paths), "row_types": count,
            "with_anchor_bits": anchored_count, "all_columns_half": True,
            "all_leaf_low_counts_half": True}


def boundary_witness():
    # Core de cuatro vertices: P4, a adyacente al extremo 0, b aislado del core.
    edges = {(0, 1), (1, 2), (2, 3)}
    abit, bbit = [1, 0, 0, 0], [0, 0, 0, 0]
    q, pa, pb = 1, 0, 1
    deg = [sum(u in e for e in edges) for u in range(4)]
    total = [deg[u] + abit[u] + bbit[u] for u in range(4)]
    assert sum(abit) == q - pa and sum(bbit) == q - pb
    assert all(v in (q, q + 1) for v in total)
    assert total.count(q) == q + 1 - pa - pb
    return {"k_suffix": 4, "q_suffix": q, "pa": pa, "pb": pb,
            "D_suffix": total, "anchor_degrees": [sum(abit), sum(bbit)]}


def chain_witness():
    # Q3 es 3-regular; anclas disjuntas de tamanos 3 y 2.
    k = 8
    edges = {(u, v) for u in range(k) for v in range(u + 1, k)
             if (u ^ v).bit_count() == 1}
    abit = [int(u < 3) for u in range(k)]
    bbit = [int(3 <= u < 5) for u in range(k)]
    q, pa, pb = 3, 0, 1
    deg = [sum(u in e for e in edges) for u in range(k)]
    total = [deg[u] + abit[u] + bbit[u] for u in range(k)]
    assert deg == [3] * k
    assert sum(abit) == q - pa and sum(bbit) == q - pb
    assert all(v in (q, q + 1) for v in total)
    assert total.count(q) == q + 1 - pa - pb
    return {"k_suffix": k, "q_suffix": q, "pa": pa, "pb": pb,
            "D_suffix": total, "anchor_degrees": [sum(abit), sum(bbit)]}


def chain_check():
    table = []
    for depth in range(13):
        row = [math.comb(depth + 1, j) for j in range(depth + 2)]
        if depth <= 8:
            literal = [0] * (depth + 2)
            for deficit, _ in rows([tuple(range(depth))]):
                literal[deficit] += 1
            assert literal == row
        base = Fraction((depth + 3) * math.comb(2 * depth + 2, depth + 1),
                        4 ** (depth + 1))
        assert base == Fraction((depth + 3) * sum(v * v for v in row), sum(row) ** 2)
        exponent = (1 + math.log2(base)) / 2
        table.append({"d": depth, "B": str(base), "X_candidate": exponent,
                      "c_threshold": 1 / (2 * exponent)})
    depth = 7
    paths = [(0,) + tuple(range(1, depth + 1)),
             (0,) + tuple(range(depth + 1, 2 * depth + 1))]
    balance = balanced_moments(paths)
    assert balance["row_types"] == 2 * math.comb(16, 8)
    return {"table": table, "two_tails_d7": balance, "boundary": chain_witness(),
            "n_period_lower_bound": math.lcm(4 * (depth + 3), balance["with_anchor_bits"])}


def log_comparisons(directory):
    selected = {}
    for path in sorted(directory.glob("*.log")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        for block in re.split(r"\n(?==== k=)", raw):
            header = re.search(r"=== k=(\d+)\s+rebanada \(q,pa,pb\)=\((\d+),(\d+),(\d+)\)\s+ab=(\w+)", block)
            tower = re.search(r"TORRE de momentos.*?\n(.*?)\n\s*torre: peor", block, re.S)
            if not header or not tower:
                continue
            k, q, pa, pb = map(int, header.groups()[:4])
            ab = header.group(5) == "true"
            # No mezclar rebanadas o variantes. Tomar las centrales como comparacion.
            if abs(q - k / 2) > 1 or (ab and (pa, pb) != (0, 1)):
                continue
            for line in tower.group(1).splitlines():
                match = re.match(r"\s+(\d+)\s+(\d+)\s+(-?[\d.]+)\s+(-?[\d.]+)", line)
                if not match:
                    continue
                ell, depth = map(int, match.groups()[:2])
                if depth > 4:
                    continue
                log_r = float(match.group(3))
                coeff = coefficients(depth)
                base = Fraction((depth + 3) * sum(x * x for x in coeff), sum(coeff) ** 2)
                kappa = math.log2(base)
                key = (ab, k, q, pa, pb, depth)
                selected[key] = {"ab": ab, "k": k, "q": q, "pa": pa, "pb": pb,
                                 "d": depth, "log2_R": log_r,
                                 "x_corrected": (ell + (2 if ab else 0) + log_r) / (2 * k),
                                 "residual_over_log2_k": (log_r - ell * kappa) / math.log2(k),
                                 "source": path.name}
    return [selected[key] for key in sorted(selected)]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    table = []
    checked = 0
    for depth in range(5):
        exact = enumerate_coefficients(depth)
        coeff = coefficients(depth)
        assert exact == coeff, (depth, exact, coeff)
        checked += len(coeff)
        base = Fraction((depth + 3) * sum(x * x for x in coeff), sum(coeff) ** 2)
        exponent = (1 + math.log2(base)) / 2
        table.append({"d": depth, "coefficients": coeff, "B": str(base),
                      "X_candidate": exponent, "c_threshold": 1 / (2 * exponent)})
    assert Fraction(table[0]["B"]) == Fraction(3, 2)
    a_paths = [(0,) + tuple(j + 1 for j in p) for p in binary_paths(3)]
    a_balance = balanced_moments(a_paths)
    b_balance = balanced_moments(binary_paths(4))
    assert a_balance["row_types"] == 2 * sum(coefficients(3))
    assert b_balance["row_types"] == 2 * sum(v * v for v in coefficients(3))
    period = math.lcm(24, a_balance["with_anchor_bits"], b_balance["with_anchor_bits"])
    one_sided_period = math.lcm(24, b_balance["with_anchor_bits"])
    report = {"status": "Exact row identities; graph transport requires the mathematical note",
              "coefficient_checks": checked, "coefficient_failures": 0, "table": table,
              "a_d3": a_balance, "b_d3": b_balance, "boundary": boundary_witness(),
              "n_period_for_two_sided_sandwich": period,
              "n_period_for_lower_bound": one_sided_period,
              "chain": chain_check(),
              "T2_cutoff": 1 / (2 * 0.5224), "T1_cutoff": 1 / (2 * 0.5356),
              "log_comparisons": log_comparisons(Path(__file__).parent / "resultados_funsearch" / "iteracion_mw")}
    print(json.dumps({k: v for k, v in report.items() if k != "log_comparisons"}, indent=2), flush=True)
    for ab in (False, True):
        series = [r for r in report["log_comparisons"] if r["ab"] == ab and r["d"] == 3]
        print("d=3 existing DP, ab=%s:" % ab, flush=True)
        for row in series:
            print("  k={k:2d} q={q:2d} x={x_corrected:.5f} residual/log2k={residual_over_log2_k:.4f} [{source}]".format(**row), flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
