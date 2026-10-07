"""O1 — GATE cruzado del selector Σ de C3 (C3_estadistico_anclado_minimo.md) bajo las 4 operaciones
del filtro estándar: (1) k copias, (2) complemento, (3) G⊔Ḡ, (4) G⊔(G∨G).  Instrumento PROPIO:
no importa nada de C3; aritmética racional EXACTA (fractions).

Definiciones (de la nota de C3, reescritas desde la fuente):
  f = d − d̄1, q = Af, s = max d − min d, V = ‖f‖², Q = fᵀAf, λ = Q/V,
  r = q − (V/m)1 − λf, Σ = (|λ|/s − range(r)/s²) / max(1, |λ|/s);  M_u = Σ_v |r_u ⊕ r_v|, S = M − media(M).
Chequeos de identidad (criterio fijado ANTES: una falla = BLOQUEANTE para la nota de C3):
  (I1) q_u = (z̄ d_u + m d̄ − M_u)/2, z̄ = m − 2d̄;  (I2) media(q) = V/m;  (I3) r ⊥ 1, r ⊥ f;
  (I4) r = −(S − (c/V) f)/2, c = Σ f_u S_u;  (I5) Q = (z̄V − c)/2.
Transporte (afirmaciones de C3): copias ⟹ λ, range(r), Σ invariantes; complemento ⟹ λ_c = −1−λ, r_c = r.
Predicciones de O1 escritas ANTES de correr (O1_literatura_rutas §5sexies):
  (3) λ(G⊔Ḡ) = (n²δ² − V − nδ²)/(2(V + nδ²)), δ = d̄ − (n−1)/2   [= −½ si d̄ = (n−1)/2]
  (4) Σ(G⊔(G∨G)) ≈ 5/6 − O(s/n) para G de densidad ≈ ½ (bloques fabrican margen)
"""
import sys, os, glob, random
from fractions import Fraction as Fr

def stats(adj):
    m = len(adj)
    d = [sum(r) for r in adj]
    db = Fr(sum(d), m)
    f = [Fr(x) - db for x in d]
    q = [sum(f[v] for v in range(m) if adj[u][v]) for u in range(m)]
    s = max(d) - min(d)
    V = sum(x * x for x in f)
    Q = sum(f[u] * q[u] for u in range(m))
    if V == 0:
        return None
    lam = Q / V
    r = [q[u] - V / m - lam * f[u] for u in range(m)]
    rng = max(r) - min(r)
    # identidades
    rows = [tuple(a) for a in adj]
    M = [sum(sum(1 for k in range(m) if rows[u][k] != rows[v][k]) for v in range(m)) for u in range(m)]
    Mb = Fr(sum(M), m); S = [Fr(x) - Mb for x in M]
    zb = m - 2 * db
    ok = True
    ok &= all(q[u] == (zb * d[u] + m * db - M[u]) / 2 for u in range(m))          # I1
    ok &= (sum(q) / m == V / m)                                                    # I2
    ok &= (sum(r) == 0 and sum(r[u] * f[u] for u in range(m)) == 0)                # I3
    c = sum(f[u] * S[u] for u in range(m))
    ok &= all(r[u] == -(S[u] - (c / V) * f[u]) / 2 for u in range(m))             # I4
    ok &= (Q == (zb * V - c) / 2)                                                  # I5
    Sig = None
    if s > 0:
        Sig = (abs(lam) / s - rng / Fr(s * s)) / max(Fr(1), abs(lam) / s)
    return dict(m=m, s=s, V=V, lam=lam, rng=rng, Sig=Sig, ok=ok, db=db)

def comp(adj):
    m = len(adj); return [[0 if u == v else 1 - adj[u][v] for v in range(m)] for u in range(m)]

def du(a, b):
    n1, n2 = len(a), len(b)
    return [a[u] + [0] * n2 for u in range(n1)] + [[0] * n1 + b[u] for u in range(n2)]

def join(a, b):
    n1, n2 = len(a), len(b)
    return [a[u] + [1] * n2 for u in range(n1)] + [[1] * n1 + b[u] for u in range(n2)]

def copias(a, k):
    g = a
    for _ in range(k - 1): g = du(g, a)
    return g

def from_rows(bits, n):
    return [[(bits[u] >> v) & 1 for v in range(n)] for u in range(n)]

def leer_edgelist(p):
    n = None; E = []
    for l in open(p, encoding="utf-8"):
        if l.startswith("# n="): n = int(l.split()[1].split("=")[1])
        elif l.strip() and not l.startswith("#"):
            a, b = map(int, l.split()); E.append((a, b))
    adj = [[0] * n for _ in range(n)]
    for a, b in E: adj[a][b] = adj[b][a] = 1
    return adj

