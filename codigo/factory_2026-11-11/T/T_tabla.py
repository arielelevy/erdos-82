# Frente T -- tablas a partir de los logs del recocido y del exhaustivo (solo lectura de texto).
#   python T_tabla.py <dir logs> <dir datos>  > datos/tabla_T.md ; escribe ademas datos/cert_instancias.txt
import sys, glob, os, re, math, csv
from collections import defaultdict
logs, datos = sys.argv[1], sys.argv[2]

def kv(line):
    d = {}
    for tok in line.split():
        if "=" in tok:
            k, v = tok.split("=", 1); d[k] = v
    return d

recs = []          # (n, F, h1, origen, tope, seed, g)
fonly = defaultdict(list)
for f in sorted(glob.glob(os.path.join(logs, "*.log"))):
    b = os.path.basename(f)
    if b.startswith("t_"): continue
    for line in open(f, encoding="utf-8", errors="replace"):
        if line.startswith("FIN "):
            d = kv(line)
            recs.append((int(d["n"]), int(d["F"]), int(d["h1"]), b + ":" + d["clase"], int(d["tope"]), int(d["seed"]), d["g"]))
        elif line.startswith("FONLY "):
            d = kv(line)
            recs.append((int(d["n"]), int(d["Fmin"]), int(d["h1"]), b + ":F", -1, int(d["seed"]), d["g"]))
            fonly[int(d["n"])].append(int(d["Fmin"]))

# exhaustivo
exh = {}
for f in sorted(glob.glob(os.path.join(datos, "exh_tabla_n*.csv"))):
    for r in csv.DictReader(open(f)):
        n, F, h = int(r["n"]), int(r["F"]), int(r["h1"])
        exh.setdefault(n, {})
        exh[n][F] = min(exh[n].get(F, 99), h)

print("## Exhaustivo (exacto): min h1 con F <= c\n")
print("| n | grafos spread 2 | Fmin | min h1 (sin tope) | h1/n | h1-n/2 | tope=Fmin+1 | min h1 con F<=tope | con F<=Fmin | curva c: min h1 |")
print("|---|---|---|---|---|---|---|---|---|---|")
for n in sorted(exh):
    tot = sum(int(r["cuenta"]) for r in csv.DictReader(open(os.path.join(datos, f"exh_tabla_n{n}.csv"))))
    Fs = sorted(exh[n]); Fmin = Fs[0]
    cum = {}; cur = 99
    for F in Fs:
        cur = min(cur, exh[n][F]); cum[F] = cur
    hall = cum[Fs[-1]]
    tope = Fmin + 1
    ht = cum[max(F for F in Fs if F <= tope)]
    print(f"| {n} | {tot} | {Fmin} | {hall} | {hall/n:.3f} | {hall-n/2:.1f} | {tope} | {ht} | {cum[Fmin]} | " + " ".join(f"{F}:{cum[F]}" for F in Fs) + " |")

print("\n## Recocido (cotas de busqueda: cada entrada es un testigo, min verdadero <= entrada)\n")
print("| n | Fmin hallado (solo-F) | tope | (i) min h1 sin tope [F del testigo] | h1/n-1/2 | (ii) min h1 con F<=tope [F] | h1/n-1/2 | (h1-n/2) (i)/(ii) | (h1/n-1/2)*F en (ii) | (2h1/n-1)*F/ln n en (ii) |")
print("|---|---|---|---|---|---|---|---|---|---|")
inst = []
byn = defaultdict(list)
for r in recs: byn[r[0]].append(r)
for n in sorted(byn):
    if n in exh and n < 12: continue
    rs = byn[n]
    Fmin = min(r[1] for r in rs)
    tope = Fmin + 1
    bi = min(rs, key=lambda r: (r[2], r[1]))
    rt = [r for r in rs if r[1] <= tope]
    bii = min(rt, key=lambda r: (r[2], r[1]))
    print(f"| {n} | {Fmin} | {tope} | {bi[2]} [F={bi[1]}] | {bi[2]/n-0.5:.3f} | {bii[2]} [F={bii[1]}] | {bii[2]/n-0.5:.3f} | {bi[2]-n/2:.0f} / {bii[2]-n/2:.0f} | {(bii[2]/n-0.5)*bii[1]:.2f} | {(2*bii[2]/n-1)*bii[1]/math.log(n):.2f} |")
    inst.append((f"n{n}_i", n, bi[2], bi[1], bi[6])); inst.append((f"n{n}_ii", n, bii[2], bii[1], bii[6]))
    bf = min(rs, key=lambda r: (r[1], r[2]))
    inst.append((f"n{n}_Fmin", n, bf[2], bf[1], bf[6]))

print("\n## Curva del recocido: min h1 hallado entre testigos con F <= c (acumulado)\n")
for n in sorted(byn):
    if n in exh and n < 12: continue
    rs = byn[n]; Fs = sorted(set(r[1] for r in rs)); cur = 99; out = []
    for F in Fs:
        cur = min(cur, min(r[2] for r in rs if r[1] == F)); out.append(f"F<={F}: {cur} (prod {(cur/n-0.5)*F:.2f})")
    print(f"- n={n}: " + "; ".join(out))

print("\n## Por corrida: min y distribucion de h1 final por (n, clase, tope)\n")
grp = defaultdict(list)
for r in recs:
    if r[3].endswith(":F"): continue
    grp[(r[0], r[3], r[4])].append((r[2], r[1], r[5]))
for k in sorted(grp):
    v = sorted(grp[k], key=lambda t: t[2])
    print(f"- n={k[0]} {k[1]} tope={k[2]}: " + " ".join(f"s{s}:{h}(F{F})" for h, F, s in v))
print("\n## Solo-F: F minimo por semilla\n")
for n in sorted(fonly):
    print(f"- n={n}: {sorted(fonly[n])}")

with open(os.path.join(datos, "cert_instancias.txt"), "w") as fo:
    seen = set()
    for ident, n, h, F, g in inst:
        if g in seen: continue
        seen.add(g); fo.write(f"{ident} {n} {h} {F} {g}\n")
