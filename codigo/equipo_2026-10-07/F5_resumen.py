"""F5_resumen.py — resume O2_extremales/tanda2/modular.jsonl (+ BG_extremales.jsonl) en tablas Markdown.
Agrega por grafo |Q_max|/sqrt(n), log2 s, P(s) = ln s/ln ln s (exponente de F2) y la cota n <= (alpha*omega)^p.
F5 (Claude Fable 5.1), sin gate. uso: python F5_resumen.py"""
import json, math, statistics as st
D = r"D:\Apps\Teorema\codigo\equipo_2026-10-07\O2_extremales\tanda2"
rows = [json.loads(l) for l in open(D + r"\modular.jsonl", encoding="utf-8") if l.strip()]
bg = {}
try:
    for l in open(D + r"\BG_extremales.jsonl", encoding="utf-8"):
        if l.strip(): r = json.loads(l); bg[r["archivo"].replace(".edgelist", "")] = r
except FileNotFoundError: pass
def P(s): return math.log(s) / math.log(math.log(s)) if s > math.e else float("nan")
def fila(r):
    n, s = r["n"], r["s"]; aw = r["alpha"] * r["omega"]
    p2 = math.log2(s); pf = P(s)
    c2 = aw ** p2 >= n; cf = aw ** pf >= n if pf == pf else None
    return n, s, r["F"], r["F_Qmax"], r["alpha"], r["omega"], round(s / math.sqrt(n), 2), round(p2, 2), round(pf, 2), c2, cf
print("## (a) extremales (9 certificados + escalera n=24..26) y bases DM de O2")
print("| grafo | n | s=|Q_max| | primo | F | F(Q) | α | ω | s/√n | log₂s | P(s) | n≤(αω)^{log₂s} | n≤(αω)^{P(s)} | B(1) | B(2) | B(⌈log₂n⌉) |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    g = r["grafo"]
    if g.startswith(("aditivo", "gnp")) or ("cons" in g or "libre" in g): continue
    n, s, F, FQ, a, w, sq, p2, pf, c2, cf = fila(r)
    b = bg.get(g, {}); k = int(math.ceil(math.log2(n)))
    print(f"| {g} | {n} | {s} | {'sí' if r['primo'] else 'NO'} | {F} | {FQ} | {a} | {w} | {sq} | {p2} | {pf} | {c2} | {cf} | {b.get('B_1','')} | {b.get('B_2','')} | {b.get(f'B_{k}','')} |")
print("\n## extremos de fibra de O2 (fibra_esc)")
print("| grafo | n | s | primo | F | F(Q) | nodos |")
print("|---|---|---|---|---|---|---|")
for r in rows:
    g = r["grafo"]
    if "cons" in g or "libre" in g:
        print(f"| {g} | {r['n']} | {r['s']} | {'sí' if r['primo'] else 'NO'} | {r['F']} | {r['F_Qmax']} | {r['nodos']} |")
print("\n## (b)/(c) modelos, 50 semillas apareadas por n (las que ya terminaron)")
print("| modelo | n | muestras | primos | s mediana [min,max] | s/√n mediana | F media [min,max] | F(Q)=F | n≤(αω)^{P(s)} |")
print("|---|---|---|---|---|---|---|---|---|")
for mod in ("aditivo", "gnp"):
    for n in (24, 32, 48):
        g = [r for r in rows if r["grafo"].startswith(f"{mod}_n{n}_")]
        if not g: continue
        ss = [r["s"] for r in g]; Fs = [r["F"] for r in g]
        pr = sum(r["primo"] for r in g); eq = sum(r["F_Qmax"] == r["F"] for r in g)
        cf = sum(fila(r)[10] for r in g)
        print(f"| {mod} | {n} | {len(g)} | {pr} | {st.median(ss)} [{min(ss)},{max(ss)}] | {round(st.median(ss)/math.sqrt(n),2)} | {round(st.mean(Fs),2)} [{min(Fs)},{max(Fs)}] | {eq}/{len(g)} | {cf}/{len(g)} |")
noprimos = [r for r in rows if not r["primo"]]
print(f"\nno primos: {len(noprimos)} de {len(rows)}")
for r in noprimos: print("  ", r["grafo"], "n", r["n"], "s", r["s"], "ordenes", r["ordenes_primos"], "F", r["F"], "F(Q)", r["F_Qmax"], "nodos", r["nodos"])
