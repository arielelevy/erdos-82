"""Controles exactos de la reducción por spread; no prueban #82.

Un hilo, sin dependencias externas. Oráculos escritos antes de la corrida:
complemento, herencia, cono/aislado, dilución con join y casos de borde.
"""

import argparse
import itertools
import json
import math
from pathlib import Path


def adjacency(n, edge_mask):
    rows = [0] * n
    for bit, (u, v) in enumerate(itertools.combinations(range(n), 2)):
        if edge_mask & (1 << bit):
            rows[u] |= 1 << v
            rows[v] |= 1 << u
    return rows


def complement(rows):
    full = (1 << len(rows)) - 1
    return [full ^ row ^ (1 << u) for u, row in enumerate(rows)]


def statistics(rows):
    """Todos los inducidos NO VACÍOS: tamaño, spread y grado mínimo."""
    stats = [(0, 0, 0)]
    for mask in range(1, 1 << len(rows)):
        degrees = [
            (row & mask).bit_count()
            for u, row in enumerate(rows) if mask & (1 << u)
        ]
        stats.append((len(degrees), max(degrees) - min(degrees), min(degrees)))
    return stats


def maxima(stats, spread):
    return max((size, mask) for mask, (size, width, _) in enumerate(stats)
               if mask and width <= spread)


def verify(rows):
    stats = statistics(rows)
    reverse = statistics(complement(rows))
    n, spread, _ = stats[-1]
    f, regular = maxima(stats, 0)
    b1, terminal = maxima(stats, 1)
    step, step_mask = maxima(stats, spread // 2)
    assert [(a, b) for a, b, _ in stats] == [(a, b) for a, b, _ in reverse]
    assert f <= b1 <= n
    assert stats[regular][1] == 0 and stats[terminal][1] <= 1
    assert stats[step_mask][1] <= spread // 2
    return {"n": n, "spread": spread, "F": f, "B1": b1,
            "halving": step, "regular_mask": regular,
            "terminal_mask": terminal, "step_mask": step_mask}


def padding(rows, universal):
    n = len(rows)
    return [row | ((1 << n) if universal else 0) for row in rows] + [
        (1 << n) - 1 if universal else 0]


def dilute_join(rows):
    """G disjoint_union (G join G), con tres copias de orden n."""
    n = len(rows)
    first = ((1 << n) - 1) << n
    second = first << n
    return rows + [(row << n) | second for row in rows] + [
        (row << (2 * n)) | first for row in rows]


def transformations(max_n):
    checked = 0
    for n in range(1, max_n + 1):
        for edge_mask in range(1 << (n * (n - 1) // 2)):
            rows = adjacency(n, edge_mask)
            original = statistics(rows)
            f = maxima(original, 0)[0]
            iso = statistics(padding(rows, False))
            cone = statistics(padding(rows, True))
            assert maxima(iso, 0)[0] <= f + 1
            assert maxima(cone, 0)[0] <= f + 1
            assert max(iso[-1][1], cone[-1][1]) * 2 >= n - 1
            joined = statistics(dilute_join(rows))
            assert maxima(joined, 0)[0] <= 3 * f
            assert joined[-1][1] == n + original[-1][1]
            checked += 1
    return {"graphs": checked, "max_source_n": max_n, "max_transformed_n": 3 * max_n}


def new_summary(n):
    return {"n": n, "graphs": 0, "F_min": n, "spread1_graphs": 0,
                   "spread1_F_min": n, "min_halving_retention": 1.0,
                   "min_halving_witness": None,
                   "classes": {str(k): {"graphs": 0, "steps": 0,
                                        "min_retention": None} for k in (1, 1.5, 2)}}


def update_classes(summary, result):
    for label, group in summary["classes"].items():
        if result["F"] > float(label) * math.log2(result["n"]):
            continue
        group["graphs"] += 1
        if result["spread"] > 1:
            group["steps"] += 1
            retention = result["halving"] / result["n"]
            old = group["min_retention"]
            group["min_retention"] = retention if old is None else min(old, retention)


def update_summary(summary, edge_mask, result):
    summary["graphs"] += 1
    summary["F_min"] = min(summary["F_min"], result["F"])
    if result["spread"] <= 1:
        summary["spread1_graphs"] += 1
        summary["spread1_F_min"] = min(summary["spread1_F_min"], result["F"])
    retention = result["halving"] / result["n"]
    if result["spread"] > 1 and retention < summary["min_halving_retention"]:
        summary["min_halving_retention"] = retention
        summary["min_halving_witness"] = {"edge_mask": edge_mask, **result}
    update_classes(summary, result)


def exhaustive(max_n):
    summaries = []
    for n in range(1, max_n + 1):
        summary = new_summary(n)
        for edge_mask in range(1 << (n * (n - 1) // 2)):
            result = verify(adjacency(n, edge_mask))
            update_summary(summary, edge_mask, result)
        summaries.append(summary)
        print(json.dumps(summary, ensure_ascii=False), flush=True)
    return summaries


def budgets():
    """Recurrencia escalar adversarial; no se la presenta como un grafo."""
    data = []
    for gamma in (0.5, 2 / 3, 1.0):
        for coefficient in (0.5, 1.0, 2.0):
            for log_n in (100, 1000, 10000, 100000):
                rho = (1 + coefficient * math.log(log_n) / log_n) / 2
                steps = math.ceil(log_n / math.log(2))
                log_m = log_n + steps * math.log(rho)
                assert 0 < rho < 1
                expected = coefficient / math.log(2)
                data.append({"gamma": gamma, "coefficient": coefficient,
                             "log_n": log_n, "log_M": log_m,
                             "log_endgame_over_log_n": gamma * log_m - math.log(log_n),
                             "limit_logM_over_loglogn": expected})
    # Control exacto de borde crítico y de la constante heredada.
    for n in (16, 256, 65536):
        steps = math.ceil(math.log2(n))
        assert n * (0.5 ** steps) == 1
    # Contraejemplo REAL a heredar el mismo K=1,6: K4 union 2K1.
    rows = [14, 13, 11, 7, 0, 0]
    assert verify(rows)["F"] == 4 <= 1.6 * math.log2(6)
    assert verify(rows[:4])["F"] == 4 > 1.6 * math.log2(4)
    return data


def truth():
    empty = statistics(adjacency(4, 0))
    clique = statistics(adjacency(4, 63))
    assert maxima(empty, 0)[0] == 4 and maxima(clique, 0)[0] == 4
    cycle = [10, 5, 10, 5]
    assert statistics(cycle)[-1] == (4, 0, 2)
    # P4 tiene spread 1 y F=2; P3 tiene spread 1 y F=2.
    path4 = [2, 5, 10, 4]
    assert verify(path4)["F"] == 2 and verify(path4)["B1"] == 4
    path3 = [2, 5, 2]
    assert verify(path3)["F"] == 2 and verify(path3)["B1"] == 3
    return {"anchors": 5, "failures": 0}


def main():
    if not __debug__:
        raise RuntimeError("No ejecutar con -O: desactiva los controles exactos")
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, default=6)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--only-anchors", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.max_n <= 6:
        parser.error("--max-n debe estar entre 1 y 6: límite prefijado de esta corrida")
    result = {"anchors": truth(), "budgets": budgets()}
    if not args.only_anchors:
        result["exhaustive"] = exhaustive(args.max_n)
        result["transformations"] = transformations(min(args.max_n, 4))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("CONTROLES EXACTOS: cero fallas; no es PASS de la compuerta ni prueba asintótica.", flush=True)


if __name__ == "__main__":
    main()
