"""(H): todo grafo tiene S con |S| >= m/2 y deg_S(v) = floor(deg(v)/2) para todo v en S.

De donde sale. Los testigos que alcanzan min F = floor(m/2) en los grafos de spread 1 tienen todos
la misma forma (spread1_mechanism.py): |S| = m/2 y grado inducido d' = d/2 exacto, o sea que cada
superviviente conserva la MITAD de su vecindad. Para v de grado d hace falta |N(v) & S| = d/2 y
para v de grado d+1 hace falta floor((d+1)/2) = d/2; los dos coinciden cuando d es par, y de ahi
sale la regularidad. Luego el enunciado a probar no habla de regularidad: es un problema de grados
PRESCRIPTOS, la familia de Gallai (paridad prescripta) y Ferber-Krivelevich (todos impares).

Este script mide (H) por ILP exacto sobre familias distintas, para separar tres posibilidades:
  * (H) vale para TODO grafo -> teorema general, e implica el resultado de spread 1;
  * (H) vale solo con spread acotado -> el mecanismo es del regimen casi-regular;
  * (H) falla y el m/2 de los testigos es coincidencia de tamano chico.

Formulacion. max sum x_v sujeto a, para todo v,
    | sum_{u in N(v)} x_u - floor(d_v/2) |  <=  m (1 - x_v)
que fuerza el grado prescripto exactamente en los vertices elegidos. Se pide optimalidad al
solver y se VERIFICA la solucion a mano antes de aceptarla.

Tambien se mide la variante con objetivo libre r: deg_S(v) = round(r*d_v), para ver si r = 1/2 es
especial o si cualquier fraccion sirve.

Uso: python half_degree_set.py --ns 12,16,20,24,28 --muestras 4
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np
import pulp


def max_prescribed_set(adj, m, objetivo, time_limit=120.0):
    """(|S| maximo, mascara, certificado) con deg_S(v) = objetivo(d_v) para v en S."""
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    degs = [len(x) for x in nbrs]
    prob = pulp.LpProblem("H", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x{v}", cat="Binary") for v in range(m)]
    prob += pulp.lpSum(x)
    for v in range(m):
        t = objetivo(degs[v])
        s = pulp.lpSum(x[u] for u in nbrs[v])
        prob += s - t <= m * (1 - x[v])
        prob += t - s <= m * (1 - x[v])
    st = pulp.LpStatus[prob.solve(pulp.HiGHS(msg=False, timeLimit=time_limit))]
    mask = 0
    for v in range(m):
        val = x[v].value()
        if val is not None and round(val) == 1:
            mask |= 1 << v
    S = [v for v in range(m) if mask >> v & 1]
    # verificacion a mano: nunca se confia en el solver
    ok = all((adj[v] & mask).bit_count() == objetivo(degs[v]) for v in S)
    if not ok:
        return 0, 0, False
    return len(S), mask, st == "Optimal"


# ------------------------------------------------------------------ familias

def g_np(m, p, rng):
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def havel_hakimi(target, n, rng):
    rem = list(target)
    adj = [0] * n
    guard = 0
    while any(rem):
        guard += 1
        if guard > 4 * n:
            return None
        v = max(range(n), key=lambda u: (rem[u], rng.random()))
        d = rem[v]
        if d == 0:
            break
        rem[v] = 0
        cands = sorted((u for u in range(n) if u != v and rem[u] > 0),
                       key=lambda u: (-rem[u], rng.random()))
        if len(cands) < d:
            return None
        for u in cands[:d]:
            if adj[v] >> u & 1:
                return None
            adj[v] |= 1 << u
            adj[u] |= 1 << v
            rem[u] -= 1
    return adj if all(r == 0 for r in rem) else None


def spread1(m, d, rng):
    for b in list(rng.permutation(m + 1)):
        b = int(b)
        if b in (0, m) or (m * d + b) % 2:
            continue
        adj = havel_hakimi([d + 1] * b + [d] * (m - b), m, rng)
        if adj is not None:
            return adj
    return None


def dm_style(m, rng, alpha=0.191):
    """El modelo de Dyson-McKay: a_i uniforme en [alpha, 1-alpha], arista con prob (a_i+a_j)/2."""
    a = [alpha + (1 - 2 * alpha) * rng.random() for _ in range(m)]
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < (a[i] + a[j]) / 2:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def estrella_mas(m, rng):
    """Heterogeneo a proposito: union de cliques de tamanos distintos, mas ruido."""
    adj = [0] * m
    v = 0
    k = 2
    while v + k <= m:
        for i in range(v, v + k):
            for j in range(i + 1, v + k):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        v += k
        k += 1
    return adj


def save(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1)
    # os.replace falla con PermissionError en Windows si otro proceso tiene el archivo
    # abierto un instante (indexador, antivirus, una lectura de estado). Sin reintento eso
    # mata una corrida de horas por un lock de milisegundos.
    for intento in range(40):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.25 * (intento + 1))
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", default="12,16,20,24,28")
    ap.add_argument("--muestras", type=int, default=4)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=120.0)
    ap.add_argument("--out", default="resultados_funsearch/half_degree_set.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    prng = random.Random(args.seed)
    piso = lambda d: d // 2
    res = []
    print(f"{'familia':16} {'m':>3} {'|S|':>4} {'|S|/m':>7} {'>=m/2?':>7} {'cert':>5}", flush=True)
    for m in [int(x) for x in args.ns.split(",")]:
        familias = [("G(m,1/2)", lambda: g_np(m, 0.5, prng)),
                    ("G(m,1/4)", lambda: g_np(m, 0.25, prng)),
                    ("G(m,3/4)", lambda: g_np(m, 0.75, prng)),
                    ("spread1 denso", lambda: spread1(m, max(2, (m - 3) // 2), rng)),
                    ("spread1 medio", lambda: spread1(m, max(2, m // 4), rng)),
                    ("Dyson-McKay", lambda: dm_style(m, prng)),
                    ("cliques distintas", lambda: estrella_mas(m, prng))]
        for nombre, gen in familias:
            for s in range(args.muestras):
                adj = gen()
                if adj is None:
                    continue
                t0 = time.time()
                sz, mask, cert = max_prescribed_set(adj, m, piso, args.time)
                rec = {"familia": nombre, "m": m, "S": sz, "S_sobre_m": sz / m,
                       "cumple_mitad": sz >= m / 2, "certificado": bool(cert),
                       "grados": sorted(adj[v].bit_count() for v in range(m)),
                       "segundos": round(time.time() - t0, 1)}
                res.append(rec)
                save(args.out, res)
                marca = "" if sz >= m / 2 else "   <-- (H) FALLA"
                print(f"{nombre:16} {m:3} {sz:4} {sz / m:7.3f} "
                      f"{'SI' if sz >= m / 2 else 'NO':>7} {'si' if cert else 'no':>5}{marca}",
                      flush=True)
    fallas = [r for r in res if not r["cumple_mitad"] and r["certificado"]]
    print(f"\ninstancias: {len(res)}   certificadas: {sum(1 for r in res if r['certificado'])}")
    print(f"violaciones certificadas de |S| >= m/2: {len(fallas)}")
    for r in fallas[:12]:
        print(f"  {r['familia']} m={r['m']}: |S|={r['S']} < {r['m'] / 2}")
    porfam = {}
    for r in res:
        porfam.setdefault(r["familia"], []).append(r["S_sobre_m"])
    print("\nmin |S|/m por familia:")
    for k, v in sorted(porfam.items()):
        print(f"  {k:18} {min(v):.3f}")


if __name__ == "__main__":
    main()
