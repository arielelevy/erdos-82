"""F4: cota exacta de la familia afín: 2(rho_aff* - 1/2) <= 2*min|q_u - q_v|/s^2 sobre pares (d_u=d_max, d_v=d_min).
Se contrasta con el rho_aff* medido (F4_selector_primo.log)."""
import json, itertools
from pathlib import Path
from fractions import Fraction as Fr
EXT = Path("O2_extremales")
def read(path, n):
    rows=[0]*n
    for line in path.read_text().splitlines():
        s=line.strip()
        if not s or s.startswith("#"): continue
        u,v=map(int,s.split()); rows[u]|=1<<v; rows[v]|=1<<u
    return rows
meas = {}
for line in Path("F4_selector_primo.log").read_text(encoding="utf-8").splitlines():
    if line.startswith("{") and '"archivo"' in line:
        d=json.loads(line); meas[d["archivo"]]=d["rho_aff"]
for it in [json.loads(l) for l in (EXT/"certificados.jsonl").read_text().splitlines() if l.strip()]:
    rows=read(EXT/it["archivo"],it["n"]); n=it["n"]
    d=[bin(r).count("1") for r in rows]; s=max(d)-min(d)
    f=[Fr(n*x-sum(d),n) for x in d]
    q=[sum(f[v] for v in range(n) if rows[u]>>v&1) for u in range(n)]
    top=[u for u in range(n) if d[u]==max(d)]; bot=[u for u in range(n) if d[u]==min(d)]
    dq=min(abs(q[u]-q[v]) for u in top for v in bot)  # cota con MIN sobre pares extremos (la mas fuerte)
    bound=2*dq/Fr(s*s)
    eps=2*(meas.get(it["archivo"],0.5)-0.5)
    print(f'{it["archivo"]:34s} n={n:2d} s={s:2d} Δq_ext={float(dq):6.2f} cota 2Δq/s²={float(bound):.4f}  ε_aff medido={eps:.4f}  {"OK" if eps<=float(bound)+1e-9 else "VIOLA"}')
