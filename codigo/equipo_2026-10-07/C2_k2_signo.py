"""C2: cota K2 por ancla y signo de extremos; aritmética exacta."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
from C2_T0_quotient import adjacency, exact_arrays
from C2_anclado_grados import anchored


def verify(rows):
    n = len(rows)
    data = anchored(rows)
    degrees, R = data["degrees"], data["R_vector"]
    q = list(map(Fraction, data["q"]))
    D, delta = max(degrees), min(degrees)
    mean = Fraction(sum(degrees), n)
    high = [x for x in range(n) if degrees[x] == D]
    low = [x for x in range(n) if degrees[x] == delta]
    base = (D - delta) * (Fraction(D + delta - 1, 2) - mean)
    qmin = min(q[x] for x in high) - max(q[x] for x in low)
    qmax = max(q[x] for x in high) - min(q[x] for x in low)
    assert qmin == base - max(R[x] for x in high) + min(R[x] for x in low)
    assert qmax == base - min(R[x] for x in high) + max(R[x] for x in low)
    f, a = exact_arrays(rows)
    full = (1 << n) - 1
    comp = [full ^ (1 << v) ^ row for v, row in enumerate(rows)]
    _, w = exact_arrays(comp)
    checks = 0
    for x in range(n):
        outside = [v for v in range(n) if v != x and not (rows[x] >> v & 1)]
        pairs = [(y, z, (rows[x] ^ rows[y] ^ rows[z]).bit_count())
                 for y, z in combinations(outside, 2) if rows[y] >> z & 1]
        for h in range(n + 1):
            edges = [(y, z) for y, z, weight in pairs if weight <= h]
            deg = Counter(v for edge in edges for v in edge)
            B = (h + 1) * a[-1] + h * w[-1]
            for y in outside:
                center = rows[x] ^ rows[y]
                ball = sum((row ^ center).bit_count() <= h for row in rows)
                assert deg[y] <= ball <= B
            assert 2 * len(edges) <= len(outside) * B
            assert 2 * len(edges) <= n * (2 * h + 1) * f[-1]
            if h < 2:
                assert not edges  # Las dos puntas aportan dos errores forzados.
            checks += 1
    return {"q_gap_min": str(qmin), "q_gap_max": str(qmax),
            "degree_base": str(base), "anchor_band_checks": checks}


def main():
    count = checks = 0
    for n in range(1, 7):
        for code in range(1 << (n * (n - 1) // 2)):
            result = verify(adjacency(n, code))
            checks += result["anchor_band_checks"]
            count += 1
        print(json.dumps({"n": n, "graphs": count, "checks": checks}), flush=True)
    source = Path("codigo/equipo_2026-10-07/C3_pruebas/resultados/puente_xor.json")
    examples = json.loads(source.read_text(encoding="utf-8"))["examples"][:2]
    values = [{"name": example["name"], **verify(example["rows"])} for example in examples]
    output = {"graphs": count, "anchor_band_checks": checks,
              "violations": 0, "examples": values}
    Path("codigo/equipo_2026-10-07/C2_resultados/k2_signo.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(output), flush=True)


if __name__ == "__main__":
    main()
