"""Make a compact, lossless census ledger; raw solver traces remain on VM."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

root = Path(sys.argv[1])
ledger = {"source": str(root.resolve()), "circulants": [], "regular_shards": []}
for path in sorted((root / "circulants").glob("p*-mask*.json")):
    row = json.loads(path.read_text())
    compact = {k: row[k] for k in ("p", "mask", "connection_sets", "isomorphism_classes", "exact", "lower", "upper", "fingerprint")}
    compact["witness"] = row["witness"]
    compact["decisions"] = [{k: d[k] for k in ("threshold", "status", "cp_status")} for d in row["trace"]]
    compact["raw_sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    ledger["circulants"].append(compact)
for name in ("regular", "regular_14_6", "sample_14_6"):
    directory = root / name
    if not directory.exists():
        continue
    for path in sorted(directory.glob("n*-d*-r*.json")):
        row = json.loads(path.read_text())
        ledger["regular_shards"].append({"group": name, **row})
    summary = directory / "summary.json"
    if summary.exists():
        ledger[f"{name}_summary"] = json.loads(summary.read_text())
for name in ("circulants/summary.json", "estimate.json"):
    path = root / name
    if path.exists():
        ledger[name] = json.loads(path.read_text())
output = root / "evidence.json.gz"
with gzip.GzipFile(filename=str(output), mode="wb", mtime=0) as stream:
    stream.write(json.dumps(ledger, sort_keys=True, separators=(",", ":")).encode())
print(json.dumps({"path": str(output), "bytes": output.stat().st_size,
                  "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
                  "circulant_representatives": len(ledger["circulants"]),
                  "regular_shards": len(ledger["regular_shards"])}))
