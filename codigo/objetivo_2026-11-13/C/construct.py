"""Construct fixed C certificates. Execute only in erdos3, never locally."""
import json
import sys
from itertools import combinations
from pathlib import Path


def affine_rank(words, dimension):
    basis = {}
    for word in words[1:]:
        vector = word ^ words[0]
        while vector:
            pivot = vector.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = vector
                break
            vector ^= basis[pivot]
    assert all(pivot < dimension for pivot in basis)
    return len(basis)


def certificate(words, dimension):
    mask = (1 << dimension) - 1
    assert len(set(words)) == len(words)
    assert all((word ^ mask) not in words for word in words)
    assert all(sum((word >> i) & 1 for word in words) * 2 == len(words)
               for i in range(dimension))
    assert affine_rank(words, dimension) == dimension
    return [[(word >> i) & 1 for i in range(dimension)] for word in words]


def block_host(vectors):
    edges = set()
    # P consists of two cliques on the even and odd labels.
    for i, j in combinations(range(10), 2):
        if i % 2 == j % 2:
            edges.add((i, j))
    # U is the 7-regular circulant on 16 vertices, in numeric word order.
    for u in range(16):
        for step in (1, 2, 3, 8, 13, 14, 15):
            edges.add(tuple(sorted((10 + u, 10 + (u + step) % 16))))
    for u, vector in enumerate(vectors):
        for i, bit in enumerate(vector):
            edges.add((2 * i + (1 - bit), 10 + u))
    degree = [0] * 26
    for i, j in edges:
        degree[i] += 1
        degree[j] += 1
    assert degree == [12] * 26
    return {"order": 26, "edges": sorted(edges), "P": list(range(10)),
            "U": list(range(10, 26)), "blocks": [[2*i, 2*i+1] for i in range(5)]}


def main():
    switched = {0, 3, 29, 30}
    even = {word for word in range(32) if word.bit_count() % 2 == 0}
    words = sorted((even - switched) | {word ^ 31 for word in switched})
    vectors = certificate(words, 5)
    extended = sorted(word | (bit << 5) for word in words for bit in (0, 1))
    vectors6 = certificate(extended, 6)
    encoded = [[entry for bit in row for entry in (bit, 1-bit)] for row in vectors]
    document = {"version": 1, "bit_order": "least significant coordinate first",
                "W5": vectors, "W6": vectors6, "eligible_traces": encoded,
                "host": block_host(vectors)}
    Path(sys.argv[1]).write_text(json.dumps(document, sort_keys=True,
                                          separators=(",", ":")) + "\n", encoding="utf-8")
    print(json.dumps({"affine_ranks": [5, 6], "sizes": [16, 32],
                      "host_order": 26, "host_degree": 12}))


if __name__ == "__main__":
    main()
