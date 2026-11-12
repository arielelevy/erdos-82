"""F4_selector_primo.py — instrumento propio de F4 (Claude Fable 5.1, tanda 2, 2026-10-07). SIN GATE.

Sobre el cociente primo máximo Q de cada host (descomposición modular propia, en Python; se cruza con
F4_cociente.jl), mide CUATRO retenciones del mismo paso de halving (spread(Q[S]) <= s/2):

  rho_aff*  : mejor selector AFÍN x = rho*1 - alpha*f/s, control range(Ax) sobre TODO V, E=0 (LP en (rho,alpha))
  rho_LP*   : mejor x en [0,1]^Q fraccional, control sobre TODO V, E=0 (LP, GLOP)
  rho_band  : mejor BANDA de grados S={u: a<=d<=b} con spread(Q[S]) <= floor(s/2) (entero, determinista)
  rho_opt   : B_Q(floor(s/2))/|Q|, óptimo entero (CP-SAT, OPTIMAL exigido)

más (lambda, R, Sigma, Sigma_sym) de C3 §12/13. Corpus: los 9 extremales certificados de O2;
controles: modelo aditivo DM (p = 1/4 + (i+j+1)/(4n)) y G(n,1/2), semillas apareadas iguales a C3.
Criterio prefijado en TANDA2_PIZARRA [F4 23:05].
"""
import itertools
import json
import math
import random
import sys
import time
from fractions import Fraction as Fr
from pathlib import Path

from ortools.linear_solver import pywraplp
from ortools.sat.python import cp_model

NON_OPT = 0
HERE = Path(__file__).resolve().parent
EXT = HERE / "O2_extremales"


# ---------------- grafos ----------------
def read_graph(path, n):
    rows = [0] * n
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        u, v = map(int, s.split())
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    return rows


def complement(rows):
    n = len(rows)
    m = (1 << n) - 1
    return [(m ^ r) & ~(1 << u) for u, r in enumerate(rows)]


def induced(rows, verts):
    return [sum(1 << j for j, v in enumerate(verts) if rows[u] >> v & 1) for u in verts]


def components(rows, mask):
    out = []
    rem = mask
    while rem:
        start = (rem & -rem).bit_length() - 1
        found = 1 << start
        frontier = found
        while frontier:
            u = (frontier & -frontier).bit_length() - 1
            frontier &= frontier - 1
            nb = rows[u] & mask & ~found
            found |= nb
            frontier |= nb
        out.append(found)
        rem &= ~found
    return out


def closure(rows, mask, m):
    while True:
        new = m
        rem = mask & ~m
        while rem:
            x = (rem & -rem).bit_length() - 1
            rem &= rem - 1
            a = rows[x] & m
            if a and a != m:
                new |= 1 << x
        if new == m:
            return m
        m = new


def prime_children(rows, mask):
    verts = [u for u in range(len(rows)) if mask >> u & 1]
    parent = {v: v for v in verts}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    for u, v in itertools.combinations(verts, 2):
        if find(u) == find(v):
            continue
        c = closure(rows, mask, (1 << u) | (1 << v))
        if c == mask:
            continue
        root = find(u)
        cc = c
        while cc:
            x = (cc & -cc).bit_length() - 1
            cc &= cc - 1
            rx = find(x)
            if rx != root:
                parent[rx] = root
    groups = {}
    for v in verts:
        groups.setdefault(find(v), 0)
        groups[find(v)] |= 1 << v
    ch = sorted(groups.values(), key=lambda c: (c & -c).bit_length())
    assert len(ch) >= 4
    return ch


def prime_quotients(rows):
    """Lista de (qrows, tamaños de hijos) de todos los nodos primos del árbol modular."""
    n = len(rows)
    out = []

    def rec(mask):
        if bin(mask).count("1") <= 1:
            return
        comps = components(rows, mask)
        if len(comps) > 1:
            for c in comps:
                rec(c)
            return
        cocs = components(complement(rows), mask)
        if len(cocs) > 1:
            for c in cocs:
                rec(c)
            return
        ch = prime_children(rows, mask)
        reps = [(c & -c).bit_length() - 1 for c in ch]
        qrows = induced(rows, reps)
        for i, ci in enumerate(ch):
            for j, cj in enumerate(ch):
                if i != j:
                    adj = bool(qrows[i] >> j & 1)
                    for x in range(n):
                        if ci >> x & 1:
                            assert (rows[x] & cj) == (cj if adj else 0)
        out.append((qrows, [bin(c).count("1") for c in ch]))
        for c in ch:
            rec(c)

    rec((1 << n) - 1)
    return out


