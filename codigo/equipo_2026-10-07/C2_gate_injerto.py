"""Gate C2 de C1 §§3–4. Predicados propios, stdlib y un hilo."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import comb
import json
from pathlib import Path


def graph(n, code):
    rows = [0] * n
    for bit, (a, b) in enumerate(combinations(range(n), 2)):
        if code >> bit & 1:
            rows[a] |= 1 << b
            rows[b] |= 1 << a
    return rows


def profile(rows):
    values = {}
    regular = {}
    for mask in range(1, 1 << len(rows)):
        vertices = [v for v in range(len(rows)) if mask >> v & 1]
        degrees = {(rows[v] & mask).bit_count() for v in vertices}
        if len(degrees) == 1:
            degree = degrees.pop()
            values[degree] = max(values.get(degree, 0), len(vertices))
            regular[mask] = degree
    return values, regular


def hierarchy(rows, regular):
    @lru_cache(None)
    def member(mask):
        size = mask.bit_count()
        if size == 1:
            return True
        if size & (size - 1) or mask not in regular:
            return False
        vertices = [v for v in range(len(rows)) if mask >> v & 1]
        # Fijar el primer vértice en un lado evita bisecciones duplicadas.
        for tail in combinations(vertices[1:], size // 2 - 1):
            left = (1 << vertices[0]) + sum(1 << v for v in tail)
            right = mask ^ left
            if (left in regular and right in regular
                    and regular[left] == regular[right]
                    and member(left) and member(right)):
                return True
        return False
    return max((mask.bit_count() for mask in regular if member(mask)), default=0)


def complement(rows):
    full = (1 << len(rows)) - 1
    return [full ^ (1 << v) ^ row for v, row in enumerate(rows)]


def union(a, b):
    return a + [row << len(a) for row in b]


def interfaces():
    results = []
    for s in range(1, 5):
        equal_rows = 0
        biregular = 0
        for code in range(1 << (s * s)):
            degrees = [((code >> (s * i)) & ((1 << s) - 1)).bit_count()
                       for i in range(s)]
            if len(set(degrees)) != 1:
                continue
            equal_rows += 1
            columns = [sum((code >> (s * i + j)) & 1 for i in range(s))
                       for j in range(s)]
            if columns == [degrees[0]] * s:
                biregular += 1
        row_formula = sum(comb(s, d)**s for d in range(s + 1))
        assert equal_rows == row_formula
        assert biregular <= row_formula <= (s + 1) * comb(s, s // 2)**s
        if s % 2 == 0:
            assert Fraction(comb(s, s // 2), 2**s)**2 <= Fraction(1, s // 2 + 1)
        results.append({"s": s, "biregular": biregular, "equal_rows": equal_rows})
    return results


def loss():
    for h in range(2, 129):
        k = 1 << h
        direct = sum(Fraction(k, 2 * 2**j)
                     * (2**(j - 1) * (j - 1) - (j + 1))
                     for j in range(1, h))
        claimed = Fraction(k * (h - 1) * (h - 2), 8) - Fraction(3 * k, 2)
        assert direct >= claimed
    # Cota condicional normalizada por t, epsilon=1/4; h es log2(t).
    normalized = []
    for h in (16, 64, 128, 256, 512):
        value = 1 + 2 * h + Fraction(1, 1 << h) + Fraction(h.bit_length(), 1 << h)
        value -= Fraction(1, 4) * (Fraction((h - 3) * (h - 4), 8) - Fraction(3, 2))
        normalized.append({"h": h, "conditional_log2_bound_per_t": float(value)})
    return {"h_checked": 127, "normalized_bounds": normalized}


def grafts():
    graphs = 0
    grafts_checked = 0
    dense = [graph(4, 0b011110), graph(8, (1 << 28) - 1)]
    for n in range(1, 5):
        for code in range(1 << (n * (n - 1) // 2)):
            a = graph(n, code)
            pa, ra = profile(a)
            graphs += 1
            ac = complement(a)
            pc, rc = profile(ac)
            assert max(pa.values()) == max(pc.values())
            assert hierarchy(a, ra) == hierarchy(ac, rc)
            for b in dense:
                pb, _ = profile(b)
                merged = union(a, b)
                pm, rm = profile(merged)
                expected = {d: pa.get(d, 0) + pb.get(d, 0) for d in set(pa) | set(pb)}
                assert pm == expected
                largest_a = max(pa.values())
                if all(size < 3 * largest_a for d, size in pb.items() if d < largest_a):
                    for mask, degree in rm.items():
                        on_a = (mask & ((1 << n) - 1)).bit_count()
                        on_b = (mask >> n).bit_count()
                        if on_a and on_b:
                            assert degree < largest_a and on_a + on_b < 4 * largest_a
                grafts_checked += 1
    return {"graphs": graphs, "grafts": grafts_checked}


def sparse_tail():
    checked = 0
    for limit in range(1, 65):
        for s in range(max(2, 3 * limit), 6 * limit + 1):
            mean = Fraction(s * (s - 1), 4)
            ratio = Fraction(s * (limit - 1), 2) / mean
            assert ratio <= Fraction(2, 3)
            assert mean / 18 >= Fraction(s * s, 144)
            assert Fraction(s * s, 144) >= Fraction(limit * limit, 16)
            checked += 1
    return {"pairs_L_s": checked}


def main():
    result = {"interfaces": interfaces(), "loss": loss(),
              "grafts": grafts(), "sparse_tail": sparse_tail(), "violations": 0}
    target = Path("codigo/equipo_2026-10-07/C2_resultados/gate_injerto.json")
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    main()
