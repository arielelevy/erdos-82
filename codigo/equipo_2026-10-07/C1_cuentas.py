"""C1: cuentas reproducibles y resumen del log exacto, sin gate.

Corte previo: discrepancia de conteo detiene; el costo asintótico no se
infere de la grilla finita. Sólo lee C1_gnp.log y verifica identidades.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, log2
from pathlib import Path
import json


def interface_controls():
    results = []
    for size in range(1, 5):
        counts = Counter()
        for entries in product((0, 1), repeat=size * size):
            rows = [sum(entries[i * size:(i + 1) * size]) for i in range(size)]
            cols = [sum(entries[j::size]) for j in range(size)]
            if len(set(rows + cols)) == 1:
                counts[rows[0]] += 1
        actual = Fraction(sum(counts.values()), 2 ** (size * size))
        row_bound = sum(Fraction(comb(size, degree), 2 ** size) ** size
                        for degree in range(size + 1))
        assert actual <= row_bound
        maximum_bound = (size + 1) * Fraction(comb(size, size // 2), 2 ** size) ** size
        assert row_bound <= maximum_bound
        # Cota elemental de la nota previa; verificar sin raíz ni floats.
        assert Fraction(comb(size, size // 2), 2 ** size) ** 2 <= Fraction(1, size // 2 + 1)
        results.append({"size": size, "B_by_degree": dict(counts),
                        "interface_probability": str(actual), "row_bound": str(row_bound)})
    return results


def hierarchy_loss_controls():
    results = []
    for height in range(2, 65):
        size = 1 << height
        # log2(q_s) <= log2(s+1) - (s/2)log2(s/2+1).
        loss = sum(Fraction(size, 2 * (1 << level)) *
                   (Fraction(1 << level, 2) * (level - 1) - (level + 1))
                   for level in range(1, height))
        coarse = Fraction(size * (height - 1) * (height - 2), 8) - Fraction(3 * size, 2)
        assert loss >= coarse
        results.append({"height": height, "size": size,
                        "loss_lower_bits": str(coarse),
                        "condition_and_tree_budget_bits": size * log2(size) * 2 + size})
    return results


def summarize():
    groups = defaultdict(list)
    for line in Path("codigo/equipo_2026-10-07/C1_gnp.log").read_text().splitlines():
        if not line.startswith("GNP "):
            continue
        fields = dict(token.split("=", 1) for token in line.split()[1:])
        row = {name: int(fields[name]) for name in ("n", "seed", "F", "FH", "Fpow2", "FB", "FBpow2")}
        assert row["FH"] <= row["Fpow2"] <= row["F"]
        assert row["FH"] <= row["FBpow2"] <= row["FB"] <= row["F"]
        groups[row["n"]].append(row)
    assert set(groups) == set(range(8, 25, 2))
    output = []
    for size, rows in sorted(groups.items()):
        assert sorted(row["seed"] for row in rows) == list(range(1, 33))
        output.append({"n": size, "samples": len(rows),
                       "F_range": [min(row["F"] for row in rows), max(row["F"] for row in rows)],
                       "FH_counts": dict(Counter(row["FH"] for row in rows)),
                       "hierarchy_loss_beyond_rounding": sum(row["FH"] < row["Fpow2"] for row in rows),
                       "first_split_loss_beyond_rounding": sum(row["FBpow2"] < row["Fpow2"] for row in rows),
                       "max_F_over_FH": str(max(Fraction(row["F"], row["FH"]) for row in rows))})
    return output


def main():
    result = {"interfaces": interface_controls(), "hierarchy_loss": hierarchy_loss_controls(),
              "gnp_exact": summarize()}
    target = Path("codigo/equipo_2026-10-07/C1_resultados/cuentas.json")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"interfaces": result["interfaces"], "gnp_exact": result["gnp_exact"],
                      "hierarchy_identity_controls": len(result["hierarchy_loss"])}), flush=True)


if __name__ == "__main__":
    main()
