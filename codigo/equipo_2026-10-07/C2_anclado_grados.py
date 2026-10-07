"""C2: P3/K2+aislado ANCLADOS determinan q, por conteo literal."""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path

from C2_T0_quotient import adjacency


def anchored(rows, bands=False):
    n = len(rows)
    degrees = [row.bit_count() for row in rows]
    total_degree = sum(degrees)
    assert total_degree % 2 == 0
    edges = total_degree // 2
    p3, k2, q = [], [], []
    spectra = []
    for x in range(n):
        neighbors = [v for v in range(n) if rows[x] >> v & 1]
        outside = [v for v in range(n) if v != x and not (rows[x] >> v & 1)]
        paths = [(a, b) for a, b in combinations(neighbors, 2) if not (rows[a] >> b & 1)]
        isolated = [(a, b) for a, b in combinations(outside, 2) if rows[a] >> b & 1]
        p3.append(len(paths))
        k2.append(len(isolated))
        direct_numerator = n * sum(degrees[v] for v in neighbors) - total_degree * degrees[x]
        count_numerator = (n * (edges + degrees[x] * (degrees[x] - 1) // 2
                                - len(paths) - len(isolated)) - total_degree * degrees[x])
        assert direct_numerator == count_numerator
        distance_sum = sum((rows[x] ^ row).bit_count() for row in rows)
        assert distance_sum == degrees[x] * (n + 1 - degrees[x]) + 2 * (len(paths) + len(isolated))
        q.append(Fraction(direct_numerator, n))
        if bands:
            profile = [[0] * (n + 1) for _ in range(2)]
            for kind, pairs in enumerate((paths, isolated)):
                for a, b in pairs:
                    profile[kind][(rows[x] ^ rows[a] ^ rows[b]).bit_count()] += 1
            spectra.append(profile)
    output = {"degrees": degrees, "P3_centers": p3, "K2_isolated_anchors": k2,
              "R_vector": [p + k for p, k in zip(p3, k2)], "q": list(map(str, q))}
    if bands:
        degree_mean = Fraction(total_degree, n)
        weights = [Fraction(d) - degree_mean for d in degrees]
        signed_band = []
        for h in range(n + 1):
            value = sum(weights[x] * sum(sum(profile[:h + 1]) for profile in spectra[x])
                        for x in range(n))
            signed_band.append(str(value))
        output["anchor_profiles_P3_K2"] = spectra
        output["signed_band_R"] = signed_band
        output["signed_full_R"] = signed_band[-1]
        output["f_A_f"] = str(sum(weight * value for weight, value in zip(weights, q)))
    return output


def graft_checks():
    checked = 0
    band_checks = 0
    for n in range(1, 5):
        for code in range(1 << (n * (n - 1) // 2)):
            rows = adjacency(n, code)
            old = anchored(rows, bands=True)
            for gadget in ([2, 1], [2, 5, 2]):
                merged = rows + [row << n for row in gadget]
                new = anchored(merged, bands=True)
                added_edges = sum(row.bit_count() for row in gadget) // 2
                weights = [Fraction(d) - Fraction(sum(old["degrees"]), n) for d in old["degrees"]]
                assert new["P3_centers"][:n] == old["P3_centers"]
                assert new["R_vector"][:n] == [value + added_edges for value in old["R_vector"]]
                assert sum(w * r for w, r in zip(weights, new["R_vector"][:n])) == sum(
                    w * r for w, r in zip(weights, old["R_vector"]))
                for x in range(n):
                    for h in range(len(merged) + 1):
                        p_old = sum(old["anchor_profiles_P3_K2"][x][0][:h + 1])
                        k_old = sum(old["anchor_profiles_P3_K2"][x][1][:h + 1])
                        p_new = sum(new["anchor_profiles_P3_K2"][x][0][:h + 1])
                        k_new = sum(new["anchor_profiles_P3_K2"][x][1][:h + 1])
                        correction = sum(old["degrees"][x] + (gadget[a] ^ gadget[b]).bit_count() <= h
                                         for a, b in combinations(range(len(gadget)), 2)
                                         if gadget[a] >> b & 1)
                        assert p_old == p_new and k_new == k_old + correction
                        band_checks += 1
                checked += 1
    return {"grafts": checked, "anchor_bands": band_checks, "violations": 0}


def main():
    source = Path("codigo/equipo_2026-10-07/C3_pruebas/resultados/puente_xor.json")
    examples = json.loads(source.read_text(encoding="utf-8"))["examples"]
    outputs = []
    for example in examples[:2]:
        own = anchored(example["rows"], bands=True)
        assert own["q"] == example["q"]
        own["name"] = example["name"]
        own["rows"] = example["rows"]
        outputs.append(own)
    assert outputs[0]["R_vector"] != outputs[1]["R_vector"]
    assert outputs[0]["signed_full_R"] != outputs[1]["signed_full_R"]
    count = 0
    for n in range(1, 7):
        for code in range(1 << (n * (n - 1) // 2)):
            anchored(adjacency(n, code))
            count += 1
        print(json.dumps({"n": n, "graphs": count, "identity_violations": 0}), flush=True)
    grafts = graft_checks()
    result = {"examples": outputs, "exhaustive_graphs": count, "identity_violations": 0,
              "graft_checks": grafts}
    Path("codigo/equipo_2026-10-07/C2_resultados/anclado_grados.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"examples": outputs, "graphs": count, "graft_checks": grafts}), flush=True)


if __name__ == "__main__":
    main()
