"""Controles exactos de renovación C2; stdlib, un hilo, sin solver.

Criterios previos: reconstrucción bilineal y color independiente para todos
los grafos n<=6; spread completo GF(2^s) para s<=5; controles locales
P3/C4 y dilución. Cada violación termina con AssertionError (salida no cero).
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import time


def adjacency(n, edge_mask):
    rows = [0] * n
    for bit, (i, j) in enumerate(combinations(range(n), 2)):
        if edge_mask >> bit & 1:
            rows[i] |= 1 << j
            rows[j] |= 1 << i
    return rows


def canonical_labels(rows):
    """Schur alternante: A=XY^t+YX^t, con pivotes por pares."""
    residual = rows.copy()
    x = [0] * len(rows)
    y = [0] * len(rows)
    s = 0
    while any(residual):
        i = next(i for i, row in enumerate(residual) if row)
        j = (residual[i] & -residual[i]).bit_length() - 1
        ci = [(row >> i) & 1 for row in residual]
        cj = [(row >> j) & 1 for row in residual]
        pivot_i, pivot_j = residual[i], residual[j]
        for v in range(len(rows)):
            x[v] |= cj[v] << s
            y[v] |= ci[v] << s
            residual[v] ^= (pivot_i if cj[v] else 0) ^ (pivot_j if ci[v] else 0)
        s += 1
    return s, x, y


def multiply(a, b, modulus, s):
    answer = 0
    while b:
        if b & 1:
            answer ^= a
        b >>= 1
        a <<= 1
        if a >> s:
            a ^= modulus
    return answer


def trace(a, modulus, s):
    answer = 0
    for _ in range(s):
        answer ^= a
        a = multiply(a, a, modulus, s)
    assert answer in (0, 1)
    return answer


def field_data(s):
    # Polinomios irreducibles; la matriz de traza se verifica debajo.
    modulus = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101}[s]
    q = 1 << s
    dual = []
    for j in range(s):
        candidates = [a for a in range(q) if all(
            trace(multiply(1 << i, a, modulus, s), modulus, s) == (i == j)
            for i in range(s))]
        assert len(candidates) == 1
        dual.append(candidates[0])
    inverses = {a: next(b for b in range(1, q) if multiply(a, b, modulus, s) == 1)
                for a in range(1, q)}
    return modulus, dual, inverses


FIELDS = {s: field_data(s) for s in range(1, 6)}


def colors(rows):
    s, x, y = canonical_labels(rows)
    if s == 0:
        return 0, [0] * len(rows), x, y
    modulus, dual, inverses = FIELDS[s]
    classes = []
    for a, b in zip(x, y):
        field_b = 0
        for i, d in enumerate(dual):
            if b >> i & 1:
                field_b ^= d
        classes.append(multiply(field_b, inverses[a], modulus, s) if a else (1 << s))
    return s, classes, x, y


def verify_graph(rows):
    s, classes, x, y = colors(rows)
    for i, j in combinations(range(len(rows)), 2):
        edge = rows[i] >> j & 1
        assert edge == ((x[i] & y[j]).bit_count() + (y[i] & x[j]).bit_count()) % 2
        assert classes[i] != classes[j] or edge == 0
    counts = Counter(classes)
    assert len(counts) <= (1 << s) + 1
    largest = max(counts.values()) if rows else 0
    assert largest * ((1 << s) + 1) >= len(rows)
    return {"n": len(rows), "rank": 2 * s, "colors": len(counts), "independent_witness": largest}


def regular_max(rows):
    best = 0
    for mask in range(1 << len(rows)):
        if mask.bit_count() <= best:
            continue
        degrees = [(row & mask).bit_count() for i, row in enumerate(rows) if mask >> i & 1]
        if len(set(degrees)) <= 1:
            best = mask.bit_count()
    return best


def xor_clique_assembly(rows):
    groups = {}
    for i, row in enumerate(rows):
        groups.setdefault(row, []).append(i)
    anchored_pairs = 0
    best = 0
    for anchor, anchor_row in enumerate(rows):
        selected = []
        for row, vertices in groups.items():
            partner = row ^ anchor_row
            if row >= partner or partner not in groups:
                continue
            if not (rows[anchor] >> vertices[0] & 1):
                continue
            other = groups[partner]
            assert rows[anchor] >> other[0] & 1
            anchored_pairs += len(vertices) * len(other)
            count = min(len(vertices), len(other))
            selected.extend(vertices[:count])
            selected.extend(other[:count])
        mask = sum(1 << v for v in selected)
        assert all((rows[v] & mask).bit_count() == len(selected) // 2 for v in selected)
        best = max(best, len(selected))
    assert anchored_pairs % 3 == 0
    return anchored_pairs // 3, best


def symplectic_graph(s):
    q = 1 << s
    labels = [(x, y) for x in range(q) for y in range(q)]
    return [sum(1 << j for j, (u, v) in enumerate(labels)
                if ((x & v).bit_count() + (y & u).bit_count()) % 2)
            for x, y in labels]


def read_graph(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    n = int(lines[0])
    assert len(lines) == n + 1
    assert all(len(row) == n and set(row) <= {"0", "1"} for row in lines[1:])
    rows = [sum(1 << j for j, char in enumerate(row) if char == "1") for row in lines[1:]]
    assert all(rows[i] >> i & 1 == 0 for i in range(n))
    assert all((rows[i] >> j & 1) == (rows[j] >> i & 1) for i, j in combinations(range(n), 2))
    return rows


def exhaustive():
    total = 0
    for n in range(1, 7):
        count = 1 << (n * (n - 1) // 2)
        for mask in range(count):
            rows = adjacency(n, mask)
            verify_graph(rows)
            triples, witness = xor_clique_assembly(rows)
            f = regular_max(rows)
            assert witness <= f and 6 * triples <= n * f * f
            if len(set(rows)) == n:
                assert 6 * triples <= n * f
            brute_triples = sum(rows[i] ^ rows[j] ^ rows[k] == 0
                                and (rows[i] >> j & 1)
                                for i, j, k in combinations(range(n), 3))
            assert triples == brute_triples
        total += count
        print(json.dumps({"exhaustive_n": n, "graphs": count, "violations": 0}), flush=True)
    return {"graphs": total, "violations": 0}


def structural():
    examples = []
    for s in range(1, 6):
        rows = symplectic_graph(s)
        result = verify_graph(rows)
        result["xor_clique_triples"], result["regular_assembly_witness"] = xor_clique_assembly(rows)
        examples.append(result)
    for filename in ("j3_m128_d9.txt", "j3_m256_d11.txt"):
        rows = read_graph(Path("codigo") / filename)
        result = verify_graph(rows)
        result["xor_clique_triples"], result["regular_assembly_witness"] = xor_clique_assembly(rows)
        result["source"] = filename
        examples.append(result)
    print(json.dumps({"structural": examples}), flush=True)
    return examples


def local():
    # P3: máximo global exacto del QP para c>0. La derivada se anula
    # y la parte cuadrática tangente es -c*(u-v)^2/2-(3c+4)*(u+v)^2/2.
    qp = []
    for c in (Fraction(1, 100), Fraction(1), Fraction(10), Fraction(100)):
        a, b = (c + 1) / (3 * c + 4), (c + 2) / (3 * c + 4)
        assert 2 * a + b == 1 and a > 0 and b > a
        assert b - c * a == 2 * a - c * b
        qp.append({"c": str(c), "weights": [str(a), str(b), str(a)], "regular_support": False})
    # Normalizar la varianza rompe el umbral <1: P3 tiene grados (1,2,1).
    variance = sum((Fraction(d) - Fraction(4, 3)) ** 2 for d in (1, 2, 1)) / 3
    assert variance == Fraction(2, 9)
    # C4: los coeficientes de R_G tienen un hueco interno en tamaño 3.
    c4 = [0b1010, 0b0101, 0b1010, 0b0101]
    coefficients = [0] * 5
    for mask in range(16):
        degrees = [(row & mask).bit_count() for i, row in enumerate(c4) if mask >> i & 1]
        if len(set(degrees)) <= 1:
            coefficients[mask.bit_count()] += 1
    assert coefficients == [1, 4, 6, 0, 1]
    result = {"P3_QP": qp, "P3_variance": str(variance), "C4_regular_coefficients": coefficients}
    print(json.dumps(result), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("case", choices=("exhaustive", "structural", "local"))
    args = parser.parse_args()
    started = time.monotonic()
    result = {"exhaustive": exhaustive, "structural": structural, "local": local}[args.case]()
    print(json.dumps({"case": args.case, "result": result, "elapsed_seconds": time.monotonic() - started}), flush=True)


if __name__ == "__main__":
    main()
