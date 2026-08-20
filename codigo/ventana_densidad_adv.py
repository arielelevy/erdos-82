"""LA VENTANA DE DENSIDAD WORST-CASE: minimizar hom sobre grafos de densidad FIJA q.

La pregunta (el abierto compartido de R1_deloc_cuantificada §6, seleccion_cuadratica §3 y
el caso atomico del borrado): ¿existe un grafo de densidad q lejos de 1/2 sobre Theta(m)
vertices con hom chico? El valor RANDOM es hom ~ 2 log_{1/q'}(m) con q' = max(q, 1-q)
(el lado clique para q > 1/2). Si el adversario puede APLANAR la curva min-hom(q), la
ventana worst-case es debil y los tres consumidores pierden su cap. Si la curva crece como
la random, la ventana tiene dientes.

Metodo: recocido sobre grafos de m=64 con NUMERO DE ARISTAS FIJO (movimiento: swap
arista/no-arista), fitness = hom(G) = max(omega, alpha) EXACTO por CP-SAT (solo OPTIMAL;
un timeout descarta el movimiento — regla de direccion del solver). Se minimiza.

─────────────────────────────────────────────────────────────────────────────────
CRITERIOS, FIJADOS ANTES DE CORRER
 (D-1) PODER (control q = 1/2): el recocido tiene que bajar hom a <= 7 (el minimo de
       Ramsey a m=64 es ~5-6 porque R(7,7) >> 64). Si no baja de 9, el instrumento no
       tiene poder y no se lee nada mas.
 (D-2) VEREDICTO: ratio = min-hom(0,75)/min-hom(0,5).
       ratio >= 1,8  ⟹ la ventana worst-case tiene dientes (el lado clique cobra como
                        predice log(1/2)/log(3/4) = 2,41, con perdida tolerable)
       ratio <= 1,2  ⟹ VENTANA DEBIL: alarma para deloc, bloques-atomico y borrado
 (D-3) MONOTONIA: min-hom creciente en q (0,5 -> 0,65 -> 0,75 -> 0,85).
─────────────────────────────────────────────────────────────────────────────────
⚠ m = 64 es chico (log2 m = 6): esto lee la FORMA de la curva y el ratio, no constantes
asintoticas.
"""
import json
import math
import random
import sys
import time

from ortools.sat.python import cp_model


def clique_max(adj, m, lado, tl=25.0):
    """(omega o alpha EXACTO, un testigo). None si no certifica OPTIMAL."""
    mod = cp_model.CpModel()
    x = [mod.NewBoolVar(f"x{v}") for v in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            bit = adj[i] >> j & 1
            if bit != lado:
                mod.AddBoolOr([x[i].Not(), x[j].Not()])
    mod.Maximize(sum(x))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = tl
    sol.parameters.num_search_workers = 8
    st = sol.Solve(mod)
    if st != cp_model.OPTIMAL:
        return None, None
    return int(sol.ObjectiveValue()), [v for v in range(m) if sol.Value(x[v])]


def hom_exacto(adj, m, tl=25.0):
    """(hom, testigo_clique, testigo_indep)."""
    w, W = clique_max(adj, m, 1, tl)
    if w is None:
        return None, None, None
    a, A_ = clique_max(adj, m, 0, tl)
    if a is None:
        return None, None, None
    return max(w, a), W, A_


def grafo_denso(m, q, prng):
    pares = [(i, j) for i in range(m) for j in range(i + 1, m)]
    e = round(q * len(pares))
    con = set(prng.sample(pares, e))
    adj = [0] * m
    for (i, j) in con:
        adj[i] |= 1 << j
        adj[j] |= 1 << i
    return adj, e


def swap_dirigido(adj, m, W, A_, prng):
    """borra una arista DE ADENTRO del clique maximo testigo y agrega una DENTRO del
    independiente maximo testigo: un movimiento ataca los dos lados y preserva densidad."""
    aristas_W = [(i, j) for k, i in enumerate(W) for j in W[k + 1:] if adj[i] >> j & 1]
    holes_A = [(i, j) for k, i in enumerate(A_) for j in A_[k + 1:]
               if not (adj[i] >> j & 1)]
    if not aristas_W or not holes_A:
        return None
    (a, b) = prng.choice(aristas_W)
    (c, d) = prng.choice(holes_A)
    nuevo = list(adj)
    nuevo[a] ^= 1 << b
    nuevo[b] ^= 1 << a
    nuevo[c] ^= 1 << d
    nuevo[d] ^= 1 << c
    return nuevo


def celda(m, q, pasos, seed, T0=0.8):
    prng = random.Random(seed)
    adj, e = grafo_denso(m, q, prng)
    cur, W, A_ = hom_exacto(adj, m)
    print(f"q={q}: inicial (random) hom = {cur}  [{e} aristas]", flush=True)
    mejor, mejor_adj = cur, list(adj)
    t0 = time.time()
    for paso in range(pasos):
        T = T0 * (1 - paso / pasos) + 0.05
        cand = swap_dirigido(adj, m, W, A_, prng)
        if cand is None:
            break
        val, Wc, Ac = hom_exacto(cand, m)
        if val is None:
            continue
        delta = val - cur
        if delta <= 0 or prng.random() < math.exp(-delta / T):
            adj, cur, W, A_ = cand, val, Wc, Ac
            if cur < mejor:
                mejor, mejor_adj = cur, list(adj)
                print(f"  q={q} paso {paso:4}: NUEVO MINIMO hom = {mejor}  "
                      f"({time.time()-t0:.0f}s)", flush=True)
    final, _, _ = hom_exacto(mejor_adj, m, tl=120.0)
    print(f"q={q}: FINAL min-hom adversarial = {final} (re-certificado)  "
          f"({time.time()-t0:.0f}s)", flush=True)
    return final, mejor_adj


def main():
    m = 64
    pasos = int(sys.argv[1]) if len(sys.argv) > 1 else 250
    res = {}
    for q in (0.5, 0.65, 0.75, 0.85):
        h, adj = celda(m, q, pasos, seed=82 + int(q * 100))
        res[str(q)] = h
        json.dump(res, open("ventana_densidad_adv.json", "w"))
    print("\nresumen:", res, flush=True)
    if res.get("0.5"):
        print(f"(D-2) ratio min-hom(0,75)/min-hom(0,5) = {res['0.75']/res['0.5']:.2f}  "
              f"(>= 1,8 dientes · <= 1,2 ALARMA)", flush=True)


if __name__ == "__main__":
    main()
