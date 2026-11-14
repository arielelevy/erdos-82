"""Independent literal audit: reads JSON only; does not import the constructor."""
import json
import sys
from itertools import combinations, product
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def inspect_vectors(rows):
    size, dimension = len(rows), len(rows[0])
    require(all(len(row) == dimension and all(x in (0, 1) for x in row)
                for row in rows), "Invalid binary matrix")
    require(len({tuple(row) for row in rows}) == size, "Repeated row")
    column_sums = [sum(row[i] for row in rows) for i in range(dimension)]
    require(column_sums == [size // 2] * dimension, "Not half balanced")
    pairs = [list(pair) for pair in combinations(range(size), 2)
             if all(rows[pair[0]][i] + rows[pair[1]][i] == 1
                    for i in range(dimension))]
    constant = []
    max_nonconstant_bias_numerator = 0
    for character in product((0, 1), repeat=dimension):
        if not any(character):
            continue
        parity = [sum(a*b for a, b in zip(character, row)) % 2 for row in rows]
        count = sum(parity)
        if count in (0, size):
            constant.append({"Q": [i for i, bit in enumerate(character) if bit],
                             "b": count // size,
                             "obstructs_s2": sum(character) % 2 == 1})
        else:
            max_nonconstant_bias_numerator = max(max_nonconstant_bias_numerator,
                                                abs(size - 2*count))
    return {"size": size, "dimension": dimension, "column_sums": column_sums,
            "balanced_pairs": pairs, "constant_characters": constant,
            "max_nonconstant_bias": [max_nonconstant_bias_numerator, size]}


def inspect_host(document):
    host = document["host"]
    order = host["order"]
    matrix = [[0] * order for _ in range(order)]
    for i, j in host["edges"]:
        require(0 <= i < j < order and matrix[i][j] == 0, "Invalid/repeated edge")
        matrix[i][j] = matrix[j][i] = 1
    degrees = [sum(row) for row in matrix]
    require(order == 26 and degrees == [12] * 26, "Host is not 12-regular")
    previous, outside = host["P"], host["U"]
    require(previous == list(range(10)) and outside == list(range(10, 26)),
            "Wrong partition")
    traces = [[matrix[p][u] for p in previous] for u in outside]
    require(traces == document["eligible_traces"], "Graph/trace mismatch")
    require(all(sum(matrix[p][q] for q in previous) == 4 for p in previous),
            "P is not 4-regular")
    require(all(matrix[p][q] == int(p != q and p % 2 == q % 2)
                for p in previous for q in previous), "P is not the specified 2K5 lift")
    for u in outside:
        require(all(sum(matrix[p][u] for p in block) == 1 for block in host["blocks"]),
                "Ineligible external vertex")
    extensions = [list(pair) for pair in combinations(outside, 2)
                  if all(matrix[p][pair[0]] + matrix[p][pair[1]] == 1 for p in previous)]
    require(not extensions, "Unexpected extension of P")
    result = inspect_vectors(traces)
    require(len(result["constant_characters"]) == 31, "Wrong encoded affine constraints")
    require(not any(item["obstructs_s2"] for item in result["constant_characters"]),
            "An incompatible parity obstruction exists")
    return {"order": order, "edges": len(host["edges"]), "degrees": degrees,
            "extension_pairs": extensions, "encoded": result}


def perfect_pairings(vertices):
    if not vertices:
        yield []
        return
    first = vertices[0]
    for second in vertices[1:]:
        remaining = [x for x in vertices if x not in (first, second)]
        for tail in perfect_pairings(remaining):
            yield [[first, second], *tail]


def uniform_blocks(matrix):
    for pairing in perfect_pairings(list(range(len(matrix)))):
        inside = {matrix[a][b] for a, b in pairing}
        if len(inside) != 1:
            continue
        crosses = []
        for left, right in combinations(pairing, 2):
            crosses.extend(sum(matrix[a][b] for b in right) for a in left)
            crosses.extend(sum(matrix[a][b] for a in left) for b in right)
        if len(set(crosses)) <= 1:
            return True
    return False


def regular_six_controls():
    models = []
    for edges in ([], [(0, 1), (2, 3), (4, 5)],
                  [(i, (i+1) % 6) for i in range(6)],
                  [(i, j) for group in ((0, 1, 2), (3, 4, 5))
                   for i, j in combinations(group, 2)]):
        matrix = [[0] * 6 for _ in range(6)]
        for i, j in edges:
            matrix[i][j] = matrix[j][i] = 1
        models.append(matrix)
        models.append([[int(i != j and not matrix[i][j]) for j in range(6)]
                       for i in range(6)])
    require(all(uniform_blocks(matrix) for matrix in models), "Six-vertex model omitted")
    return {"canonical_models": 8, "all_have_complete_block_decomposition": True}


def main():
    document = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    reports = {name: inspect_vectors(document[name]) for name in ("W5", "W6")}
    for report in reports.values():
        require(not report["balanced_pairs"] and not report["constant_characters"],
                "Literal dichotomy counterexample failed")
    # Positive and obstructed controls verify that the audit can detect both outcomes.
    cube = inspect_vectors(list(product((0, 1), repeat=2)))
    require(len(cube["balanced_pairs"]) == 2, "Full-cube positive control failed")
    parity = inspect_vectors([list(row) for row in product((0, 1), repeat=3)
                              if sum(row) % 2 == 0])
    require(len(parity["constant_characters"]) == 1 and
            parity["constant_characters"][0]["obstructs_s2"], "Parity control failed")
    reports["host"] = inspect_host(document)
    reports["controls"] = {"full_cube_pairs": 2, "even_parity_obstruction": True,
                           "regular_six": regular_six_controls()}
    print(json.dumps(reports, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
