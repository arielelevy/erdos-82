"""
test_all_claims.py — Suite de verificacion de TODAS las afirmaciones del writeup.

Cada test comprueba una afirmacion concreta y reporta PASA/FALLA.
Correr:  python test_all_claims.py
"""
import json
import io
import numpy as np
from itertools import combinations

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    tag = "PASA" if ok else "FALLA"
    extra = "  (" + detail + ")" if detail else ""
    print("  [" + tag + "] " + name + extra, flush=True)


from erdos82_core import random_graph, f_exact
from solver_ilp import f_ilp, f_ilp_for_degree_witness
from modular_ladder import compute_Mq, is_q_modular

rng = np.random.default_rng(0)

print("=" * 72)
print("1) SOLVER: f_ilp == f_exact (fuerza bruta)")
bad = 0
for n in [8, 10, 12]:
    for sd in range(3):
        G = random_graph(n, 0.5, seed=sd * 7 + n)
        if f_ilp(G, time_limit_per_d=8) != f_exact(G):
            bad += 1
check("f_ilp coincide con fuerza bruta", bad == 0, str(9 - bad) + "/9")

print()
print("2) CRITERIO TERMINAL: U q-modular con |U| <= q  =>  G[U] regular")
bad = 0
tested = 0
for t in range(300):
    n = int(rng.integers(6, 12))
    G = random_graph(n, 0.5, seed=int(rng.integers(10 ** 6)))
    q = int(rng.integers(2, 7))
    U = sorted(rng.choice(n, size=min(q, n), replace=False).tolist())
    if is_q_modular(G, U, q) and len(U) <= q:
        tested += 1
        degs = G[np.ix_(U, U)].sum(1)
        if len(set(degs.tolist())) != 1:
            bad += 1
check("criterio terminal", bad == 0, str(tested) + " casos q-modulares, " + str(bad) + " fallas")

print()
print("3) PROP A: q-modularidad invariante bajo complemento")
bad = 0
for t in range(200):
    n = int(rng.integers(6, 12))
    G = random_graph(n, float(rng.uniform(0.3, 0.7)), seed=int(rng.integers(10 ** 6)))
    Gc = (1 - G - np.eye(n, dtype=int)).astype(int)
    U = sorted(rng.choice(n, size=int(rng.integers(2, n + 1)), replace=False).tolist())
    for q in [2, 3, 4, 8]:
        if is_q_modular(G, U, q) != is_q_modular(Gc, U, q):
            bad += 1
check("M_q(G) = M_q(complemento)", bad == 0, "800 chequeos")

print()
print("4) IDENTIDAD 5.1: s mod 4 = 2*Q + L")
bad = 0
G = random_graph(24, 0.5, seed=3)
for t in range(1500):
    R = set(np.where(rng.random(24) < 0.5)[0].tolist())
    v = int(rng.integers(24))
    NvR = [u for u in range(24) if G[v, u] and u in R]
    s = len(NvR)
    Q = sum(1 for _ in combinations(NvR, 2)) % 2
    if (2 * Q + s % 2) % 4 != s % 4:
        bad += 1
check("identidad del acarreo", bad == 0, "1500 tests")

print()
print("5) GALLAI: Mx=diag(M) soluble; particion todo-par")
from gallai_mechanism import f2_solve
bad_s = 0
bad_p = 0
for t in range(150):
    n = int(rng.integers(5, 13))
    G = random_graph(n, 0.5, seed=int(rng.integers(10 ** 6)))
    d = G.sum(1)
    M = (G + np.diag(d % 2)) % 2
    x = f2_solve(M, np.diag(M).copy())
    if x is None:
        bad_s += 1
        continue
    V1 = [v for v in range(n) if x[v]]
    V2 = [v for v in range(n) if not x[v]]
    e1 = (not V1) or np.all(G[np.ix_(V1, V1)].sum(1) % 2 == 0)
    e2 = (not V2) or np.all(G[np.ix_(V2, V2)].sum(1) % 2 == 0)
    if not (e1 and e2):
        bad_p += 1
check("Mx=diag(M) siempre soluble", bad_s == 0, "150 grafos")
check("particion de Gallai todo-par en ambos lados", bad_p == 0, "150 grafos")

print()
print("6) PROP B y C: blow-ups")


def blowup(H, t):
    n = H.shape[0]
    B = np.kron(H, np.ones((t, t), dtype=int))
    np.fill_diagonal(B, 0)
    for v in range(n):
        for a in range(t):
            for b in range(t):
                if a != b:
                    B[t * v + a, t * v + b] = 0
    return B


bad_B = 0
for t in range(60):
    n = int(rng.integers(5, 9))
    H = random_graph(n, 0.5, seed=int(rng.integers(10 ** 6)))
    found = None
    for size in range(n, 1, -1):
        for U in combinations(range(n), size):
            if np.all(H[np.ix_(list(U), list(U))].sum(1) % 2 == 1):
                found = list(U)
                break
        if found:
            break
    if not found:
        continue
    for k in [2, 3]:
        tt = 2 ** (k - 1)
        q = 2 ** k
        B = blowup(H, tt)
        UB = [v * tt + i for v in found for i in range(tt)]
        degs = B[np.ix_(UB, UB)].sum(1)
        if not (len(set((degs % q).tolist())) == 1 and degs[0] % q == tt):
            bad_B += 1