# ---------------- estadísticos C3 ----------------
def c3_stats(rows):
    n = len(rows)
    d = [bin(r).count("1") for r in rows]
    s = max(d) - min(d)
    if s == 0:
        return {"s": 0}
    f = [Fr(n * x - sum(d), n) for x in d]
    V = sum(x * x for x in f)
    q = [sum(f[v] for v in range(n) if rows[u] >> v & 1) for u in range(n)]
    lam = sum(a * b for a, b in zip(f, q)) / V
    r = [q[u] - V / n - lam * f[u] for u in range(n)]
    assert sum(r) == 0 and sum(a * b for a, b in zip(r, f)) == 0
    R = max(r) - min(r)
    t = abs(lam) / s
    ts = max(abs(lam), abs(lam + 1)) / s
    return {"s": s, "lambda": lam, "R": R,
            "Sigma": (t - R / s**2) / max(Fr(1), t),
            "Sigma_sym": (ts - R / s**2) / max(Fr(1), ts)}


# ---------------- selectores ----------------
def lp_free(rows, s, half):
    """max sum x / n, 0<=x<=1, range_u (Ax)_u <= half (sobre TODO V)."""
    n = len(rows)
    sol = pywraplp.Solver.CreateSolver("GLOP")
    x = [sol.NumVar(0, 1, f"x{u}") for u in range(n)]
    lo = sol.NumVar(-sol.infinity(), sol.infinity(), "lo")
    hi = sol.NumVar(-sol.infinity(), sol.infinity(), "hi")
    for u in range(n):
        ax = sum(x[v] for v in range(n) if rows[u] >> v & 1)
        sol.Add(ax >= lo)
        sol.Add(ax <= hi)
    sol.Add(hi - lo <= half)
    sol.Maximize(sum(x))
    st = sol.Solve()
    if st not in (pywraplp.Solver.OPTIMAL, pywraplp.Solver.FEASIBLE):
        return None
    return sol.Objective().Value() / n


def lp_affine(rows, s, half):
    """max rho: x_u = rho - alpha*f_u/s en [0,1], range(Ax) <= half (sobre TODO V).
    Lineal en (rho, alpha); coeficientes ENTEROS (escala n*s): n*f_u = n*d_u - sum d, n*q_u entero."""
    n = len(rows)
    d = [bin(r).count("1") for r in rows]
    sd = sum(d)
    nf = [n * x - sd for x in d]
    nq = [sum(nf[v] for v in range(n) if rows[u] >> v & 1) for u in range(n)]
    sol = pywraplp.Solver.CreateSolver("GLOP")
    rho = sol.NumVar(0, 1, "rho")
    al = sol.NumVar(-10 * n, 10 * n, "alpha")
    lo = sol.NumVar(-sol.infinity(), sol.infinity(), "lo")
    hi = sol.NumVar(-sol.infinity(), sol.infinity(), "hi")
    for u in range(n):
        # n*s*x_u = n*s*rho - alpha*n*f_u
        sol.Add(n * s * rho - nf[u] * al >= 0)
        sol.Add(n * s * rho - nf[u] * al <= n * s)
        # n*s*(Ax)_u = n*s*rho*d_u - alpha*n*q_u
        sol.Add(n * s * d[u] * rho - nq[u] * al >= lo)
        sol.Add(n * s * d[u] * rho - nq[u] * al <= hi)
    sol.Add(hi - lo <= n * s * half)
    sol.Maximize(rho)
    st = sol.Solve()
    if st not in (pywraplp.Solver.OPTIMAL, pywraplp.Solver.FEASIBLE):
        return None
    if st == pywraplp.Solver.FEASIBLE:
        global NON_OPT
        NON_OPT += 1
    return sol.Objective().Value()


def band(rows, half):
    n = len(rows)
    d = [bin(r).count("1") for r in rows]
    vals = sorted(set(d))
    best, bw = Fr(0), None
    for a, b in itertools.combinations_with_replacement(vals, 2):
        S = sum(1 << u for u in range(n) if a <= d[u] <= b)
        ds = [bin(rows[u] & S).count("1") for u in range(n) if S >> u & 1]
        if max(ds) - min(ds) <= half:
            if Fr(len(ds), n) > best:
                best, bw = Fr(len(ds), n), (a, b)
    return best, bw


