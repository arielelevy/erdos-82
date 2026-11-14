"""Remote-only orchestration of the two independent certificate calculations."""
import base64
import gzip
import hashlib
import json
import socket
import subprocess
import sys
import time
from pathlib import Path

folder = Path(__file__).resolve().parent
witness = folder / "witness.json"
started = time.monotonic()
outputs = {}
for name in ("construct.py", "audit.py"):
    result = subprocess.run([sys.executable, str(folder / name), str(witness)],
                            capture_output=True, text=True, check=True, timeout=60)
    outputs[name] = json.loads(result.stdout)
bundle = {"hostname": socket.gethostname(), "python": sys.version,
          "seconds": time.monotonic() - started, "outputs": outputs,
          "sources": {name: hashlib.sha256((folder / name).read_bytes()).hexdigest()
                      for name in ("construct.py", "audit.py", "remote_run.py")},
          "witness_json": witness.read_text(encoding="utf-8")}
data = gzip.compress(json.dumps(bundle, sort_keys=True, separators=(",", ":")).encode())
print("C_DATA=" + base64.b64encode(data).decode())
print("C_EXIT=0")
