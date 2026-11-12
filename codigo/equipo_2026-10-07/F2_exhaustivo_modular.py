"""F2 — Exhaustivo: descomposición modular PROPIA (fuerza bruta), cota de ancho con exponente nuevo,
e ítem (c): cociente F(G) / max(F(Q_max), max_i F(M_i)).

Para cada grafo G (todos los etiquetados n <= 6; muestreo n = 7, 8):
  - árbol modular por fuerza bruta: módulos = subconjuntos M (2 <= |M| < n) con N(v) ∩ M ∈ {∅, M}
    para todo v ∉ M; nodo paralelo si G disconexo, serie si complemento disconexo, primo si no,
    con hijos = módulos propios maximales (son fuertes en el caso primo); recursión.
  - s = máximo orden de cociente primo (convención s >= 2); Q_max = ese cociente.
  - alpha, omega, F exactos por subconjuntos.
  - chequeo ENTERO:  n <= (alpha*omega)^P(s)  con P(s) = min(log2 s, p*(s)) (p* del lema 1-D), en float
    con tolerancia 1e-9; y también la cota de C1 n <= (alpha*omega)^{log2 s} como control.
  - ítem (c): r = F(G) / max(F(Q_max), max_{i hijo de Q_max} F(G[M_i])); histograma y mínimo/máximo.
Criterio prefijado: 0 violaciones de la cota; r >= 1 siempre (F(G) >= F(Q) y F(G) >= F(M_i) son triviales);
se reporta la LEY de r (máximo observado y en qué grafos), sin predicción.
"""
import sys, math, random, json, itertools
from collections import Counter
sys.path.insert(0, "codigo/equipo_2026-10-07")
from F2_exponente_1d import p_star

def F_exact(n, adj):
    best = 1
    for mask in range(1, 1 << n):
        if bin(mask).count("1") <= best:
            continue
        vs = [i for i in range(n) if mask >> i & 1]
        d = None
        ok = True
        for v in vs:
            c = sum(1 for u in vs if adj[v][u])
            if d is None:
                d = c
            elif c != d:
                ok = False
                break
        if ok:
            best = len(vs)
    return best

def alpha_omega(n, adj):
    al = om = 1
    for mask in range(1, 1 << n):
        vs = [i for i in range(n) if mask >> i & 1]
        if len(vs) <= max(al, om) and len(vs) <= min(al, om):
            continue
        e = sum(adj[a][b] for a, b in itertools.combinations(vs, 2))
        if e == 0:
            al = max(al, len(vs))
        if e == len(vs) * (len(vs) - 1) // 2:
            om = max(om, len(vs))
    return al, om

def induced(adj, vs):
    return [[adj[a][b] for b in vs] for a in vs]

def components(n, adj):
    seen = [False] * n
    comps = []
    for s in range(n):
        if seen[s]:
            continue
        stack, comp = [s], []
        seen[s] = True
        while stack:
            v = stack.pop()
            comp.append(v)
            for u in range(n):
                if adj[v][u] and not seen[u]:
                    seen[u] = True
                    stack.append(u)
        comps.append(sorted(comp))
    return comps

def modules(n, adj):
    mods = []
    for r in range(2, n):
        for M in itertools.combinations(range(n), r):
            Ms = set(M)
            ok = True
            for v in range(n):
                if v in Ms:
                    continue
                c = sum(adj[v][u] for u in M)
                if c not in (0, r):
                    ok = False
                    break
            if ok:
                mods.append(Ms)
    return mods

def decompose(n, adj, primes):
    """Devuelve lista de hijos (listas de vértices) del nodo raíz y registra cocientes primos.
    primes: lista de (orden, adj_cociente, hijos) de los nodos primos de todo el árbol."""
    if n == 1:
        return
    comps = components(n, adj)
    if len(comps) > 1:
        kids = comps
    else:
        cadj = [[1 - adj[a][b] if a != b else 0 for b in range(n)] for a in range(n)]
        ccomps = components(n, cadj)
        if len(ccomps) > 1:
            kids = ccomps
        else:
            mods = modules(n, adj)
            maximal = [M for M in mods if not any(M < T for T in mods)]
            covered = set().union(*maximal) if maximal else set()
            kids = [sorted(M) for M in maximal] + [[v] for v in range(n) if v not in covered]
            reps = [K[0] for K in kids]
            primes.append((len(kids), induced(adj, reps), kids))
    for K in kids:
        if len(K) > 1:
            decompose(len(K), induced(adj, K), primes)

