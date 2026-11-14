"""Audit completed census ledgers and produce reviewable tables on erdos3."""
import gzip
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform
import subprocess
import sys

import ortools
import census


def graph6_rows(text):
    n = ord(text[0])-63
    bits = "".join(f"{ord(c)-63:06b}" for c in text[1:])
    rows = [0]*n
    bit = 0
    for v in range(n):
        for u in range(v):
            if bits[bit] == "1":
                rows[u] |= 1 << v
                rows[v] |= 1 << u
            bit += 1
    return rows


def independent_maxima(rows):
    """Independent combinations oracle; only used on extremal examples <=14."""
    n = len(rows)
    answer = [0]*n
    for k in range(n-1, 0, -1):
        for subset in itertools.combinations(range(n), k):
            degrees = {sum((rows[u] >> v) & 1 for v in subset) for u in subset}
            if len(degrees) == 1:
                for v in set(range(n))-set(subset):
                    answer[v] = max(answer[v], k)
        if all(answer):
            break
    return answer


def ratio(value, divisor):
    return f"{value/divisor:.4f}" if divisor else "—"


def code(text):
    return "<code>"+text.replace("|", "&#124;").replace("`", "&#96;")+"</code>"


def audit_circulants(root):
    records = []
    transcript_digest = hashlib.sha256()
    for path in sorted((root / "circulants").glob("p*-mask*.json")):
        transcript_digest.update(path.name.encode()+b"\0"+path.read_bytes())
        row = json.loads(path.read_text())
        if row["fingerprint"] != census.fingerprint():
            raise RuntimeError("circulant source fingerprint differs")
        rows = census.circulant(row["p"], row["mask"])
        census.verify_witness(rows, row["witness"])
        upper_certificate = None
        for decision in row["trace"]:
            if decision["status"] == "SAT":
                census.verify_witness(rows, decision["witness"])
                if len(decision["witness"]) < decision["threshold"]:
                    raise RuntimeError("SAT cardinality mismatch")
            if row["exact"] and decision["status"] == "UNSAT" and decision["threshold"] == row["value"]+1:
                upper_certificate = decision["threshold"]
        if row["exact"]:
            if len(row["witness"]) != row["value"] or row["lower"] != row["upper"]:
                raise RuntimeError("inconsistent exact value")
            if row["value"] != len(rows)-1 and upper_certificate is None:
                raise RuntimeError("missing INFEASIBLE at F+1")
        records.append({"p": row["p"], "mask": row["mask"], "value": row.get("value"),
                        "lower": row["lower"], "upper": row["upper"],
                        "connection_sets": row["connection_sets"],
                        "isomorphism_classes": row["isomorphism_classes"],
                        "witness_mask": sum(1 << v for v in row["witness"]),
                        "infeasible_threshold": upper_certificate, "exact": row["exact"]})
    return records, transcript_digest.hexdigest()


