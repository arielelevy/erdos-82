"""Independent rational certificate audit. No author code or solver imports."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import hashlib
import json
import re
import sys
import time

LABELS = ["h1", "h2", "h3", "h4", "la", "lb", "lc", "ld"]
TOKEN = r"h1\.\.h4|la\.\.ld|h[1-4]|l[a-d]"
CROSS = {"C8": [(0, 1), (1, 2), (2, 3), (3, 0)],
         "2K22": [(0, 1), (0, 1), (2, 3), (2, 3)]}

def names(expression):
    out = []
    for token in expression.split(","):
        token = token.strip()
        if token == "h1..h4":
            out.extend(LABELS[:4])
        elif token == "la..ld":
            out.extend(LABELS[4:])
        elif token in LABELS:
            out.append(token)
        else:
            raise ValueError("Unknown label: " + token)
    if len(set(out)) != len(out):
        raise ValueError("Duplicate labels")
    return out

def graph(cruce):
    adj = [[0] * 8 for _ in range(8)]
    for i in range(4):
        for j in range(4):
            adj[i][j] = int(i != j)
    for j, highs in enumerate(CROSS[cruce]):
        for i in highs:
            adj[i][4+j] = adj[4+j][i] = 1
    return adj

def automorphisms(adj):
    return [hi+lo for hi in permutations(range(4))
            for lo in permutations(range(4, 8))
            if all(adj[i][j] == adj[(hi+lo)[i]][(hi+lo)[j]]
                   for i in range(8) for j in range(8))]

def primal(line, support):
    match = re.search(r"\| x: (.*?)(?: \| y:| \| A)", line)
    if match is None:
        if "caja" not in line:
            raise ValueError("Missing primal")
        return dict.fromkeys(support, F(1))
    text = match.group(1)
    if text == "todos 1":
        return dict.fromkeys(support, F(1))
    values = {}
    for expr, value in re.findall("(" + TOKEN + r")=([0-9]+(?:/[0-9]+)?)", text):
        for label in names(expr):
            if label in values:
                raise ValueError("Duplicate primal label")
            values[label] = F(value)
    if set(values) != set(support):
        raise ValueError("Incomplete primal: " + text)
    return values

def dual(line, support):
    match = re.search(r"\| y: (.*?) \| A", line)
    if match is None or match.group(1) == "cajas 1":
        if "caja" not in line:
            raise ValueError("Missing dual")
        return [("box", label, None, F(1)) for label in support]
    text = match.group(1)
    if text == "w[hi]<=1: 1 (i=1..4)":
        return [("box", label, None, F(1)) for label in support]
    pattern = (r"(w\[([a-z0-9]+)\]<=1|"
               r"deg\[([a-z0-9]+)\]-deg\[([a-z0-9]+)\](?:<=3/2)?)"
               r": ([0-9]+(?:/[0-9]+)?)")
    out, residual = [], text
    for item in re.finditer(pattern, text):
        _, box, first, second, weight = item.groups()
        out.append(("box", box, None, F(weight)) if box else
                   ("range", first, second, F(weight)))
        residual = residual.replace(item.group(0), "", 1)
    if residual.replace(",", "").strip():
        raise ValueError("Unparsed dual: " + residual)
    return out

def parse(text):
    tables, current = {"C8": [], "2K22": []}, None
    for line in text.splitlines():
        if line.startswith("# C8, rho 1/2"):
            current = "C8"
        elif line.startswith("# 2K22 "):
            current = "2K22"
        elif line.startswith(chr(96)*3):
            current = None
        elif current and line.startswith("soporte "):
            match = re.match(r"soporte (.+?) \(orbita de (\d+)\) valor (\d+(?:/\d+)?)", line)
            if match is None:
                raise ValueError("Malformed row")
            expr, orbit, value = match.groups()
            support = names(expr)
            tables[current].append({"support": support, "orbit": int(orbit),
                                    "value": F(value), "x": primal(line, support),
                                    "y": dual(line, support)})
    return tables

def verify(row, adj):
    support = row["support"]
    indices = [LABELS.index(label) for label in support]
    matrix = [[F(adj[i][j])+(F(1, 2) if i == j else 0)
               for j in indices] for i in indices]
    lookup = {label: i for i, label in enumerate(support)}
    coeff, cost = [F(0)]*len(support), F(0)
    for kind, first, second, weight in row["y"]:
        if weight < 0 or first not in lookup:
            raise ValueError("Invalid multiplier/endpoint")
        i = lookup[first]
        if kind == "box":
            coeff[i] += weight
            cost += weight
        else:
            if second not in lookup or first == second:
                raise ValueError("Invalid range endpoints")
            j = lookup[second]
            coeff = [v+weight*(matrix[i][n]-matrix[j][n])
                     for n, v in enumerate(coeff)]
            cost += F(3, 2)*weight
    if min(coeff) < 1 or cost != row["value"]:
        raise ValueError("Dual mismatch: " + str((coeff, cost)))
    x = [row["x"][label] for label in support]
    degrees = [sum(a*b for a, b in zip(deg, x)) for deg in matrix]
    if any(v < 0 or v > 1 for v in x):
        raise ValueError("Box violation")
    if max(degrees)-min(degrees) > F(3, 2):
        raise ValueError("Primal range violation")
    if sum(x) != row["value"]:
        raise ValueError("Primal objective mismatch")
    return {"coefficients": dict(zip(support, map(str, coeff))), "cost": str(cost),
            "zero_coordinates": [v for v in support if not row["x"][v]]}

def audit(rows, cruce):
    adj, covered, findings, certificates = graph(cruce), {}, [], []
    perms = automorphisms(adj)
    for row in rows:
        try:
            checks = verify(row, adj)
            orbit = {sum(1 << perm[LABELS.index(v)] for v in row["support"])
                     for perm in perms}
            if len(orbit) != row["orbit"]:
                raise ValueError("Orbit cardinality mismatch")
            if any(mask in covered for mask in orbit):
                raise ValueError("Overlapping orbits")
            for mask in orbit:
                covered[mask] = str(row["value"])
            certificates.append({"support": row["support"], "value": str(row["value"]),
                                 "orbit": len(orbit), **checks})
        except ValueError as exc:
            findings.append({"support": row["support"], "error": str(exc)})
    missing = sorted(set(range(1, 256))-set(covered))
    if missing:
        findings.append({"missing_masks": missing})
    return {"automorphisms": len(perms), "representatives": len(rows),
            "covered_supports": len(covered), "missing_masks": missing,
            "max_certificate": str(max((F(v) for v in covered.values()), default=F(0))),
            "certificates": certificates, "findings": findings}

def negative_controls(tables):
    row = next(r for r in tables["C8"] if r["value"] == F(14, 3))
    bad = dict(row, y=[(a, b, c, w/2) for a, b, c, w in row["y"]])
    rejected = False
    try:
        verify(bad, graph("C8"))
    except ValueError:
        rejected = True
    return {"altered_multiplier_rejected": rejected,
            "missing_representative_detected": bool(audit(tables["C8"][:-1], "C8")["missing_masks"])}

def main():
    start = time.perf_counter()
    path = Path(__file__).parent/"fuentes"/"entrega_v3_lienzo.txt"
    tables = parse(path.read_text(encoding="utf-8-sig"))
    result = {"input_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
              "rho": "1/2", "budget": "3/2",
              "tables": {c: audit(rows, c) for c, rows in tables.items()},
              "negative_controls": negative_controls(tables)}
    result["elapsed_seconds"] = time.perf_counter()-start
    target = Path(__file__).parent/"resultados"/"auditoria_exacta.json"
    target.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    summary = {c: {key: tab[key] for key in ("automorphisms", "representatives",
               "covered_supports", "max_certificate", "findings")}
               for c, tab in result["tables"].items()}
    print(json.dumps({"tables": summary, "negative_controls": result["negative_controls"],
                      "elapsed_seconds": result["elapsed_seconds"]}, ensure_ascii=False))
    return 0 if all(not t["findings"] for t in result["tables"].values()) and all(result["negative_controls"].values()) else 1

if __name__ == "__main__":
    sys.exit(main())
