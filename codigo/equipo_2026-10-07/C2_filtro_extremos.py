"""Filtro de condición NECESARIA de extremos; no Sigma ni gate del selector."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from pathlib import Path
import json
from C2_T0_quotient import adjacency

RHO = F(11, 20)

def complement(rows):
    full = (1 << len(rows)) - 1
    return [full ^ (1 << v) ^ row for v, row in enumerate(rows)]

def union(*blocks):
    out = []
    for block in blocks:
        shift = len(out)
        out.extend(row << shift for row in block)
    return out

def join(rows):
    n = len(rows)
    full = (1 << n) - 1
    return [row | (full << n) for row in rows] + [(row << n) | full for row in rows]

def profile(rows):
    n = len(rows)
    d = [row.bit_count() for row in rows]
    mean = F(sum(d), n)
    f = [F(v) - mean for v in d]
    q = [sum((f[v] for v in range(n) if row >> v & 1), F(0)) for row in rows]
    return d, mean, f, q

def criterion(rows):
    d, mean, f, q = profile(rows)
    s = max(d) - min(d)
    if not s:
        return {"state": "spread0", "margin": "0"}
    hi = [v for v, dv in enumerate(d) if dv == max(d)]
    lo = [v for v, dv in enumerate(d) if dv == min(d)]
    gmin = min(q[v] for v in hi) - max(q[v] for v in lo)
    gmax = max(q[v] for v in hi) - min(q[v] for v in lo)
    pos = min(RHO * s / max(f), (1 - RHO) * s / -min(f))
    neg = min((1 - RHO) * s / max(f), RHO * s / -min(f))
    gain = max(F(0), pos * gmin, -neg * gmax)
    margin = gain - s * s * (RHO - F(1, 2))
    return {"state": "holds" if margin >= 0 else "fails", "margin": str(margin),
            "gmin": str(gmin), "gmax": str(gmax)}

def verify(rows):
    n = len(rows)
    d, mean, f, q = profile(rows)
    a = mean - F(n - 1, 2)
    operations = {"copies": union(rows, rows, rows), "complement": complement(rows),
                  "G_union_barG": union(rows, complement(rows)),
                  "G_union_join": union(rows, join(rows))}
    expected = {
        "copies": q * 3,
        "complement": [qu + fu for qu, fu in zip(q, f)],
        "G_union_barG": [qu + a * dv for qu, dv in zip(q, d)] +
                          [qu + fu - a * (n - 1 - dv) for qu, fu, dv in zip(q, f, d)],
        "G_union_join": [qu - F(2 * n, 3) * dv for qu, dv in zip(q, d)] +
                          [qu + F(n, 3) * (n + dv) for qu, dv in zip(q, d)] * 2}
    base = criterion(rows)
    result = {"base": base}
    for name, host in operations.items():
        assert profile(host)[3] == expected[name]
        result[name] = criterion(host)
    assert result["copies"] == base
    joined = join(rows)
    assert profile(joined)[2] == f * 2
    assert profile(joined)[3] == q * 2
    assert criterion(joined) == base
    d4, _, f4, q4 = profile(operations["G_union_join"])
    s4 = max(d4) - min(d4)
    hi4 = [v for v, dv in enumerate(d4) if dv == max(d4)]
    lo4 = [v for v, dv in enumerate(d4) if dv == min(d4)]
    gap4 = min(q4[v] for v in hi4) - max(q4[v] for v in lo4)
    assert gap4 >= F(s4 * s4, 9)
    assert all(0 <= RHO - F(9, 20) * fv / s4 <= 1 for fv in f4)
    assert result["G_union_join"]["state"] == "holds"
    # Core = los primeros n vértices, inducido literal en cada operación.
    for name in ("copies", "G_union_barG", "G_union_join"):
        core = [row & ((1 << n) - 1) for row in operations[name][:n]]
        assert core == rows and criterion(core) == base
    co = operations["complement"]
    dc, _, _, qc = profile(co)
    if max(d) > min(d):
        hi = [v for v, dv in enumerate(d) if dv == max(d)]
        lo = [v for v, dv in enumerate(d) if dv == min(d)]
        gmax = max(q[v] for v in hi) - min(q[v] for v in lo)
        actual = min(qc[v] for v in lo) - max(qc[v] for v in hi)
        assert actual == -gmax - (max(d) - min(d))
    return result

def main():
    counts = {name: Counter() for name in ("copies", "complement", "G_union_barG", "G_union_join")}
    witnesses = {}
    total = 0
    for n in range(1, 6):
        for mask in range(1 << (n * (n - 1) // 2)):
            rows = adjacency(n, mask)
            result = verify(rows)
            for name, count in counts.items():
                key = result["base"]["state"] + "->" + result[name]["state"]
                count[key] += 1
                witnesses.setdefault(name + ":" + key, {"rows": rows, "result": result})
            total += 1
        print(json.dumps({"n": n, "graphs": total}), flush=True)
    source = Path("codigo/equipo_2026-10-07/C3_pruebas/resultados/puente_xor.json")
    hosts = json.loads(source.read_text(encoding="utf-8"))["examples"][:2]
    output = {"rho": str(RHO), "E": 0, "graphs": total, "violations": 0,
              "transitions": {key: dict(value) for key, value in counts.items()},
              "witnesses": witnesses,
              "C3_hosts": [{"name": host["name"], "result": verify(host["rows"])} for host in hosts]}
    Path("codigo/equipo_2026-10-07/C2_resultados/filtro_extremos.json").write_text(
        json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"graphs": total, "transitions": output["transitions"],
                      "C3_hosts": output["C3_hosts"], "violations": 0}), flush=True)

if __name__ == "__main__":
    main()
