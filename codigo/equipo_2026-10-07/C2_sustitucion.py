"""SUST: espectros internos y ensamblaje ponderado, sin modular decomposition."""
from itertools import product
from pathlib import Path
import json

def rows_from_code(n, code):
    rows = [0] * n
    bit = 0
    for u in range(n):
        for v in range(u + 1, n):
            if code >> bit & 1:
                rows[u] |= 1 << v
                rows[v] |= 1 << u
            bit += 1
    return rows

def spectrum(rows):
    out = {(0, 0): 0}
    for mask in range(1, 1 << len(rows)):
        vertices = [v for v in range(len(rows)) if mask >> v & 1]
        degrees = {(rows[v] & mask).bit_count() for v in vertices}
        if len(degrees) == 1:
            out.setdefault((len(vertices), degrees.pop()), mask)
    return out

def substitution(qrows, modules):
    offsets = []
    n = 0
    for rows in modules:
        offsets.append(n)
        n += len(rows)
    masks = [((1 << len(rows)) - 1) << off for rows, off in zip(modules, offsets)]
    out = []
    for i, rows in enumerate(modules):
        external = sum(masks[j] for j in range(len(modules)) if qrows[i] >> j & 1)
        out.extend((row << offsets[i]) | external for row in rows)
    return out, offsets

def regular(rows, mask):
    deg = {(row & mask).bit_count() for v, row in enumerate(rows) if mask >> v & 1}
    return len(deg) <= 1

def verify(qrows, modules):
    specs = [spectrum(rows) for rows in modules]
    host, offsets = substitution(qrows, modules)
    predicted = {0}
    configurations = 0
    for profiles in product(*(spec.keys() for spec in specs)):
        sizes = [pair[0] for pair in profiles]
        totals = {profiles[i][1] + sum(sizes[j] for j in range(len(modules))
                                      if qrows[i] >> j & 1)
                  for i in range(len(modules)) if sizes[i]}
        mask = sum(specs[i][profiles[i]] << offsets[i] for i in range(len(modules)))
        assert regular(host, mask) == (len(totals) <= 1)
        if len(totals) <= 1:
            predicted.add(sum(sizes))
        configurations += 1
    actual = {size for size, _ in spectrum(host)}
    assert predicted == actual  # Todas las tallas, no sólo F.
    common_checks = 0
    for active in range(1, 1 << len(modules)):
        ids = [i for i in range(len(modules)) if active >> i & 1]
        deg = {(qrows[i] & active).bit_count() for i in ids}
        if len(deg) != 1:
            continue
        r = deg.pop()
        common = set.intersection(*(set(specs[i]) for i in ids)) - {(0, 0)}
        for t, e in common:
            mask = sum(specs[i][(t, e)] << offsets[i] for i in ids)
            assert mask.bit_count() == len(ids) * t
            assert all((host[v] & mask).bit_count() == e + r * t
                       for v in range(len(host)) if mask >> v & 1)
            common_checks += 1
    return max(actual), configurations, common_checks

def main():
    catalog = [rows_from_code(n, code) for n in range(1, 4)
               for code in range(1 << (n * (n - 1) // 2))]
    hosts = configs = commons = 0
    for k in range(1, 4):
        for code in range(1 << (k * (k - 1) // 2)):
            q = rows_from_code(k, code)
            for modules in product(catalog, repeat=k):
                _, c, p = verify(q, modules)
                configs += c
                commons += p
                hosts += 1
        print(json.dumps({"quotient_order": k, "hosts": hosts,
                          "profiles": configs, "common_certificates": commons}), flush=True)
    clique5 = [31 ^ (1 << v) for v in range(5)]
    empty5 = [0] * 5
    cycle5 = [(1 << ((v - 1) % 5)) | (1 << ((v + 1) % 5)) for v in range(5)]
    overlap = set(spectrum(clique5)) & set(spectrum(empty5)) - {(0, 0)}
    assert overlap == {(1, 0)}
    assert not any(t == 4 for t, _ in spectrum(cycle5))
    special = {"K5_I5_common": sorted(overlap),
               "C5_spectrum": sorted(spectrum(cycle5)),
               "K2_K5_I5_F": verify([2, 1], [clique5, empty5])[0]}
    result = {"hosts": hosts, "profile_checks": configs,
              "common_certificates": commons, "violations": 0, "special": special}
    Path("codigo/equipo_2026-10-07/C2_resultados/sustitucion.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result), flush=True)

if __name__ == "__main__":
    main()
