"""C2, banda h>0: controla conflicto, bolas Hamming y regular EXACTO."""

from collections import Counter
from itertools import combinations
from math import comb
import json
from pathlib import Path

from C2_T0_quotient import adjacency, exact_arrays, elliptic_quadric


def independent_conflicts(conflicts, h):
    """Coloring degenerado <=2h+1, validado en cada subgrafo residual."""
    remaining = set(range(len(conflicts)))
    order = []
    while remaining:
        v = min(remaining, key=lambda w: len(conflicts[w] & remaining))
        assert len(conflicts[v] & remaining) <= 2 * h
        order.append(v)
        remaining.remove(v)
    colors = {}
    for v in reversed(order):
        blocked = {colors[w] for w in conflicts[v] if w in colors}
        colors[v] = next(c for c in range(2 * h + 1) if c not in blocked)
    classes = Counter(colors.values())
    if not classes:
        return []
    best = max(classes, key=classes.get)
    selected = [v for v, color in colors.items() if color == best]
    assert len(selected) * (2 * h + 1) >= len(conflicts)
    assert all(b not in conflicts[a] for a, b in combinations(selected, 2))
    return selected


def anchor(rows, x, h, pair_edge, f, ball_bound):
    neighbors = [v for v in range(len(rows)) if rows[x] >> v & 1]
    edges = [(a, b) for a, b in combinations(neighbors, 2)
             if ((rows[a] >> b) & 1) == pair_edge
             and (rows[x] ^ rows[a] ^ rows[b]).bit_count() <= h]
    incident = Counter(v for edge in edges for v in edge)
    assert max(incident.values(), default=0) <= ball_bound
    matched = set()
    pairs = []
    for a, b in edges:
        if a not in matched and b not in matched:
            matched.update((a, b))
            pairs.append((a, b))
    assert all(a in matched or b in matched for a, b in edges)
    assert len(edges) <= 2 * len(pairs) * ball_bound
    errors = [rows[x] ^ rows[a] ^ rows[b] for a, b in pairs]
    conflicts = [set() for _ in pairs]
    masks = [(1 << a) | (1 << b) for a, b in pairs]
    for i, error in enumerate(errors):
        assert not (error >> x & 1)
        # P3 tiene sus dos errores internos; se ignoran para otros pares.
        assert (error & masks[i]).bit_count() == 2 * (1 - pair_edge)
        targets = [j for j in range(len(pairs)) if i != j and error & masks[j]]
        assert len(targets) <= h
        for j in targets:
            conflicts[i].add(j)
            conflicts[j].add(i)
    assert sum(map(len, conflicts)) <= 2 * len(pairs) * h
    chosen = independent_conflicts(conflicts, h)
    vertices = [v for i in chosen for v in pairs[i]]
    mask = sum(1 << v for v in vertices)
    degree = len(chosen) - 1 + pair_edge
    assert all((rows[v] & mask).bit_count() == degree for v in vertices)
    assert len(vertices) <= f
    assert 2 * len(pairs) <= (2 * h + 1) * f
    assert len(edges) <= (2 * h + 1) * f * ball_bound
    return len(edges), len(vertices)


