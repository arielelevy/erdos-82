"""Control C2 desde la definición de ternas, sin importar el instrumento anterior."""

from itertools import combinations
import json


def verify(n, code):
    edges = [[0] * n for _ in range(n)]
    for bit, (a, b) in enumerate(combinations(range(n), 2)):
        edges[a][b] = edges[b][a] = (code >> bit) & 1
    rows = [tuple(row) for row in edges]
    largest = 0
    for mask in range(1 << n):
        vertices = [v for v in range(n) if mask >> v & 1]
        degrees = [sum(edges[v][w] for w in vertices) for v in vertices]
        if len(set(degrees)) <= 1:
            largest = max(largest, len(vertices))
    triples = [triple for triple in combinations(range(n), 3)
               if all(sum(edges[v][w] for v in triple) % 2 == 0 for w in range(n))]
    counts = [0, 0]
    for triple in triples:
        values = {edges[a][b] for a, b in combinations(triple, 2)}
        assert len(values) == 1
        counts[values.pop()] += 1
    for anchor in range(n):
        for kind in (0, 1):
            # Un representante por clase y por pareja; sin selección por máscara XOR.
            pairs = []
            seen = set()
            for triple in triples:
                if anchor not in triple:
                    continue
                a, b = [v for v in triple if v != anchor]
                if edges[anchor][a] != kind:
                    continue
                key = frozenset((rows[a], rows[b]))
                if key in seen or len(key) != 2:
                    continue
                seen.add(key)
                pairs.append((a, b))
            vertices = [v for pair in pairs for v in pair]
            assert len(vertices) == len(set(vertices))
            if kind == 1:
                assert all(sum(edges[v][w] for w in vertices) == len(pairs)
                           for v in vertices)
            else:
                # Dos twins por clase en la unión: el quotient no tiene que ser regular.
                assert all(all(edges[a][w] == edges[b][w] for w in vertices)
                           for a, b in pairs)
    assert 6 * counts[1] <= n * largest**2
    if len(set(rows)) == n:
        assert 6 * counts[1] <= n * largest
    return counts


def main():
    total = 0
    counts = [0, 0]
    for n in range(1, 7):
        graphs = 1 << (n * (n - 1) // 2)
        for code in range(graphs):
            result = verify(n, code)
            counts = [a + b for a, b in zip(counts, result)]
        total += graphs
        print(json.dumps({"n": n, "graphs": graphs, "violations": 0}), flush=True)
    print(json.dumps({"graphs": total, "T0_T1_total": counts, "violations": 0}), flush=True)


if __name__ == "__main__":
    main()
