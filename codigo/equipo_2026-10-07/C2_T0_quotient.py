"""C2: pesos T0 y F exacto. Criterio: refutar 6T0<=n alpha² si falla."""

from itertools import combinations
import json
from pathlib import Path
import random


def adjacency(n, code):
    rows = [0] * n
    for bit, (a, b) in enumerate(combinations(range(n), 2)):
        if code >> bit & 1:
            rows[a] |= 1 << b
            rows[b] |= 1 << a
    return rows


def exact_arrays(rows):
    """Máximos F y alpha sobre cada support, mediante DP de subconjuntos."""
    n = len(rows)
    count = 1 << n
    regular = [0] * count
    independent = [0] * count
    for mask in range(1, count):
        rest = mask
        degree = None
        is_regular = True
        while rest:
            bit = rest & -rest
            v = bit.bit_length() - 1
            value = (rows[v] & mask).bit_count()
            if degree is None:
                degree = value
            elif value != degree:
                is_regular = False
                break
            rest ^= bit
        if is_regular:
            regular[mask] = mask.bit_count()
            if degree == 0:
                independent[mask] = mask.bit_count()
    for v in range(n):
        bit = 1 << v
        for mask in range(count):
            if mask & bit:
                previous = mask ^ bit
                regular[mask] = max(regular[mask], regular[previous])
                independent[mask] = max(independent[mask], independent[previous])
    return regular, independent


def triples(rows):
    result = [[], []]
    for a, b, c in combinations(range(len(rows)), 3):
        if rows[a] ^ rows[b] ^ rows[c] == 0:
            kind = (rows[a] >> b) & 1
            assert kind == ((rows[a] >> c) & 1) == ((rows[b] >> c) & 1)
            result[kind].append((a, b, c))
    return result


def quotient_checks(rows, alpha, f):
    groups = {}
    for v, row in enumerate(rows):
        groups.setdefault(row, []).append(v)
    anchored = 0
    for x, rx in enumerate(rows):
        if rx == 0:
            # El ancla de fila cero incluye los pares dentro de su propia clase.
            zero = len(groups[0])
            anchored += sum(len(v) * (len(v) - 1) // 2
                            for row, v in groups.items() if row)
            anchored += (zero - 1) * (zero - 2) // 2
            continue
        pairs = []
        for row, members in groups.items():
            partner = row ^ rx
            if row >= partner or partner not in groups:
                continue
            members = [v for v in members if v != x]
            other = [v for v in groups[partner] if v != x]
            if not members or not other:
                continue
            if (rx >> members[0]) & 1:
                continue
            assert not ((rx >> other[0]) & 1)
            assert x not in members and x not in other
            pairs.append((members, other))
            anchored += len(members) * len(other)
        reps = [a[0] for a, _ in pairs]
        qrows = [sum(1 << j for j, b in enumerate(reps)
                     if (rows[a] >> b) & 1) for a in reps]
        if not qrows:
            continue
        qf, qa = exact_arrays(qrows)
        assert 2 * qf[-1] <= f
        assert 2 * qa[-1] + 1 <= alpha
        # También una clique de quotient es un regular tras blow-up por pares.
        qc = [((1 << len(qrows)) - 1) ^ (1 << v) ^ row
              for v, row in enumerate(qrows)]
        _, qclique = exact_arrays(qc)
        clique_cap = f // 2
        independent_cap = (alpha - 1) // 2
        assert qclique[-1] <= clique_cap
        assert len(qrows) < ramsey_binomial(clique_cap + 1, independent_cap + 1)
    return anchored


def ramsey_binomial(a, b):
    from math import comb
    return comb(a + b - 2, a - 1)


def result(rows, check_quotient=True):
    regular, independent = exact_arrays(rows)
    f, alpha = regular[-1], independent[-1]
    t = triples(rows)
    n = len(rows)
    if check_quotient:
        assert quotient_checks(rows, alpha, f) == 3 * len(t[0])
    return {"n": n, "F": f, "alpha": alpha, "T0": len(t[0]), "T1": len(t[1]),
            "ratio0": 6 * len(t[0]) / (n * alpha**2) if n else 0,
            "ratio_total": 6 * sum(map(len, t)) / (n * f**2) if n else 0}


def symplectic(s):
    q = 1 << s
    labels = [(a, b) for a in range(q) for b in range(q)]
    return [sum(1 << j for j, (c, d) in enumerate(labels)
                if ((a & d).bit_count() + (b & c).bit_count()) % 2)
            for a, b in labels]


