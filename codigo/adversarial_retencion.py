"""Minimizacion ADVERSARIAL de la RETENCION: hay grafos donde la ventana 1 no llega a 0.5m?

El otro eslabon de la tension (nota_reduccion_retencion §3). Medimos retencion 0.546 y
0.568 en grafos ALEATORIOS; la reduccion por retencion necesita r > 1/2 para TODO grafo.
Este script busca adversarialmente el grafo que minimiza

    ret(G) = max{ |S| : spread(G[S]) <= 1 } / m

por recocido sobre todos los grafos de orden m (movimiento: voltear una arista), con el
maximo calculado EXACTO por CP-SAT (variable entera r y ventana {r, r+1} sobre S).

Si el minimo adversarial se queda por encima de 0.5, la reduccion es plausible; si baja
de 0.5, el paso de contraccion con ventana 1 no existe en general y hay que contraer en
mas pasos (o con otra nocion).

Direccion del solver: solo se usan optimos certificados; un timeout descarta el
movimiento (no se lee como retencion chica).

Uso: python adversarial_retencion.py --m 24 --pasos 300
"""
import argparse
import math
import os
import random
import time

from ortools.sat.python import cp_model

from half_degree_set import g_np, save


def max_ventana1(adj, m, time_limit=30.0, workers=4):
    """(|S| maximo con spread(G[S]) <= 1, certificado)."""
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(m)]
    r = mod.NewIntVar(0, m, "r")
    for v in range(m):
        suma = sum(x[u] for u in nbrs[v]) if nbrs[v] else 0
        mod.Add(suma >= r).OnlyEnforceIf(x[v])
        mod.Add(suma <= r + 1).OnlyEnforceIf(x[v])
    mod.Maximize(sum(x))
    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = time_limit
    solver.parameters.num_workers = workers
    st = solver.Solve(mod)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None, False
    S = [v for v in range(m) if solver.Value(x[v])]
    mask = 0
    for v in S:
        mask |= 1 << v
    if S:
        degs = [(adj[v] & mask).bit_count() for v in S]
        if max(degs) - min(degs) > 1:      # verificacion a mano
            return None, False
    return len(S), st == cp_model.OPTIMAL


def voltear(adj, m, prng):
    i, j = sorted(prng.sample(range(m), 2))
    nuevo = list(adj)
    nuevo[i] ^= 1 << j
    nuevo[j] ^= 1 << i
    return nuevo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=24)
    ap.add_argument("--pasos", type=int, default=300)
    ap.add_argument("--ilp-time", type=float, default=30.0)
    ap.add_argument("--T0", type=float, default=1.5)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    m = args.m
    out = args.out or f"resultados_funsearch/adversarial_retencion_m{m}.json"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    prng = random.Random(args.seed)

    adj = g_np(m, 0.5, prng)
    cur, cert = max_ventana1(adj, m, args.ilp_time)
    if not cert:
        print("el inicial no certifico: subir --ilp-time")
        return
    print(f"m={m}: retencion inicial (aleatorio) = {cur}/{m} = {cur / m:.3f}   "
          f"umbral de la reduccion: 0.500   techo DM: 0.707", flush=True)
    mejor, mejor_adj = cur, list(adj)
    aceptados = descartados = 0
    t0 = time.time()
    for paso in range(args.pasos):
        T = args.T0 * (1 - paso / args.pasos) + 0.05
        cand = voltear(adj, m, prng)
        val, certc = max_ventana1(cand, m, args.ilp_time)
        if not certc:
            descartados += 1
            continue
        delta = val - cur
        if delta <= 0 or prng.random() < math.exp(-delta / max(T, 1e-9)):
            adj, cur = cand, val
            aceptados += 1
            if cur < mejor:
                mejor, mejor_adj = cur, list(adj)
                print(f"  paso {paso:4}: NUEVA MINIMA retencion = {mejor}/{m} = "
                      f"{mejor / m:.3f}"
                      f"{'   <-- POR DEBAJO DE 0.5' if mejor / m < 0.5 else ''}",
                      flush=True)
        if paso % 20 == 0:
            save(out, {"m": m, "mejor_abs": mejor, "mejor_ret": round(mejor / m, 4),
                       "pasos": paso + 1, "aceptados": aceptados,
                       "descartados_timeout": descartados,
                       "upper": [1 if mejor_adj[i] >> j & 1 else 0
                                 for i in range(m) for j in range(i + 1, m)],
                       "segundos": round(time.time() - t0, 1)})
    save(out, {"m": m, "mejor_abs": mejor, "mejor_ret": round(mejor / m, 4),
               "pasos": args.pasos, "aceptados": aceptados,
               "descartados_timeout": descartados,
               "upper": [1 if mejor_adj[i] >> j & 1 else 0
                         for i in range(m) for j in range(i + 1, m)],
               "segundos": round(time.time() - t0, 1)})
    print(f"\nFINAL m={m}: retencion adversarial minima = {mejor}/{m} = {mejor / m:.4f}"
          f"   (umbral 0.5, techo 0.707)", flush=True)


if __name__ == "__main__":
    main()
