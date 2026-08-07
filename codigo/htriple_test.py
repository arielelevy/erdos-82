"""(H'''): hasta donde vive el balance PROPORCIONAL de ventana 1 en G(n,1/2)?

Enunciado a testear: existe S con |S| = s y deg_S(v) en {floor(b*d_v), ceil(b*d_v)}
para todo v en S, con b = s/n. El primer momento predice que el maximo vive en
s ~ n^{2/3} (entropia s*log(n/s) contra costo (s/2)*log(s)); este script mide el maximo
EXACTO por CP-SAT, escaneando s hacia arriba hasta infactibilidad certificada.

Dos modos:
  exacto  -> max|S| certificado por instancia (la verdad).
  rondas  -> el diseño constructivo (duplicacion con alteracion y correccion por
             intercambios) para ver si ALCANZA la escala del maximo.

Direccion del solver: 'feasible' con testigo verificado a mano = existe; INFEASIBLE
certificado = no existe a ese s; timeout = indeciso y corta el escaneo sin concluir.

Uso: python htriple_test.py --modo exacto --ns 24,32,40,48,56,64 --muestras 3
"""
import argparse
import json
import math
import os
import random
import time

from ortools.sat.python import cp_model

from half_degree_set import g_np, save


def targets(adj, n, s):
    """(lo_v, hi_v) = ventana {floor(b d_v), ceil(b d_v)} con b = s/n."""
    b = s / n
    out = []
    for v in range(n):
        d = adj[v].bit_count()
        t = b * d
        lo, hi = math.floor(t), math.ceil(t)
        out.append((lo, hi))
    return out


def existe_S(adj, n, s, time_limit=60.0, workers=6):
    """('si', S) | ('no', None) | ('indeciso', None) para |S| = s exacto."""
    win = targets(adj, n, s)
    nbrs = [[u for u in range(n) if adj[v] >> u & 1] for v in range(n)]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(n)]
    for v in range(n):
        lo, hi = win[v]
        if lo > len(nbrs[v]):
            mod.Add(x[v] == 0)
            continue
        suma = sum(x[u] for u in nbrs[v])
        mod.Add(suma >= lo).OnlyEnforceIf(x[v])
        mod.Add(suma <= hi).OnlyEnforceIf(x[v])
    mod.Add(sum(x) == s)
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = workers
    st = solver.Solve(mod)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [v for v in range(n) if solver.Value(x[v])]
        mask = 0
        for v in S:
            mask |= 1 << v
        ok = len(S) == s and all(
            win[v][0] <= (adj[v] & mask).bit_count() <= win[v][1] for v in S)
        return ("si", S) if ok else ("indeciso", None)
    if st == cp_model.INFEASIBLE:
        return "no", None
    return "indeciso", None


def max_S(adj, n, time_limit, s0=2):
    """Escanea s hacia arriba; devuelve (max certificado, ultimo s indeciso o None)."""
    mejor, s = 0, s0
    while s <= n:
        r, S = existe_S(adj, n, s, time_limit)
        if r == "si":
            mejor = s
            s += 1
            continue
        if r == "no":
            return mejor, None          # el primer s infactible cierra el escaneo
        return mejor, s                  # indeciso: no se concluye mas arriba
    return mejor, None


# ---------------------------------------------------------------- modo rondas

def defecto(adj, S, n, s_obj):
    """Suma de |deg_S(v) - clamp| respecto de la ventana a tamano objetivo."""
    mask = 0
    for v in S:
        mask |= 1 << v
    win = targets(adj, n, s_obj)
    tot = 0
    for v in S:
        g = (adj[v] & mask).bit_count()
        lo, hi = win[v]
        if g < lo:
            tot += lo - g
        elif g > hi:
            tot += g - hi
    return tot


def rondas(adj, n, s_obj, rng, intentos=4000):
    """Construccion: arranque aleatorio de tamano s_obj + correccion por intercambios."""
    V = list(range(n))
    mejor = None
    for _ in range(6):
        S = set(rng.sample(V, s_obj))
        cur = defecto(adj, list(S), n, s_obj)
        for _ in range(intentos):
            if cur == 0:
                break
            v = rng.choice(list(S))
            u = rng.choice([w for w in V if w not in S])
            S.remove(v)
            S.add(u)
            nuevo = defecto(adj, list(S), n, s_obj)
            if nuevo <= cur:
                cur = nuevo
            else:
                S.remove(u)
                S.add(v)
        if cur == 0:
            return sorted(S), 0
        if mejor is None or cur < mejor[1]:
            mejor = (sorted(S), cur)
    return mejor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--modo", default="exacto", choices=("exacto", "rondas"))
    ap.add_argument("--ns", default="24,32,40,48,56")
    ap.add_argument("--muestras", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--time", type=float, default=60.0)
    ap.add_argument("--out", default="resultados_funsearch/htriple.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    res = []
    print(f"{'n':>4} {'muestra':>7} {'max|S|':>7} {'n^(2/3)':>8} {'ratio':>6} "
          f"{'2log2n':>7} {'estado':>10}", flush=True)
    for n in [int(x) for x in args.ns.split(",")]:
        for s in range(args.muestras):
            adj = g_np(n, 0.5, prng)
            t0 = time.time()
            if args.modo == "exacto":
                mx, indec = max_S(adj, n, args.time)
                estado = "cert" if indec is None else f"indeciso@{indec}"
            else:
                s_obj = max(2, round(n ** (2 / 3)))
                out = rondas(adj, n, s_obj, prng)
                mx = s_obj if out and out[1] == 0 else 0
                estado = "logrado" if mx else f"defecto={out[1] if out else '?'}"
            ref = n ** (2 / 3)
            rec = {"n": n, "muestra": s, "max_S": mx, "n23": round(ref, 2),
                   "ratio": round(mx / ref, 3) if ref else 0,
                   "estado": estado, "segundos": round(time.time() - t0, 1)}
            res.append(rec)
            save(args.out, res)
            print(f"{n:4} {s:7} {mx:7} {ref:8.2f} {mx / ref:6.3f} "
                  f"{2 * math.log2(n):7.1f} {estado:>10}", flush=True)
    # resumen por n
    print("\nresumen: max|S| medio y ratio contra n^{2/3}", flush=True)
    agg = {}
    for r in res:
        agg.setdefault(r["n"], []).append((r["max_S"], r["ratio"]))
    for n, v in sorted(agg.items()):
        ms = sum(a for a, _ in v) / len(v)
        mr = sum(b for _, b in v) / len(v)
        print(f"  n={n:3}: max|S| medio = {ms:5.1f}   ratio medio = {mr:.3f}", flush=True)


if __name__ == "__main__":
    main()
