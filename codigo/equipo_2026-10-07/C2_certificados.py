"""Certificados explícitos XOR; verifica grados desde las filas originales.

Autor C2, sin gate. No optimiza F: devuelve una cota inferior con testigo.
"""

from collections import defaultdict
from itertools import combinations
import json
from pathlib import Path

from C2_renovacion import adjacency, canonical_labels, read_graph, regular_max


def certificate(rows):
    groups = defaultdict(list)
    for vertex, row in enumerate(rows):
        groups[row].append(vertex)
    best = {"anchor": None, "vertices": [], "degree": 0}
    for anchor, anchor_row in enumerate(rows):
        vertices = []
        for row, members in groups.items():
            partner = row ^ anchor_row
            if row >= partner or partner not in groups:
                continue
            if not (anchor_row >> members[0] & 1):
                continue
            other = groups[partner]
            size = min(len(members), len(other))
            vertices.extend(members[:size] + other[:size])
        if len(vertices) <= len(best["vertices"]):
            continue
        mask = sum(1 << vertex for vertex in vertices)
        degrees = [(rows[vertex] & mask).bit_count() for vertex in vertices]
        assert len(set(vertices)) == len(vertices)
        assert anchor not in vertices
        assert degrees == [len(vertices) // 2] * len(vertices)
        best = {"anchor": anchor, "vertices": sorted(vertices), "degree": degrees[0]}
    return best


def triple_counts(rows):
    counts = [0, 0]
    for x, y, z in combinations(range(len(rows)), 3):
        if rows[x] ^ rows[y] ^ rows[z]:
            continue
        edges = [rows[x] >> y & 1, rows[x] >> z & 1, rows[y] >> z & 1]
        assert edges[0] == edges[1] == edges[2]
        counts[edges[0]] += 1
    return counts


def rank_counterexample():
    by_rank = {}
    for code in range(1 << 15):
        rows = adjacency(6, code)
        rank = 2 * canonical_labels(rows)[0]
        counts = triple_counts(rows)
        previous = by_rank.get(rank)
        if previous is not None and previous[1] != counts:
            return {"rank": rank, "examples": [
                {"rows": previous[0], "T0_T1": previous[1], "F": regular_max(previous[0])},
                {"rows": rows, "T0_T1": counts, "F": regular_max(rows)}]}
        by_rank[rank] = (rows, counts)
    raise AssertionError("No se encontró el control de rango vs enumerador")


def main():
    result = {"indexing": "zero_based", "rank_does_not_determine_triples": rank_counterexample(),
              "hosts": []}
    for name in ("j3_m128_d9.txt", "j3_m256_d11.txt"):
        rows = read_graph(Path("codigo") / name)
        witness = certificate(rows)
        result["hosts"].append({"source": name, "n": len(rows),
                                "F_lower": len(witness["vertices"]),
                                "T0_T1": triple_counts(rows), "witness": witness})
    target = Path("codigo/equipo_2026-10-07/C2_resultados/certificados.json")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
