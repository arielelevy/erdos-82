"""Ayudante para la VM erdos3 via `az vm run-command invoke` (sin SSH: la regla NSG no admite la IP actual).
Uso:
  python vm.py run "<comando bash>"            # salida (ultimos ~4 KB)
  python vm.py runfile <script.sh>             # corre un script local
  python vm.py put <local> <remoto>            # sube (gzip+base64, por trozos)
  python vm.py get <remoto> <local>            # baja (gzip+base64, por trozos)
"""
import base64, gzip, json, os, subprocess, sys, tempfile

SUB = "<ID-AZURE-RETIRADO>"
AZ = ["az", "vm", "run-command", "invoke", "--subscription", SUB, "-g", "ERDOS_WUS2", "-n", "erdos3",
      "--command-id", "RunShellScript"]


def run(script: str) -> str:
    fd, path = tempfile.mkstemp(suffix=".sh")
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write(script)
    try:
        r = subprocess.run(" ".join(AZ) + f' --scripts "@{path}" -o json', shell=True,
                           capture_output=True)
    finally:
        os.remove(path)
    so = r.stdout.decode("utf-8", errors="replace"); se = r.stderr.decode("utf-8", errors="replace")
    if r.returncode != 0:
        raise SystemExit("AZ ERROR: " + se[-2000:])
    msg = json.loads(so)["value"][0]["message"]
    out = msg.split("[stdout]\n", 1)[-1]
    out, _, err = out.partition("\n[stderr]\n")
    if err.strip():
        out += "\n[stderr]\n" + err
    return out


def put(local: str, remote: str):
    data = base64.b64encode(gzip.compress(open(local, "rb").read())).decode()
    CH = 150000
    parts = [data[i:i + CH] for i in range(0, len(data), CH)] or [""]
    tmp = remote + ".b64part"
    for i, p in enumerate(parts):
        op = ">" if i == 0 else ">>"
        run(f"mkdir -p $(dirname {remote}); printf '%s' '{p}' {op} {tmp}\n")
    print(run(f"base64 -d {tmp} | gunzip > {remote} && rm {tmp} && chown azureuser:azureuser {remote} && wc -c {remote}"))


def get(remote: str, local: str):
    n = int(run(f"gzip -c {remote} | base64 -w0 > /tmp/_get.b64; wc -c < /tmp/_get.b64").strip().split()[-1])
    CH = 3800
    buf = []
    for off in range(0, n, CH):
        buf.append(run(f"tail -c +{off + 1} /tmp/_get.b64 | head -c {CH}").strip())
    data = "".join(buf)
    os.makedirs(os.path.dirname(os.path.abspath(local)), exist_ok=True)
    open(local, "wb").write(gzip.decompress(base64.b64decode(data)))
    print("bajado", local, os.path.getsize(local), "bytes")


if __name__ == "__main__":
    c = sys.argv[1]
    if c == "run":
        print(run(sys.argv[2]))
    elif c == "u":   # como azureuser, en ~/factory/codigo/factory_2026-11-13
        body = sys.argv[2] if sys.argv[2] != "-" else sys.stdin.read()
        print(run("sudo -u azureuser bash <<'__EOF__'\ncd /home/azureuser/factory/codigo/factory_2026-11-13\n"
                  "export J=/home/azureuser/julia-1.12.6/bin/julia PYV=/home/azureuser/venv/bin/python\n"
                  + body + "\n__EOF__\n"))
    elif c == "runfile":
        print(run(open(sys.argv[2], encoding="utf-8").read()))
    elif c == "put":
        put(sys.argv[2], sys.argv[3])
    elif c == "get":
        get(sys.argv[2], sys.argv[3])
