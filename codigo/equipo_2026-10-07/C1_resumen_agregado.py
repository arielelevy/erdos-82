"""Resumen exacto del agregado C1; el normalizador nace del conteo por grados."""

from collections import defaultdict
from fractions import Fraction
from math import prod
from pathlib import Path
import json


def product_counts():
    counts = [1]
    output = {1: counts}
    for size, interfaces in ((2, [1, 1]), (4, [1, 2, 1]), (8, [1, 24, 90, 24, 1])):
        squared = [count * count for count in counts]
        counts = [sum(squared[d] * interfaces[degree - d]
                      for d in range(len(squared)) if 0 <= degree - d < len(interfaces))
                  for degree in range(size)]
        output[size] = counts
    assert output[4] == [1, 3, 3, 1]
    assert output[8] == [1, 33, 315, 1051, 1051, 315, 33, 1]
    assert sum(output[8]) == 2800
    return output


def main():
    counts = product_counts()
    groups = defaultdict(list)
    for line in Path("codigo/equipo_2026-10-07/C1_agregado.log").read_text().splitlines():
        if not line.startswith("AGGREGATE "):
            continue
        row = {key: int(value) for key, value in
               (token.split("=", 1) for token in line.split()[1:])}
        n = row["n"]
        assert row["Z2"] == n * (n - 1)
        ratios = {}
        for size in (4, 8):
            expectation = Fraction(prod(range(n - size + 1, n + 1)) * sum(counts[size]),
                                   2 ** (size * (size - 1) // 2))
            ratios[size] = Fraction(row[f"Z{size}"], 1) / expectation
        groups[n].append((row["seed"], ratios))
    assert set(groups) == set(range(8, 25, 2))
    summary = []
    for n, rows in sorted(groups.items()):
        assert sorted(seed for seed, _ in rows) == list(range(1, 33))
        summary.append({"n": n, "samples": len(rows),
                        "zero_Z8": sum(ratios[8] == 0 for _, ratios in rows),
                        "ratio_Z4_mean": float(sum(ratios[4] for _, ratios in rows) / len(rows)),
                        "ratio_Z8_mean": float(sum(ratios[8] for _, ratios in rows) / len(rows)),
                        "ratio_Z8_min": str(min(ratios[8] for _, ratios in rows))})
    result = {"product_counts_by_degree": counts, "summary": summary}
    path = Path("codigo/equipo_2026-10-07/C1_ronda2_resultados/agregado.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