def opt_int(rows, half, timeout=60.0, workers=3):
    """B(half) = max |S| con spread(G[S]) <= half; CP-SAT con OPTIMAL exigido."""
    n = len(rows)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{u}") for u in range(n)]
    lo = m.NewIntVar(0, n, "lo")
    for u in range(n):
        deg = sum(x[v] for v in range(n) if rows[u] >> v & 1)
        # si u elegido: lo <= deg <= lo + half
        m.Add(deg >= lo).OnlyEnforceIf(x[u])
        m.Add(deg <= lo + half).OnlyEnforceIf(x[u])
    m.Maximize(sum(x))
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = timeout
    sv.parameters.num_search_workers = workers
    st = sv.Solve(m)
    if st != cp_model.OPTIMAL:
        return None
    return Fr(int(sv.ObjectiveValue()), n)


def measure(rows, with_opt=True, timeout=60.0):
    qs = prime_quotients(rows)
    if not qs:
        return {"q": 0, "primo": False, "cocientes": []}
    qrows, w = max(qs, key=lambda t: len(t[0]))
    q = len(qrows)
    d = [bin(r).count("1") for r in qrows]
    s = max(d) - min(d)
    out = {"q": q, "primo": q == len(rows), "cocientes": sorted((len(t[0]) for t in qs), reverse=True),
           "s": s}
    if s == 0:
        return out
    half = s // 2
    st = c3_stats(qrows)
    out.update({k: (float(v) if isinstance(v, Fr) else v) for k, v in st.items()})
    out["rho_aff"] = lp_affine(qrows, s, s / 2)
    out["rho_LP"] = lp_free(qrows, s, s / 2)
    b, bw = band(qrows, half)
    out["rho_band"] = float(b)
    out["band_window"] = bw
    if with_opt:
        o = opt_int(qrows, half, timeout)
        out["rho_opt"] = None if o is None else float(o)
    return out


# ---------------- modelos (semillas apareadas, igual a C3) ----------------
def sample_pair(n, seed):
    rng = random.Random(seed)
    additive, gnp = [0] * n, [0] * n
    for u, v in itertools.combinations(range(n), 2):
        p = Fr(1, 4) + Fr(u + v + 1, 4 * n)
        uni = rng.random()
        for rows, thr in ((additive, float(p)), (gnp, 0.5)):
            if uni < thr:
                rows[u] |= 1 << v
                rows[v] |= 1 << u
    return additive, gnp


def summary(vals):
    vals = sorted(v for v in vals if v is not None)
    if not vals:
        return None
    return {"n": len(vals), "min": vals[0], "mediana": vals[len(vals) // 2], "max": vals[-1],
            "frac_ge_0.6": sum(v >= 0.6 for v in vals) / len(vals),
            "frac_gt_0.5": sum(v > 0.5 for v in vals) / len(vals)}


def main():
    t0 = time.time()
    res = {"criterio": "TANDA2_PIZARRA [F4 23:05]", "extremales": [], "modelos": {}}
    inv = [json.loads(l) for l in (EXT / "certificados.jsonl").read_text().splitlines() if l.strip()]
    assert len(inv) == 9
    for it in inv:
        rows = read_graph(EXT / it["archivo"], it["n"])
        m = measure(rows, with_opt=True, timeout=120.0)
        m["archivo"] = it["archivo"]
        m["n"] = it["n"]
        m["F"] = it["F_decl"]
        res["extremales"].append(m)
        print(json.dumps(m, default=str), flush=True)
    keys = ["Sigma_sym", "rho_aff", "rho_LP", "rho_band", "rho_opt"]
    print("RESUMEN extremales:", {k: summary([m.get(k) for m in res["extremales"]]) for k in keys}, flush=True)

    nmod = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    nopt = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    for n in (16, 20, 24):
        vals = {"aditivo": [], "gnp": []}
        for idx in range(nmod):
            seed = 20261007 + 1000 * n + idx
            pair = sample_pair(n, seed)
            for name, rows in zip(vals, pair):
                m = measure(rows, with_opt=(idx < nopt), timeout=20.0)
                m["seed"] = seed
                vals[name].append(m)
        res["modelos"][n] = {name: {k: summary([m.get(k) for m in v]) for k in keys + ["q"]} | {
            "primos": sum(m.get("primo", False) for m in v)} for name, v in vals.items()}
        print(f"n={n}", json.dumps(res["modelos"][n], default=str), flush=True)
    res["segundos"] = time.time() - t0
    (HERE / "F4_resultados").mkdir(exist_ok=True)
    (HERE / "F4_resultados" / "selector_primo.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print("FIN", round(time.time() - t0, 1), "s", "LP no-OPTIMAL:", NON_OPT, flush=True)


if __name__ == "__main__":
    main()