def fmt(x):
    return "—" if x is None else f"{float(x):+.4f}"

def main():
    base = []
    base.append(("X=K4⊔K2", from_rows([14, 13, 11, 7, 32, 16], 6)))
    base.append(("Y", from_rows([28, 44, 11, 7, 1, 2], 6)))
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "O2_extremales")
    for p in sorted(glob.glob(os.path.join(d, "*.edgelist")))[:10]:
        base.append(("O2:" + os.path.basename(p).replace(".edgelist", ""), leer_edgelist(p)))
    rnd = random.Random(2021)
    while len(base) < 22:
        n = rnd.choice([7, 8, 9, 10, 12]); p = rnd.choice([0.3, 0.5, 0.7])
        a = [[0] * n for _ in range(n)]
        for u in range(n):
            for v in range(u + 1, n):
                if rnd.random() < p: a[u][v] = a[v][u] = 1
        if len(set(sum(r) for r in a)) > 1:
            base.append((f"gnp n={n} p={p}", a))
    nid = 0; trans_fail = 0; pred_fail = 0
    print(f"{'grafo':34s} {'op':10s} {'m':>4s} {'s':>3s} {'λ':>9s} {'range r':>9s} {'Σ':>9s} id")
    filas_sig = []
    for name, G in base:
        n = len(G)
        sg = stats(G)
        if sg is None: continue
        ops = [("G", G), ("3 copias", copias(G, 3)), ("co(G)", comp(G)),
               ("G⊔Ḡ", du(G, comp(G))), ("G⊔(G∨G)", du(G, join(G, G)))]
        res = {}
        for on, H in ops:
            st = stats(H); res[on] = st
            if not st["ok"]: nid += 1
            print(f"{name[:34]:34s} {on:10s} {st['m']:4d} {st['s']:3d} {fmt(st['lam']):>9s} {fmt(st['rng']):>9s} {fmt(st['Sig']):>9s} {'ok' if st['ok'] else 'FALLA'}")
        # transporte afirmado por C3
        c3 = res["3 copias"]; cc = res["co(G)"]
        if not (c3["lam"] == sg["lam"] and c3["rng"] == sg["rng"] and c3["Sig"] == sg["Sig"]):
            trans_fail += 1; print("   ✘ copias no invariantes")
        if not (cc["lam"] == -1 - sg["lam"] and cc["rng"] == sg["rng"]):
            trans_fail += 1; print("   ✘ complemento: λ_c ≠ −1−λ o r_c ≠ r")
        # predicción (3)
        delta = sg["db"] - Fr(n - 1, 2); V = sg["V"]
        pred = (n * n * delta * delta - V - n * delta * delta) / (2 * (V + n * delta * delta))
        if res["G⊔Ḡ"]["lam"] != pred:
            pred_fail += 1; print(f"   ✘ predicción λ(G⊔Ḡ): {float(pred):+.4f} vs {float(res['G⊔Ḡ']['lam']):+.4f}")
        filas_sig.append((name, sg["Sig"], cc["Sig"], res["G⊔Ḡ"]["Sig"], res["G⊔(G∨G)"]["Sig"]))
        sys.stdout.flush()
    print(f"\nidentidades I1–I5 fallidas: {nid} · transporte C3 fallido: {trans_fail} · predicción (3) fallida: {pred_fail}")
    pos = [x for x in filas_sig if x[1] is not None and x[1] > 0]
    rompe3 = [x for x in pos if x[3] is not None and x[3] <= 0]
    simetr = [x for x in filas_sig if x[1] is not None and max(x[1], x[2]) > 0]
    rompe3s = [x for x in simetr if x[3] is not None and x[3] <= 0]
    fab4 = [x for x in filas_sig if x[1] is not None and x[1] <= 0 and x[4] is not None and x[4] > 0]
    print(f"Σ(G)>0: {len(pos)} / {len(filas_sig)};  de ésos, Σ(G⊔Ḡ)≤0: {len(rompe3)}")
    print(f"max(Σ(G),Σ(Ḡ))>0: {len(simetr)};  de ésos, Σ(G⊔Ḡ)≤0: {len(rompe3s)}")
    print(f"Σ(G)≤0 pero Σ(G⊔(G∨G))>0 (margen fabricado por (4)): {len(fab4)}")
    print("Σ(G⊔(G∨G)) por grafo:", ", ".join(f"{x[0][:10]}={float(x[4]):.3f}" for x in filas_sig if x[4] is not None))

if __name__ == "__main__":
    main()
