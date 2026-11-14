"""Exact Q0 censuses; all execution belongs on erdos3, at most 24 workers."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time

from ortools.sat.python import cp_model

PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def fingerprint():
    root = Path(__file__).parent
    return hashlib.sha256(b"".join((root / f).read_bytes()
                          for f in ("census.py", "q0_enum.cpp"))).hexdigest()


def save(path, value):
    path = Path(path)
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, sort_keys=True) + "\n", encoding="utf-8")
    temp.replace(path)


def outcome(status):
    if status in (cp_model.FEASIBLE, cp_model.OPTIMAL):
        return "SAT"
    if status == cp_model.INFEASIBLE:
        return "UNSAT"
    if status == cp_model.UNKNOWN:
        return "UNKNOWN"
    raise RuntimeError(f"CP-SAT invalid/unrecognized status: {status}")


def verify_witness(rows, subset, forbidden=0):
    if forbidden in subset or not subset or len(set(subset)) != len(subset):
        raise ValueError("invalid witness vertices")
    n = len(rows)
    if any(u < 0 or u >= n for u in subset):
        raise ValueError("witness outside graph")
    degrees = [sum((rows[u] >> v) & 1 for v in subset) for u in subset]
    if len(set(degrees)) != 1:
        raise ValueError("witness is not induced regular")
    return degrees[0]


def decide(rows, threshold, limit):
    """One feasibility model, with cardinality >= threshold, never optimization."""
    n = len(rows)
    model = cp_model.CpModel()
    chosen = [model.new_bool_var(f"x{u}") for u in range(n)]
    degree = model.new_int_var(0, max(row.bit_count() for row in rows), "degree")
    model.add(chosen[0] == 0)
    model.add(sum(chosen) >= threshold)
    for u, row in enumerate(rows):
        model.add(sum(chosen[v] for v in range(n) if (row >> v) & 1)
                  == degree).only_enforce_if(chosen[u])
    solver = cp_model.CpSolver()
    solver.parameters.num_search_workers = 1
    solver.parameters.max_time_in_seconds = limit
    solver.parameters.random_seed = 82
    status = solver.solve(model)
    result = {"threshold": threshold, "status": outcome(status),
              "cp_status": solver.status_name(status), "seconds": solver.wall_time}
    if result["status"] == "SAT":
        subset = [u for u in range(n) if solver.value(chosen[u])]
        if len(subset) < threshold:
            raise RuntimeError("cardinality witness failed")
        result.update(witness=subset, degree=verify_witness(rows, subset))
    return result


def exact_cp(rows, limit):
    lower, upper, witness, trace = 1, len(rows)-1, [1], []
    verify_witness(rows, witness)
    while lower < upper:
        decision = decide(rows, (lower+upper+1)//2, limit)
        trace.append(decision)
        if decision["status"] == "UNKNOWN":
            return {"exact": False, "lower": lower, "upper": upper, "trace": trace,
                    "witness": witness}
        if decision["status"] == "SAT":
            witness = decision["witness"]
            lower = len(witness)
        else:
            upper = decision["threshold"]-1
    return {"exact": True, "value": lower, "lower": lower, "upper": upper,
            "witness": witness, "trace": trace}


def circulant(p, mask):
    h = p//2
    steps = {s for s in range(1, h+1) if (mask >> (s-1)) & 1}
    steps |= {p-s for s in steps}
    return [sum(1 << ((u+s) % p) for s in steps) for u in range(p)]


def orbit(p, mask):
    h = max(1, (p-1)//2)
    answer = set()
    for a in range(1, h+1):
        transformed = 0
        for s in range(1, h+1):
            if (mask >> (s-1)) & 1:
                r = a*s % p
                transformed |= 1 << (min(r, p-r)-1)
        answer.add(transformed)
    return answer


def representatives(p):
    h = max(1, (p-1)//2)
    full = (1 << h)-1
    seen = set()
    for mask in range(full+1):
        if mask in seen:
            continue
        direct, comp = orbit(p, mask), orbit(p, full ^ mask)
        combined = direct | comp
        seen.update(combined)
        chosen = min(combined, key=lambda x: (x.bit_count(), x))
        yield {"p": p, "mask": chosen, "connection_sets": len(combined),
               "isomorphism_classes": 1 if direct == comp else 2}
    if len(seen) != full+1:
        raise RuntimeError("incomplete multiplier/complement coverage")


def cp_job(job):
    item, directory, limit, sha = job
    path = Path(directory) / f"p{item['p']}-mask{item['mask']}.json"
    if path.exists():
        cached = json.loads(path.read_text())
        if cached["fingerprint"] != sha:
            raise RuntimeError(f"stale results at {path}")
        if cached["exact"]:
            return cached
    result = {**item, **exact_cp(circulant(item["p"], item["mask"]), limit),
              "fingerprint": sha}
    save(path, result)
    return result


def run_circulants(args):
    directory = Path(args.output)
    directory.mkdir(parents=True, exist_ok=True)
    jobs = [(item, str(directory), args.limit, fingerprint())
            for p in PRIMES if p <= args.max_prime for item in representatives(p)]
    rows = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(cp_job, job) for job in jobs]
        for future in as_completed(futures):
            rows.append(future.result())
            if len(rows) % 20 == 0:
                print(json.dumps({"circulants_finished": len(rows), "total": len(jobs)}), flush=True)
    summary = {"fingerprint": fingerprint(), "complete": all(r["exact"] for r in rows),
               "representatives": len(rows), "orders": []}
    for p in PRIMES:
        group = [r for r in rows if r["p"] == p]
        if not group:
            continue
        known = [r for r in group if r["exact"]]
        best = min(known, key=lambda r: (r["value"], r["mask"])) if known else None
        entry = {"p": p, "representatives": len(group),
                 "isomorphism_classes": sum(r["isomorphism_classes"] for r in group),
                 "connection_sets": sum(r["connection_sets"] for r in group),
                 "unknown": sum(not r["exact"] for r in group), "minimum_exact_so_far": best}
        if entry["connection_sets"] != 1 << max(1, (p-1)//2):
            raise RuntimeError("incorrect connection-set count")
        summary["orders"].append(entry)
    save(directory / "summary.json", summary)
    print(json.dumps(summary, sort_keys=True), flush=True)
    return 0 if summary["complete"] else 2


def regular_job(job):
    n, degree, residue, modulus, directory, geng, sha = job
    directory = Path(directory)
    path = directory / f"n{n}-d{degree}-r{residue}of{modulus}.json"
    if path.exists():
        cached = json.loads(path.read_text())
        if cached["fingerprint"] != sha:
            raise RuntimeError(f"stale results at {path}")
        return cached
    command = [geng, f"-d{degree}", f"-D{degree}", str(n), f"{residue}/{modulus}"]
    log = path.with_suffix(".geng.log")
    start = time.monotonic()
    with log.open("w") as stderr:
        generator = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=stderr)
        try:
            result = subprocess.run([str(Path(__file__).parent / "q0_enum"), str(n), str(degree)],
                                    stdin=generator.stdout, capture_output=True, text=True)
            generator.stdout.close()
            if result.returncode:
                raise RuntimeError(f"enumerator failed: {result.stderr}")
            if generator.wait() != 0:
                raise RuntimeError(f"geng failed: {log.read_text()}")
        finally:
            if generator.poll() is None:
                generator.kill()
                generator.wait()
    measured = json.loads(result.stdout)
    match = re.search(r">Z\s+(\d+) graphs generated", log.read_text())
    if not match or int(match[1]) != measured["count"]:
        raise RuntimeError(f"generator/enumerator count mismatch: {log}")
    measured.update(fingerprint=sha, residue=residue, modulus=modulus, argv=command,
                    wall_seconds=time.monotonic()-start, generator_count=int(match[1]))
    save(path, measured)
    return measured


def run_regular(args):
    directory = Path(args.output)
    directory.mkdir(parents=True, exist_ok=True)
    jobs = []
    for n in range(args.min_order, args.max_order+1):
        for degree in range((n-1)//2+1):
            if n*degree % 2 or (args.degree is not None and degree != args.degree):
                continue
            if n == 14 and degree == 6 and not args.include_14_6:
                continue
            modulus = args.modulus if args.modulus else (24 if n >= 13 and degree >= 4 else 1)
            residues = range(args.sample_shards) if args.sample_shards else range(modulus)
            jobs.extend((n, degree, r, modulus, str(directory), args.geng, fingerprint()) for r in residues)
    rows = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(regular_job, job) for job in jobs]
        for future in as_completed(futures):
            row = future.result()
            rows.append(row)
            print(json.dumps({k: row[k] for k in ("n", "degree", "residue", "modulus", "count", "wall_seconds")}), flush=True)
    groups = []
    for n, degree in sorted({(r["n"], r["degree"]) for r in rows}):
        parts = [r for r in rows if (r["n"], r["degree"]) == (n, degree)]
        histogram = {}
        for part in parts:
            for k, count in part["histogram"].items():
                histogram[k] = histogram.get(k, 0) + count
        worst = min((r for r in parts if r["count"]), key=lambda r: r["minimum"], default=None)
        groups.append({"n": n, "degree": degree, "complete": len(parts) == parts[0]["modulus"],
                       "shards": len(parts), "modulus": parts[0]["modulus"],
                       "count": sum(r["count"] for r in parts), "histogram": histogram,
                       "sum_wall_seconds": sum(r["wall_seconds"] for r in parts), "worst": worst})
    summary = {"fingerprint": fingerprint(), "sample_only": bool(args.sample_shards), "groups": groups}
    save(directory / "summary.json", summary)
    print(json.dumps(summary, sort_keys=True), flush=True)
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="mode", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--output", required=True)
    common.add_argument("--workers", type=int, default=24)
    cp = sub.add_parser("circulants", parents=[common])
    cp.add_argument("--max-prime", type=int, default=31)
    cp.add_argument("--limit", type=float, default=30)
    reg = sub.add_parser("regular", parents=[common])
    reg.add_argument("--min-order", type=int, default=1)
    reg.add_argument("--max-order", type=int, default=14)
    reg.add_argument("--degree", type=int)
    reg.add_argument("--geng", required=True)
    reg.add_argument("--include-14-6", action="store_true")
    reg.add_argument("--modulus", type=int)
    reg.add_argument("--sample-shards", type=int)
    args = parser.parse_args()
    if not 1 <= args.workers <= 24:
        parser.error("workers must be in 1..24")
    if args.mode == "regular":
        if args.workers > 12:
            parser.error("regular pipelines use two processes each: at most 12 workers")
        if not 1 <= args.min_order <= args.max_order <= 14:
            parser.error("orders must be in 1..14")
        if args.sample_shards and (not args.modulus or not 1 <= args.sample_shards <= args.modulus):
            parser.error("sample-shards requires a valid modulus")
        return run_regular(args)
    if args.limit <= 0 or args.max_prime not in PRIMES:
        parser.error("invalid solver limit or prime")
    return run_circulants(args)


if __name__ == "__main__":
    raise SystemExit(main())