def all_supports():
    rows = symplectic(2)
    f, alpha = exact_arrays(rows)
    counted = [[0] * (1 << 16) for _ in range(2)]
    # El XOR debe anularse SOBRE EL SUPPORT del inducido, no sobre el ambient.
    full = (1 << 16) - 1
    for a, b, c in combinations(range(16), 3):
        triple_mask = (1 << a) | (1 << b) | (1 << c)
        residual = rows[a] ^ rows[b] ^ rows[c]
        if residual & triple_mask:
            continue
        kind = (rows[a] >> b) & 1
        free = full ^ residual ^ triple_mask
        extra = free
        while True:
            counted[kind][triple_mask | extra] += 1
            if extra == 0:
                break
            extra = (extra - 1) & free
    # Control de objeto medido, por reconstrucción directa de inducidos.
    for mask in (7, 62, 511, 32767, 65534, 65535):
        selected = [v for v in range(16) if mask >> v & 1]
        induced = [sum(1 << j for j, w in enumerate(selected) if rows[v] >> w & 1)
                   for v in selected]
        actual = result(induced, check_quotient=False)
        assert f[mask] == actual["F"] and alpha[mask] == actual["alpha"]
        assert counted[0][mask] == actual["T0"] and counted[1][mask] == actual["T1"]
    worst = {"ratio0": -1, "ratio_total": -1}
    violations = []
    for mask in range(1, 1 << 16):
        n = mask.bit_count()
        ratios = {"ratio0": 6 * counted[0][mask] / (n * alpha[mask]**2),
                  "ratio_total": 6 * (counted[0][mask] + counted[1][mask]) / (n * f[mask]**2)}
        for name, value in ratios.items():
            if value > worst[name]:
                worst[name] = value
                worst[name + "_witness"] = {"mask": mask, "n": n, "F": f[mask],
                                           "alpha": alpha[mask], "T0": counted[0][mask],
                                           "T1": counted[1][mask]}
        if ratios["ratio0"] > 1 or ratios["ratio_total"] > 1:
            violations.append({"mask": mask, **ratios})
    return {"supports": (1 << 16) - 1, "worst": worst, "violations": violations[:10],
            "violation_count": len(violations)}


def cone_lift(rows):
    """Arbitrary quotient Q; pares con XOR igual a fila de un ancla no aislada."""
    p = len(rows)
    n = 2 * p + 2
    x, probe = 2 * p, 2 * p + 1
    lifted = [0] * n
    for a in range(p):
        for b in range(p):
            if rows[a] >> b & 1:
                for i in (2 * a, 2 * a + 1):
                    lifted[i] |= (1 << (2 * b)) | (1 << (2 * b + 1))
        lifted[2 * a + 1] |= 1 << probe
        lifted[probe] |= 1 << (2 * a + 1)
    lifted[x] |= 1 << probe
    lifted[probe] |= 1 << x
    assert all(lifted[2 * a] ^ lifted[2 * a + 1] == lifted[x] for a in range(p))
    return lifted


def elliptic_quadric():
    """Minus-type quadratic form on F2^6; sólo puntos singulares no cero."""
    labels = []
    for a in range(8):
        for b in range(8):
            quadratic = ((a & b).bit_count() + (a & 1) + (b & 1)) % 2
            if (a or b) and quadratic == 0:
                labels.append((a, b))
    rows = [sum(1 << j for j, (c, d) in enumerate(labels)
                if ((a & d).bit_count() + (b & c).bit_count()) % 2)
            for a, b in labels]
    assert len(rows) == 27
    degrees = [row.bit_count() for row in rows]
    assert degrees == [16] * 27
    independent_three = [vertices for vertices in combinations(range(27), 3)
                         if all(not (rows[a] >> b & 1) for a, b in combinations(vertices, 2))]
    independent_four = [vertices for vertices in combinations(range(27), 4)
                        if all(not (rows[a] >> b & 1) for a, b in combinations(vertices, 2))]
    assert independent_three and not independent_four
    t = triples(rows)
    assert len(t[0]) == 45 and len(t[1]) == 0
    return {"n": 27, "F": 27, "alpha": 3, "degree": 16, "T0": 45, "T1": 0,
            "ratio0": 10 / 9, "rows": rows, "labels": labels,
            "independent_witness": independent_three[0],
            "independent_four_count": len(independent_four)}


def main():
    best = {"ratio0": -1, "ratio_total": -1}
    violations = []
    graphs = 0
    for n in range(1, 7):
        for code in range(1 << (n * (n - 1) // 2)):
            rows = adjacency(n, code)
            measured = result(rows)
            graphs += 1
            for name in best:
                best[name] = max(best[name], measured[name])
            if measured["ratio0"] > 1 or measured["ratio_total"] > 1:
                violations.append({"rows": rows, **measured})
        print(json.dumps({"exhaustive_n": n, "graphs_total": graphs,
                          "violations": len(violations)}), flush=True)
    structured = all_supports()
    print(json.dumps({"all_symplectic_supports": structured}), flush=True)
    rng = random.Random(8207)
    cones = [result(cone_lift(adjacency(6, rng.randrange(1 << 15)))) for _ in range(24)]
    elliptic = elliptic_quadric()
    output = {"exhaustive_graphs": graphs, "best": best,
              "violations": violations[:10], "violation_count": len(violations),
              "symplectic_supports": structured, "cone_lifts": cones,
              "elliptic_quadric_counterexample_alpha_bound": elliptic,
              "criteria": ["6T0<=n alpha²", "6(T0+T1)<=nF²"]}
    Path("codigo/equipo_2026-10-07/C2_resultados/T0_quotient.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"exhaustive": graphs, "best": best, "violations": len(violations),
                      "cone_lifts": len(cones),
                      "cone_max_ratio0": max(x["ratio0"] for x in cones),
                      "elliptic_counterexample": {k: elliptic[k] for k in
                           ("n", "F", "alpha", "degree", "T0", "T1", "ratio0")}}), flush=True)
    # Una violación de la cota candidata NO es un defecto del instrumento.


if __name__ == "__main__":
    main()