def sparse_quotient(rows, x, h, pair_edge, f, ball_bound):
    candidates = [v for v in range(len(rows)) if v != x and not (rows[x] >> v & 1)]
    edges = [(a, b) for a, b in combinations(candidates, 2)
             if ((rows[a] >> b) & 1) == pair_edge
             and (rows[x] ^ rows[a] ^ rows[b]).bit_count() <= h]
    matched = set()
    pairs = []
    for a, b in edges:
        if a not in matched and b not in matched:
            matched.update((a, b))
            pairs.append((a, b))
    assert all(a in matched or b in matched for a, b in edges)
    errors = [rows[x] ^ rows[a] ^ rows[b] for a, b in pairs]
    masks = [(1 << a) | (1 << b) for a, b in pairs]
    conflicts = [set() for _ in pairs]
    for i, error in enumerate(errors):
        for j in range(len(pairs)):
            if i != j and error & masks[j]:
                conflicts[i].add(j)
                conflicts[j].add(i)
    chosen = independent_conflicts(conflicts, h)
    selected = [pairs[i] for i in chosen]
    qrows = [sum(1 << j for j, (c, _) in enumerate(selected)
                 if i != j and rows[a] >> c & 1)
             for i, (a, _) in enumerate(selected)]
    for i, (a, b) in enumerate(selected):
        for j, (c, d) in enumerate(selected):
            if i != j:
                assert ((rows[a] >> c) & 1) == ((rows[a] >> d) & 1)
                assert ((rows[a] >> c) & 1) == ((rows[b] >> c) & 1)
                assert ((rows[a] >> c) & 1) == ((rows[b] >> d) & 1)
    qf, _ = exact_arrays(qrows)
    assert 2 * qf[-1] <= f
    ramsey = comb(2 * (f // 2), f // 2) - 1
    assert len(selected) <= ramsey
    assert len(pairs) <= (2 * h + 1) * ramsey
    assert len(edges) <= 2 * (2 * h + 1) * ramsey * ball_bound
    return len(edges)


def check(rows, f, alpha, omega, max_h):
    n = len(rows)
    profiles = [[0] * (n + 1) for _ in range(4)]
    for triple in combinations(range(n), 3):
        a, b, c = triple
        weight = (rows[a] ^ rows[b] ^ rows[c]).bit_count()
        edge_count = sum((rows[u] >> v) & 1 for u, v in combinations(triple, 2))
        profiles[edge_count][weight] += 1
    certificates = 0
    for h in range(max_h + 1):
        ball_bound = (h + 1) * alpha + h * omega
        assert ball_bound <= (2 * h + 1) * f
        centers = {rows[x] ^ rows[y] for x in range(n) for y in range(x + 1, n)}
        for center in centers:
            inside = [v for v, row in enumerate(rows) if (row ^ center).bit_count() <= h]
            zero = [v for v in inside if not (center >> v & 1)]
            one = [v for v in inside if center >> v & 1]
            zero_mask = sum(1 << v for v in zero)
            one_mask = sum(1 << v for v in one)
            assert all((rows[v] & zero_mask).bit_count() <= h for v in zero)
            assert all(len(one) - 1 - (rows[v] & one_mask).bit_count() <= h - 1 for v in one)
            assert len(zero) <= (h + 1) * alpha
            assert len(one) <= h * omega
            assert len(inside) <= ball_bound
        counts = [0, 0]
        sparse_counts = [0, 0]
        for x in range(n):
            for kind in (0, 1):
                value, size = anchor(rows, x, h, kind, f, ball_bound)
                counts[kind] += value
                certificates += size > 0
                sparse_counts[kind] += sparse_quotient(rows, x, h, kind, f, ball_bound)
        assert counts[0] == sum(profiles[2][:h + 1])
        assert counts[1] == 3 * sum(profiles[3][:h + 1])
        assert sparse_counts[0] == 3 * sum(profiles[0][:h + 1])
        assert sparse_counts[1] == sum(profiles[1][:h + 1])
        assert sum(counts) <= 2 * n * (2 * h + 1) * f * ball_bound
    return {"n": n, "F": f, "alpha": alpha, "omega": omega,
            "max_h": max_h, "profiles_by_edges": profiles,
            "regular_witnesses": certificates}


def main():
    total = 0
    witnesses = 0
    for n in range(1, 7):
        for code in range(1 << (n * (n - 1) // 2)):
            rows = adjacency(n, code)
            f, a = exact_arrays(rows)
            full = (1 << n) - 1
            complement = [full ^ (1 << v) ^ row for v, row in enumerate(rows)]
            _, w = exact_arrays(complement)
            value = check(rows, f[-1], a[-1], w[-1], min(n, 3))
            witnesses += value["regular_witnesses"]
            total += 1
        print(json.dumps({"n": n, "graphs": total, "violations": 0}), flush=True)
    quadric = elliptic_quadric()
    # omega certificado con clique de orden 6 y ausencia de cliques de orden 7.
    rows = quadric["rows"]
    clique = []
    for k in (6, 7):
        exists = next((vertices for vertices in combinations(range(27), k)
                       if all(rows[a] >> b & 1 for a, b in combinations(vertices, 2))), None)
        clique.append(exists)
    assert clique[0] is not None and clique[1] is None
    special = check(rows, 27, 3, 6, 6)
    output = {"exhaustive_graphs": total, "regular_witnesses": witnesses,
              "elliptic_quadric": special, "violations": 0}
    Path("codigo/equipo_2026-10-07/C2_resultados/banda_xor.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"graphs": total, "regular_witnesses": witnesses,
                      "quadric_band_checked": 6, "violations": 0}), flush=True)


if __name__ == "__main__":
    main()