def audit_regular(root, include_optional):
    summary = json.loads((root / "regular" / "summary.json").read_text())
    if summary["fingerprint"] != census.fingerprint() or summary["sample_only"]:
        raise RuntimeError("regular census source or coverage invalid")
    expected = {(n, d) for n in range(1, 15) for d in range((n-1)//2+1)
                if n*d % 2 == 0 and (include_optional or (n, d) != (14, 6))}
    actual = {(g["n"], g["degree"]) for g in summary["groups"]}
    if expected != actual:
        raise RuntimeError("regular cell coverage mismatch")
    known_counts = {(13, 6): 367860, (14, 3): 540, (14, 4): 88193,
                    (14, 5): 3459386, (14, 6): 21609301}
    for group in summary["groups"]:
        if not group["complete"] or sum(group["histogram"].values()) != group["count"]:
            raise RuntimeError("incomplete regular cell")
        key = (group["n"], group["degree"])
        if key in known_counts and group["count"] != known_counts[key]:
            raise RuntimeError(f"external census count mismatch at {key}")
        worst = group["worst"]
        rows = graph6_rows(worst["worst_graph6"])
        if len(rows) > 1:
            subset = [v for v in range(len(rows)) if (worst["witness_mask"] >> v) & 1]
            census.verify_witness(rows, subset, worst["worst_vertex"])
            if len(subset) != worst["minimum"]:
                raise RuntimeError("regular witness cardinality mismatch")
        maxima = independent_maxima(rows)
        if min(maxima) != worst["minimum"] or maxima[worst["worst_vertex"]] != worst["minimum"]:
            raise RuntimeError(f"independent extremal verification failed at {key}")
        group["independent_worst_maxima"] = maxima
    return summary


def main():
    root = Path(sys.argv[1])
    estimate = json.loads((root / "estimate.json").read_text())
    records, raw_digest = audit_circulants(root)
    regular = audit_regular(root, estimate["run_optional_cell"])
    tables = ["# Censo Q₀ — resultados exactos y cobertura", "",
              "Procedencia: instrumentos B, erdos3, 13/11/2026. Etiqueta: cómputo del autor, sin gate independiente.", "",
              "La pregunta original F(R−v)/p<1/2 tiene respuesta sí: C₅ da 2/5.",
              "La pregunta NUEVA F(R−v)<(p−1)/2 se fijó a las 20:05:07 ART, antes de ver resultados de p>5; ver CRITERIO.md.", "",
              "## Circulantes primos", "",
              "Una fila por p; q=min_R min_v F(R−v). Se reconstruyen complementos con multiplicidad exacta. S lista sólo los saltos positivos: las aristas usan ±S. Vértice borrado 0.", "",
              "| p | clases isomorfas | q | minimizadores | S testigo | q/p | q/((p−1)/2) | q/√p | sin decidir |",
              "|---:|---:|---:|---:|---|---:|---:|---:|---:|"]
    prime_summary = []
    for p in census.PRIMES:
        group = [r for r in records if r["p"] == p]
        if sum(r["connection_sets"] for r in group) != 1 << max(1, (p-1)//2):
            raise RuntimeError("circulant partition coverage mismatch")
        unknown = sum(not r["exact"] for r in group)
        exact = [r for r in group if r["exact"]]
        best = min(exact, key=lambda r: (r["value"], r["mask"]))
        q = best["value"]
        minimizers = sum(r["isomorphism_classes"] for r in exact if r["value"] == q)
        steps = [s for s in range(1, p//2+1) if (best["mask"] >> (s-1)) & 1]
        classes = sum(r["isomorphism_classes"] for r in group)
        entry = {"p": p, "classes": classes, "minimum_exact_so_far": q,
                 "unknown": unknown, "minimizer_classes_exact_so_far": minimizers,
                 "steps": steps, "best": best}
        prime_summary.append(entry)
        label = str(q) if not unknown else f"≤{q} (parcial)"
        tables.append(f"| {p} | {classes} | {label} | {minimizers} | {steps} | {ratio(q,p)} | {ratio(q,(p-1)/2)} | {ratio(q,math.sqrt(p))} | {unknown} |")
    tables += ["", "Si hay filas sin decidir, el mínimo y el número de minimizadores de esa fila son parciales; no se declara censo exacto para ese p.", "",
               "## Regulares", "",
               "Cada fila cubre d y su grado complementario n−1−d. La cantidad de grafos y de minimizadores es la de cada grado, sin duplicar la celda central. No se exigió conexión. Testigo: graph6, v borrado y máscara binaria S (hexadecimal, bit i=1 significa vértice i). En el grado complementario se usa el complemento del mismo graph6 y el mismo S.", "",
               "| n | d ↔ n−1−d | grafos por grado | q | minimizadores | q/n | q/((n−1)/2) | q/√n | testigo (graph6;v;S) |",
               "|---:|---|---:|---:|---:|---:|---:|---:|---|"]
    cells = []
    logical_count = 0
    for group in regular["groups"]:
        n, d = group["n"], group["degree"]
        worst = group["worst"]
        q = worst["minimum"]
        bar = n-1-d
        logical_count += group["count"] * (1 if d == bar else 2)
        cells.append(group)
        witness = code(worst["worst_graph6"])+f"; {worst['worst_vertex']}; {worst['witness_mask']:x}"
        tables.append(f"| {n} | {d} ↔ {bar} | {group['count']} | {q} | {group['histogram'][str(q)]} | {ratio(q,n)} | {ratio(q,(n-1)/2)} | {ratio(q,math.sqrt(n))} | {witness} |")
    tables += ["", "Convención de borde: F del grafo vacío es 0 (fila n=1).", "",
               f"Grafos regulares procesados directamente: {sum(g['count'] for g in cells)}. Clases de todos los grados cubiertas por complemento: {logical_count}.",
               "Cada testigo extremo de celda se volvió a verificar por enumeración independiente de combinaciones, para todos sus vértices borrados."]
    (root / "TABLAS.md").write_text("\n".join(tables)+"\n", encoding="utf-8")
    artifact = {"fingerprint": census.fingerprint(), "circulants": records,
                "prime_summary": prime_summary, "regular_cells": cells,
                "raw_circulant_transcripts_sha256": raw_digest,
                "estimate": estimate, "all_circulants_exact": all(r["exact"] for r in records),
                "regular_direct_count": sum(g["count"] for g in cells),
                "regular_logical_count": logical_count,
                "versions": {"python": platform.python_version(), "ortools": ortools.__version__,
                             "g++": subprocess.check_output(["g++", "--version"], text=True).splitlines()[0],
                             "nauty": subprocess.check_output(["dpkg-query", "-W", "-f=${Version}", "nauty"], text=True)},
                "vm_path": str(root.resolve())}
    (root / "DELIVERABLE.json").write_text(json.dumps(artifact, sort_keys=True)+"\n", encoding="utf-8")
    with gzip.GzipFile(filename=str(root / "DELIVERABLE.json.gz"), mode="wb", mtime=0) as stream:
        stream.write(json.dumps(artifact, sort_keys=True, separators=(",", ":")).encode())
    compressed = (root / "DELIVERABLE.json.gz").read_bytes()
    print(json.dumps({"bytes": len(compressed), "sha256": hashlib.sha256(compressed).hexdigest(),
                      "circulants": len(records), "all_circulants_exact": artifact["all_circulants_exact"],
                      "regular_direct": artifact["regular_direct_count"],
                      "regular_logical": logical_count, "regular_cells": len(cells)}))


if __name__ == "__main__":
    main()
