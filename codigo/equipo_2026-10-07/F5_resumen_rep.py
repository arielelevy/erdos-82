"""F5_resumen_rep.py — resume tanda2/rep/rep_*.jsonl: por (n, semilla, signo) ρ libre y restringida, F, aceptados,
tope; y aplica el CRITERIO fijado antes de medir: la curva restringida es plana si su pendiente en n (ajuste por
mínimos cuadrados de |ρ| sobre n) es < 1/3 de la libre, para 3/3 semillas, por signo. F5, sin gate."""
import json, glob, math
D = r"D:\Apps\Teorema\codigo\equipo_2026-10-07\O2_extremales\tanda2\rep"
rows = []
for p in glob.glob(D + r"\rep_*.jsonl"):
    if "abortada" in p: continue
    for l in open(p, encoding="utf-8"):
        if l.strip() and '"sc"' in l: rows.append(json.loads(l))
rows.sort(key=lambda r: (r["n"], r["signo"], r["sc"]))
print("| n | cap | sc | signo | ρ libre (F, acc/prop) | ρ restr. (F, acc, rechF, prop, tope) | restr/libre |")
print("|---|---|---|---|---|---|---|")
for r in rows:
    L, R = r["libre"], r["restringida"]
    print(f"| {r['n']} | {r['etq'].split('_F')[-1]} | {r['sc']} | {r['signo']:+d} | {L['rho']:+.3f} ({L['F']}, {L['acc']}/{L['prop']}) | "
          f"{R['rho']:+.3f} ({R['F']}, {R['acc']}, {R['rechF']}, {R['prop']}, {'TOPE' if R['tope'] else 'ok'}) | {R['rho']/L['rho']:.2f} |")

def pendiente(xs, ys):
    if len(set(xs)) < 2: return float("nan")
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)

SERIES = {"O2 (F0 = base DM de O2: 10/11/12; F0/log2n = 2,0/2,1/2,1)": {32: "10", 40: "11", 48: "12"},
          "ajustada (F0 = minimo por SA: 8/9; F0/log2n = 1,6/1,7; n=48 sin base)": {32: "8", 40: "9"}}
for nombre, caps in SERIES.items():
    print(f"\nCriterio prefijado [serie {nombre}]: pendiente(|rho| restr. vs n) < 1/3 pendiente(|rho| libre vs n), por semilla y signo")
    sel = [r for r in rows if caps.get(r["n"]) == r["etq"].split("_F")[-1]]
    for signo in (1, -1):
        ok = 0; tot = 0
        for sc in sorted({r["sc"] for r in sel}):
            g = [r for r in sel if r["sc"] == sc and r["signo"] == signo]
            ns = [r["n"] for r in g]
            if len(set(ns)) < 2: continue
            pL = pendiente(ns, [abs(r["libre"]["rho"]) for r in g]); pR = pendiente(ns, [abs(r["restringida"]["rho"]) for r in g])
            plano = pR < pL / 3; tot += 1; ok += plano
            print(f"  signo {signo:+d} sc {sc}: n={ns} libre pend={pL:+.3f} restr pend={pR:+.3f} ratio={pR/pL if pL else float('nan'):.2f} -> {'PLANA' if plano else 'no plana'}")
        if tot: print(f"  signo {signo:+d}: plana en {ok}/{tot} semillas{' => CRITERIO CUMPLIDO' if ok == tot and tot >= 3 else ''}")