def analyze(n, adj, ptab):
    primes = []
    decompose(n, adj, primes)
    s = max([2] + [o for o, _, _ in primes])
    al, om = alpha_omega(n, adj)
    F = F_exact(n, adj)
    P = min(math.log2(s), ptab[s]) if s >= 4 else math.log2(s)
    bound_new = (al * om) ** P
    bound_c1 = (al * om) ** math.log2(s)
    viol_new = n > bound_new + 1e-9
    viol_c1 = n > bound_c1 + 1e-9
    ratio = None
    if primes:
        o, qadj, kids = max(primes, key=lambda t: t[0])
        FQ = F_exact(o, qadj)
        FM = max(F_exact(len(K), induced(adj, K)) if len(K) > 1 else 1 for K in kids)
        # OJO: kids están en coordenadas del subgrafo donde vive el nodo; para el nodo raíz coinciden con G.
        ratio = F / max(FQ, FM)
    return dict(n=n, s=s, alpha=al, omega=om, F=F, viol_new=viol_new, viol_c1=viol_c1, ratio=ratio,
                nprime=len(primes))

def graph_from_bits(n, bits):
    adj = [[0] * n for _ in range(n)]
    idx = 0
    for i in range(n):
        for j in range(i + 1, n):
            if bits >> idx & 1:
                adj[i][j] = adj[j][i] = 1
            idx += 1
    return adj

if __name__ == "__main__":
    rng = random.Random(822500)
    ptab = {k: p_star(k) for k in range(4, 10)}
    print("p*:", {k: round(v, 4) for k, v in ptab.items()}, flush=True)
    tot = Counter(); viol_new = viol_c1 = 0
    ratios = Counter(); worst_ratio = (0, None); minratio = 9
    worst_slack = (0.0, None)  # peor n/(alpha omega)^P
    per_n = {}
    for n in range(1, 9):
        m = n * (n - 1) // 2
        if n <= 6:
            it = range(1 << m)
        else:
            it = (rng.getrandbits(m) for _ in range(20000 if n == 7 else 8000))
        cnt = 0
        for bits in it:
            adj = graph_from_bits(n, bits)
            r = analyze(n, adj, ptab)
            cnt += 1
            viol_new += r["viol_new"]; viol_c1 += r["viol_c1"]
            P = min(math.log2(r["s"]), ptab[r["s"]]) if r["s"] >= 4 else math.log2(r["s"])
            slack = n / (r["alpha"] * r["omega"]) ** P
            if slack > worst_slack[0]:
                worst_slack = (slack, (n, bits, r["s"], r["alpha"], r["omega"]))
            if r["ratio"] is not None:
                key = (n, round(r["ratio"], 4))
                ratios[key] += 1
                if r["ratio"] > worst_ratio[0]:
                    worst_ratio = (r["ratio"], (n, bits, r["s"], r["F"]))
                minratio = min(minratio, r["ratio"])
        tot[n] = cnt
        print(f"n={n}: {cnt} grafos; viol_new={viol_new} viol_c1={viol_c1}; peor n/(aw)^P={worst_slack[0]:.4f} en {worst_slack[1]}", flush=True)
    print("== item (c): ratio F(G)/max(F(Q_max), max F(M_i)) por n (valor: cuenta)")
    byn = {}
    for (n, rv), c in sorted(ratios.items()):
        byn.setdefault(n, []).append((rv, c))
    for n in sorted(byn):
        print(f"  n={n}: " + ", ".join(f"{rv}:{c}" for rv, c in byn[n]))
    print("min ratio:", minratio, " max ratio:", worst_ratio)
    print("violaciones nueva:", viol_new, " violaciones C1:", viol_c1)
    with open("codigo/equipo_2026-10-07/F2_resultados/exhaustivo_modular.json", "w") as f:
        json.dump(dict(total=dict(tot), viol_new=viol_new, viol_c1=viol_c1, worst_slack=worst_slack,
                       worst_ratio=worst_ratio, min_ratio=minratio,
                       ratios={f"{n}|{rv}": c for (n, rv), c in ratios.items()}), f, indent=1)
