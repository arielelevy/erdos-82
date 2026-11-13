# Frente S -- extrae el mejor testigo (menor val, luego menor nopt) de cada log FIN y escribe instancias
# para T_certifica.py ("id n h F hexrows"; h = h1 del log si spread = 2, F del log).
#   python S_extrae.py <salida_instancias.txt> <log1> [<log2> ...]
import re, sys, os

out = sys.argv[1]
rows = []
for path in sys.argv[2:]:
    best = None
    for ln in open(path, encoding="utf-8"):
        if not ln.startswith("FIN "):
            continue
        kv = dict(re.findall(r"(\w+)=(\S+)", ln))
        key = (int(kv["val"]), int(kv["nopt"]))
        if best is None or key < best[0]:
            best = (key, kv)
    if best is None:
        continue
    kv = best[1]
    n = int(kv["n"]); s = int(kv["spread"])
    h = int(kv["F1"]) if s in (2, 3) else -1
    ident = os.path.basename(path).replace(".log", "") + "_seed" + kv["seed"] + "_" + kv["fam"]
    rows.append(f"{ident} {n} {h} {kv['F']} {kv['g']}")
with open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(rows) + "\n")
print(len(rows), "instancias ->", out)