check("Prop B: blow-up de conjunto impar es 2^k-modular", bad_B == 0)

from twin_reduction import gallai_mod2_subset, blowup2
bad_C = 0
ratios = []
for t in range(30):
    m = int(rng.integers(5, 11))
    H = random_graph(m, 0.5, seed=int(rng.integers(10 ** 6)))
    G2 = blowup2(H)
    S = gallai_mod2_subset(H)
    if S is None:
        continue
    U = [2 * v + i for v in S for i in (0, 1)]
    if U:
        degs = G2[np.ix_(U, U)].sum(1)
        if not np.all(degs % 4 == 0):
            bad_C += 1
        ratios.append(len(U) / G2.shape[0])
mean_ratio = float(np.mean(ratios)) if ratios else 0.0
check("Prop C: Gallai mod 4 en 2-blow-ups", bad_C == 0,
      "ratio medio " + format(mean_ratio, ".2f") + ", >=0.5: " + str(mean_ratio >= 0.5))

print()
print("7) LEMA 7.1: absorcion por vecinos privados")
from modular_ladder import absorber_can_fix
bad_71 = 0
applies = 0
for t in range(60):
    n = int(rng.integers(16, 24))
    G = random_graph(n, 0.5, seed=int(rng.integers(10 ** 6)))
    k = int(rng.integers(1, 3))
    w = int(rng.integers(9, 13))
    perm = rng.permutation(n)
    W = perm[:w].tolist()
    rest = perm[w:].tolist()
    if len(rest) < k:
        continue
    bad_v = rest[:k]
    targets = [int(x) for x in rng.integers(0, 4, size=k)]
    ok_priv = True
    for i, v in enumerate(bad_v):
        others = [u for j, u in enumerate(bad_v) if j != i]
        priv = [x for x in W if G[v, x] and not any(G[u, x] for u in others)]
        if len(priv) < 3:
            ok_priv = False
    if ok_priv:
        applies += 1
        if not absorber_can_fix(G, W, bad_v, targets):
            bad_71 += 1
check("Lema 7.1 (hipotesis => existe correccion)", bad_71 == 0,
      str(applies) + " casos aplicables")

print()
print("8) MONOTONIA: todo 2q-modular es q-modular")
bad_m = 0
tested_m = 0
for t in range(200):
    n = int(rng.integers(8, 14))
    G = random_graph(n, 0.5, seed=int(rng.integers(10 ** 6)))
    U = sorted(rng.choice(n, size=int(rng.integers(2, n + 1)), replace=False).tolist())
    for q in [2, 3, 4]:
        if is_q_modular(G, U, 2 * q):
            tested_m += 1
            if not is_q_modular(G, U, q):
                bad_m += 1
check("2q-modular implica q-modular", bad_m == 0, str(tested_m) + " casos")

print()
print("9) IDENTIDAD DE PROMEDIADO: suma sobre triangulos = 4*K4")
from averaging_proof import count_T3_K4
bad_avg = 0
for t in range(25):
    n = int(rng.integers(8, 14))
    K = random_graph(n, 0.5, seed=int(rng.integers(10 ** 6)))
    T3, K4 = count_T3_K4(K)
    tot = 0
    for a, b, c in combinations(range(n), 3):
        if K[a, b] and K[a, c] and K[b, c]:
            tot += sum(1 for e in range(n)
                       if e not in (a, b, c) and K[e, a] and K[e, b] and K[e, c])
    if tot != 4 * K4:
        bad_avg += 1
check("identidad de promediado exacta", bad_avg == 0, "25 grafos")

print()
print("10) VALORES CERTIFICADOS: testigos con F=6 para n=18..22")
for n in [18, 19, 20, 21, 22]:
    G = None
    for p in ["resultados_funsearch/certify_n" + str(n) + ".json",
              "resultados_funsearch/frontier_n" + str(n) + ".json"]:
        try:
            d = json.load(io.open(p, encoding="utf-8"))
            up = np.array(d["best_graph_upper"], dtype=int)
            G = up + up.T
            break
        except Exception:
            continue
    if G is None:
        check("testigo n=" + str(n), False, "archivo no hallado")
        continue
    md = int(G.sum(1).max())
    best = 1
    for deg in range(md + 1):
        sz, _ = f_ilp_for_degree_witness(G, deg, time_limit=45, lower_bound=0)
        best = max(best, sz)
    check("F(testigo n=" + str(n) + ") == 6", best == 6, "F=" + str(best))

print()
print("=" * 72)
passed = sum(1 for _, ok, _ in results if ok)
print("RESULTADO: " + str(passed) + "/" + str(len(results)) + " tests PASAN")
for name, ok, det in results:
    if not ok:
        print("   FALLA: " + name + " (" + det + ")")
