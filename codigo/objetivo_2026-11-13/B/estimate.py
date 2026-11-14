"""Conservative runtime estimate for the optional (n,d)=(14,6) cell, on VM."""
import json
from pathlib import Path
import sys

sample = json.loads(Path(sys.argv[1]).read_text())
if not sample["sample_only"] or len(sample["groups"]) != 1:
    raise ValueError("expected one sample group")
group = sample["groups"][0]
if (group["n"], group["degree"]) != (14, 6) or group["count"] <= 0:
    raise ValueError("wrong sample cell or empty sample")
# Meringer's connected census: 21,609,300; the sole disconnected graph is 2K7.
total = 21609301
workers = 12  # Two processes per pipeline, generator plus enumerator, <=24 CPU threads.
estimate = group["sum_wall_seconds"] / group["count"] * total / workers
result = {"sample_graphs": group["count"], "sample_shards": group["shards"],
          "target_graphs": total, "pipelines": workers, "safety_factor": 1.5,
          "estimated_wall_seconds": estimate,
          "conservative_wall_seconds": 1.5*estimate,
          "run_optional_cell": 1.5*estimate < 3*3600,
          "limitation": "Extrapolation of generator partitions, not a runtime guarantee"}
print(json.dumps(result, sort_keys=True))
