"""
funsearch.py — Búsqueda evolutiva de grafos extremales para Erdős Problem #82.

Objetivo: encontrar grafos G en n vértices con F(G) lo más BAJO posible, donde
F(G) = máx |S| tal que G[S] es regular. Minimizar F(G) empuja la población hacia
grafos de Ramsey (ω y α chicos simultáneamente) — exactamente el régimen difícil
identificado en la nota estructural (§1.2). Cualquier grafo con F(G) menor que las
construcciones conocidas (Bollobás-AKS, cliques disjuntas) para ese n es un dato nuevo.

Arquitectura (estilo FunSearch / algoritmo genético):
  - Población de grafos n-vértice.
  - Fitness rápido (cota inferior heurística de F) para rankear toda la población.
  - Verificación exacta con ILP (solver_ilp.f_ilp) sólo de las élites de cada generación.
    El fitness rápido es una COTA INFERIOR de F; puede subestimar. La verificación
    exacta periódica evita que el GA explote puntos ciegos del heurístico.
  - Mutación: flip de aristas. Crossover: mezcla por arista. Elitismo + torneo.

Uso:
  python funsearch.py --n 28 --pop 40 --gens 15 --out best_n28.json
  python funsearch.py --selftest
"""

import numpy as np
import json
import time
import argparse
import random as pyrandom
from typing import Optional, List, Tuple

from erdos82_core import random_graph, greedy_clique, greedy_independent
from solver_ilp import f_ilp
from construcciones_extremales import bollobas_aks_graph, disjoint_cliques_graph


# ----------------------------------------------------------------------------
# Fitness rápido: cota inferior heurística de F(G)  (queremos minimizarla)
# ----------------------------------------------------------------------------

def _regular_subgraph_local_search(G: np.ndarray, d: int, restarts: int, max_iter: int,
                                   rng: pyrandom.Random) -> int:
    """
    Busca el mayor subconjunto S con G[S] exactamente d-regular, por búsqueda local:
    arrancar de todo V y sacar iterativamente el vértice cuyo grado-en-S está más
    lejos de d. Devuelve el mayor S d-regular hallado (0 si no encuentra ninguno > 0).
    """
    n = G.shape[0]
    best = 0
    for _ in range(restarts):
        # Arranque: todos los vértices con grado total >= d (los otros no pueden ser d-reg)
        deg_total = G.sum(axis=1)
        S = np.where(deg_total >= d)[0].tolist()
        if len(S) <= best:
            continue
        # perturbación de arranque para diversidad entre restarts
        if _ and len(S) > 4:
            drop = rng.sample(S, k=max(1, len(S) // 10))
            S = [v for v in S if v not in drop]
        S = set(S)
        for _it in range(max_iter):
            if not S:
                break
            S_list = sorted(S)
            sub = G[np.ix_(S_list, S_list)]
            degs = sub.sum(axis=1)
            dev = np.abs(degs - d)
            if dev.max() == 0:
                if len(S) > best:
                    best = len(S)
                break  # d-regular alcanzado; no se puede agrandar quitando
            # sacar el peor (mayor desviación); desempate aleatorio
            worst_val = dev.max()
            worst_idx = [i for i in range(len(S_list)) if dev[i] == worst_val]
            v_rem = S_list[rng.choice(worst_idx)]
            S.discard(v_rem)
    return best


def f_fast(G: np.ndarray, restarts: int = 2, max_iter: int = 200,
           d_cap: Optional[int] = None, rng: Optional[pyrandom.Random] = None) -> int:
    """
    Cota inferior rápida de F(G):
      max( ω_greedy, α_greedy, mejor subgrafo d-regular por búsqueda local sobre d )
    Es siempre <= F(G) real. Rápida (~ms-decenas de ms para n<=40).
    """
    if rng is None:
        rng = pyrandom.Random(0)
    best = max(greedy_clique(G), greedy_independent(G), 1)
    max_deg = int(G.sum(axis=1).max())
    cap = max_deg if d_cap is None else min(d_cap, max_deg)
    # Recorremos d en orden que prioriza grados chicos y medios (donde suelen vivir
    # los subgrafos regulares grandes no triviales).
    for d in range(0, cap + 1):
        found = _regular_subgraph_local_search(G, d, restarts, max_iter, rng)
        if found > best:
            best = found
    return best


# ----------------------------------------------------------------------------
# Representación y operadores genéticos
# ----------------------------------------------------------------------------

def _graph_key(G: np.ndarray) -> bytes:
    return np.triu(G, 1).astype(np.uint8).tobytes()


def mutate(G: np.ndarray, n_flips: int, rng: np.random.Generator) -> np.ndarray:
    n = G.shape[0]
    H = G.copy()
    for _ in range(n_flips):
        i, j = rng.integers(0, n, size=2)
        if i == j:
            continue
        H[i, j] ^= 1
        H[j, i] = H[i, j]
    return H


def crossover(A: np.ndarray, B: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Uniforme por arista: cada arista (i<j) se hereda de A o B al azar."""
    n = A.shape[0]
    mask = np.triu(rng.integers(0, 2, size=(n, n)).astype(bool), 1)
    up = np.where(mask, np.triu(A, 1), np.triu(B, 1))
    C = up + up.T
    return C.astype(int)


# ----------------------------------------------------------------------------
# Población inicial: aleatorios + construcciones conocidas de F bajo
# ----------------------------------------------------------------------------

def seed_population(n: int, pop_size: int, rng: np.random.Generator) -> List[np.ndarray]:
    pop = []
    # Construcciones extremales conocidas como semillas fuertes
    for s in range(pop_size // 4):
        p = 0.35 + 0.3 * rng.random()  # densidades variadas -> favorece Ramsey
        pop.append(random_graph(n, p=float(p), seed=int(rng.integers(0, 10**9))))
    # Bollobás-AKS (varias realizaciones)
    for _ in range(max(1, pop_size // 8)):
        pop.append(bollobas_aks_graph(n, seed=int(rng.integers(0, 10**9))))
    # relleno con G(n,1/2)
    while len(pop) < pop_size:
        pop.append(random_graph(n, p=0.5, seed=int(rng.integers(0, 10**9))))
    return pop[:pop_size]


# ----------------------------------------------------------------------------
# Bucle evolutivo
# ----------------------------------------------------------------------------

def evolve(n: int, pop_size: int = 40, generations: int = 15,
           elite_frac: float = 0.2, verify_top_k: int = 3,
           ilp_time_per_d: float = 6.0, tournament_k: int = 3,
           seed: int = 0, out_json: Optional[str] = None,
           verbose: bool = True) -> dict:

    rng = np.random.default_rng(seed)
    prng = pyrandom.Random(seed)
    t_start = time.time()

    pop = seed_population(n, pop_size, rng)
    fast_cache: dict = {}
    exact_cache: dict = {}

    def fast_fit(G):
        k = _graph_key(G)
        if k not in fast_cache:
            fast_cache[k] = f_fast(G, restarts=2, max_iter=2 * n, rng=prng)
        return fast_cache[k]

    def exact_fit(G):
        k = _graph_key(G)
        if k not in exact_cache:
            exact_cache[k] = f_ilp(G, time_limit_per_d=ilp_time_per_d)
        return exact_cache[k]

    n_elite = max(1, int(pop_size * elite_frac))
    best_exact = None          # (F_exact, adjacency)
    history = []

    for gen in range(generations):
        # Ranking por fitness rápido (ascendente: F bajo = mejor)
        scored = sorted(pop, key=fast_fit)

        # Verificar exactamente las top-k (las candidatas más prometedoras)
        gen_best_exact = None
        for G in scored[:verify_top_k]:
            fe = exact_fit(G)
            if gen_best_exact is None or fe < gen_best_exact[0]:
                gen_best_exact = (fe, G.copy())
            if best_exact is None or fe < best_exact[0]:
                best_exact = (fe, G.copy())

        fast_vals = [fast_fit(G) for G in scored]
        history.append({
            "gen": gen,
            "fast_min": int(fast_vals[0]),
            "fast_mean": float(np.mean(fast_vals)),
            "gen_best_exact": int(gen_best_exact[0]) if gen_best_exact else None,
            "global_best_exact": int(best_exact[0]) if best_exact else None,
            "elapsed_s": round(time.time() - t_start, 1),
        })
        if verbose:
            h = history[-1]
            print(f"gen {gen:2d} | fast min={h['fast_min']:2d} mean={h['fast_mean']:4.1f} "
                  f"| exact(top{verify_top_k}) best={h['gen_best_exact']} "
                  f"| global best F={h['global_best_exact']} | {h['elapsed_s']}s", flush=True)

        if gen == generations - 1:
            break

        # Nueva generación: elitismo + descendencia
        new_pop = [G.copy() for G in scored[:n_elite]]

        def tournament():
            cands = prng.sample(scored, k=min(tournament_k, len(scored)))
            return min(cands, key=fast_fit)

        # mutación adaptativa: más flips al principio, refinamiento al final
        base_flips = max(1, n // 4)
        n_flips = max(1, int(base_flips * (1 - gen / max(1, generations))) + 1)

        while len(new_pop) < pop_size:
            pa, pb = tournament(), tournament()
            child = crossover(pa, pb, rng)
            child = mutate(child, n_flips, rng)
            new_pop.append(child)
        pop = new_pop

    result = {
        "n": n,
        "best_F": int(best_exact[0]) if best_exact else None,
        "best_graph_upper": np.triu(best_exact[1], 1).astype(int).tolist() if best_exact else None,
        "params": {
            "pop_size": pop_size, "generations": generations,
            "elite_frac": elite_frac, "verify_top_k": verify_top_k,
            "ilp_time_per_d": ilp_time_per_d, "seed": seed,
        },
        "history": history,
        "total_seconds": round(time.time() - t_start, 1),
    }
    if out_json:
        with open(out_json, "w") as f:
            json.dump(result, f, indent=2)
        if verbose:
            print(f"\nGuardado en {out_json}", flush=True)
    return result


# ----------------------------------------------------------------------------
# Búsqueda por recocido simulado con FITNESS EXACTO (energía = F(G) por ILP)
# ----------------------------------------------------------------------------
#
# Lección de la primera corrida: minimizar F con un fitness barato (cota inferior
# heurística) NO funciona: el buscador explota los puntos ciegos del heurístico
# (grafos con f_fast=5 pero F real=12). Para MINIMIZAR F hay que usar el valor
# exacto. Como cada evaluación es cara, usamos recocido simulado (un candidato)
# en vez de una población grande — mucho más eficiente en nº de evaluaciones.

def anneal_graph(n: int, steps: int = 200, n_seeds: int = 6,
                 T0: float = 1.5, T_end: float = 0.05,
                 ilp_time_per_d: float = 5.0, max_flips: int = 2,
                 p_range: Tuple[float, float] = (0.4, 0.6),
                 seed: int = 0, out_json: Optional[str] = None,
                 checkpoint_every: int = 20, verbose: bool = True) -> dict:
    rng = np.random.default_rng(seed)
    t_start = time.time()
    cache: dict = {}

    def energy(G):
        k = _graph_key(G)
        if k not in cache:
            cache[k] = f_ilp(G, time_limit_per_d=ilp_time_per_d)
        return cache[k]

    # Semillas: mejor (menor F) de varios G(n,p) + una Bollobás-AKS
    seeds = [random_graph(n, p=float(rng.uniform(*p_range)),
                          seed=int(rng.integers(0, 10**9))) for _ in range(n_seeds)]
    seeds.append(bollobas_aks_graph(n, seed=int(rng.integers(0, 10**9))))
    cur = min(seeds, key=energy)
    cur_E = energy(cur)
    best, best_E = cur.copy(), cur_E
    history = [{"step": -1, "cur_E": int(cur_E), "best_E": int(best_E),
                "T": T0, "elapsed_s": round(time.time() - t_start, 1)}]
    if verbose:
        print(f"seed inicial: F={cur_E}  (mejor de {len(seeds)} semillas)", flush=True)

    # Enfriamiento geométrico
    ratio = (T_end / T0) ** (1.0 / max(1, steps))
    T = T0
    accepts = 0
    for step in range(steps):
        n_flips = int(rng.integers(1, max_flips + 1))
        cand = mutate(cur, n_flips, rng)
        cand_E = energy(cand)
        dE = cand_E - cur_E
        # aceptar mejoras y movimientos laterales (dE<=0); peores con prob de Boltzmann
        if dE <= 0 or rng.random() < np.exp(-dE / max(T, 1e-9)):
            cur, cur_E = cand, cand_E
            accepts += 1
            if cur_E < best_E:
                best, best_E = cur.copy(), cur_E
                if verbose:
                    print(f"  step {step:3d}: NUEVO MEJOR F={best_E}  "
                          f"(T={T:.3f}, {round(time.time()-t_start,1)}s)", flush=True)
        T *= ratio
        if verbose and (step % max(1, steps // 20) == 0):
            print(f"step {step:3d} | cur F={cur_E} best F={best_E} | T={T:.3f} "
                  f"| acc={accepts}/{step+1} | {round(time.time()-t_start,1)}s", flush=True)
        if step % checkpoint_every == 0:
            history.append({"step": step, "cur_E": int(cur_E), "best_E": int(best_E),
                            "T": round(T, 4), "elapsed_s": round(time.time() - t_start, 1)})
            if out_json:
                _save_result(out_json, n, best, best_E, history, cache, t_start,
                             {"steps": steps, "T0": T0, "T_end": T_end, "seed": seed,
                              "ilp_time_per_d": ilp_time_per_d, "max_flips": max_flips})

    result = _save_result(out_json, n, best, best_E, history, cache, t_start,
                          {"steps": steps, "T0": T0, "T_end": T_end, "seed": seed,
                           "ilp_time_per_d": ilp_time_per_d, "max_flips": max_flips})
    if verbose:
        print(f"\n=== FIN n={n}: mejor F={best_E} | {len(cache)} grafos evaluados "
              f"| {round(time.time()-t_start,1)}s ===", flush=True)
        if out_json:
            print(f"Guardado en {out_json}", flush=True)
    return result


def anneal_targeted(n: int, steps: int = 200, n_seeds: int = 8,
                    T0: float = 2.0, T_end: float = 0.03,
                    ilp_time_per_d: float = 5.0, extra_flips: int = 1,
                    p_range: Tuple[float, float] = (0.4, 0.6),
                    seed: int = 0, out_json: Optional[str] = None,
                    checkpoint_every: int = 25, verbose: bool = True) -> dict:
    """
    SA con movimientos DIRIGIDOS: el ILP devuelve el testigo S (el subgrafo regular
    que fija F). En vez de flipear aristas al azar, flipeamos aristas *dentro de S*
    (o incidentes a S) para romper ese subgrafo regular específico — la presión de
    búsqueda va exactamente donde importa. Motivación: el SA ciego se atasca ~1 arriba
    del óptimo (f(16)=5 pero SA=6) porque casi ningún flip aleatorio toca el testigo.
    """
    from solver_ilp import f_ilp_witness
    rng = np.random.default_rng(seed)
    t_start = time.time()
    cache: dict = {}

    def energy_witness(G):
        k = _graph_key(G)
        if k not in cache:
            cache[k] = f_ilp_witness(G, time_limit_per_d=ilp_time_per_d)
        return cache[k]

    def targeted_neighbor(G, S):
        """Flipea >=1 arista incidente al testigo S + 'extra_flips' aristas al azar."""
        H = G.copy()
        if len(S) >= 2:
            # elegir un par dentro de S (romper su regularidad) o de S hacia afuera
            if rng.random() < 0.7:
                i, j = rng.choice(S, size=2, replace=False)
            else:
                i = int(rng.choice(S))
                j = int(rng.integers(0, n))
                while j == i:
                    j = int(rng.integers(0, n))
            H[i, j] ^= 1
            H[j, i] = H[i, j]
        for _ in range(extra_flips):
            a, b = rng.integers(0, n, size=2)
            if a != b:
                H[a, b] ^= 1
                H[b, a] = H[a, b]
        return H

    seeds = [random_graph(n, p=float(rng.uniform(*p_range)),
                          seed=int(rng.integers(0, 10**9))) for _ in range(n_seeds)]
    seeds.append(bollobas_aks_graph(n, seed=int(rng.integers(0, 10**9))))
    cur = min(seeds, key=lambda g: energy_witness(g)[0])
    cur_E, cur_S = energy_witness(cur)
    best, best_E = cur.copy(), cur_E
    history = []
    if verbose:
        print(f"seed inicial: F={cur_E}  (testigo |S|={len(cur_S)})", flush=True)

    ratio = (T_end / T0) ** (1.0 / max(1, steps))
    T = T0
    accepts = 0
    for step in range(steps):
        cand = targeted_neighbor(cur, cur_S)
        cand_E, cand_S = energy_witness(cand)
        dE = cand_E - cur_E
        if dE <= 0 or rng.random() < np.exp(-dE / max(T, 1e-9)):
            cur, cur_E, cur_S = cand, cand_E, cand_S
            accepts += 1
            if cur_E < best_E:
                best, best_E = cur.copy(), cur_E
                if verbose:
                    print(f"  step {step:3d}: NUEVO MEJOR F={best_E} "
                          f"(T={T:.3f}, {round(time.time()-t_start,1)}s)", flush=True)
        T *= ratio
        if verbose and (step % max(1, steps // 20) == 0):
            print(f"step {step:3d} | cur F={cur_E} best F={best_E} | T={T:.3f} "
                  f"| acc={accepts}/{step+1} | {round(time.time()-t_start,1)}s", flush=True)
        if step % checkpoint_every == 0:
            history.append({"step": step, "cur_E": int(cur_E), "best_E": int(best_E),
                            "elapsed_s": round(time.time() - t_start, 1)})

    result = _save_result(out_json, n, best, best_E, history, cache, t_start,
                          {"mode": "targeted", "steps": steps, "T0": T0, "seed": seed,
                           "ilp_time_per_d": ilp_time_per_d, "extra_flips": extra_flips})
    if verbose:
        print(f"\n=== FIN targeted n={n}: mejor F={best_E} | {len(cache)} evaluados "
              f"| {round(time.time()-t_start,1)}s ===", flush=True)
    return result


def _save_result(out_json, n, best, best_E, history, cache, t_start, params):
    result = {
        "n": n, "best_F": int(best_E),
        "best_graph_upper": np.triu(best, 1).astype(int).tolist(),
        "n_evaluated": len(cache),
        "params": params, "history": history,
        "total_seconds": round(time.time() - t_start, 1),
    }
    if out_json:
        with open(out_json, "w") as f:
            json.dump(result, f, indent=2)
    return result


# ----------------------------------------------------------------------------
# Baselines y self-test
# ----------------------------------------------------------------------------

def baselines(n: int, ilp_time_per_d: float = 6.0, n_random: int = 3, seed: int = 1) -> dict:
    """F exacto de referencias: G(n,1/2), Bollobás-AKS. Para saber qué debe batir el GA."""
    rng = np.random.default_rng(seed)
    out = {}
    rs = []
    for _ in range(n_random):
        G = random_graph(n, 0.5, seed=int(rng.integers(0, 10**9)))
        rs.append(f_ilp(G, time_limit_per_d=ilp_time_per_d))
    out["random_G_n_half"] = {"mean": float(np.mean(rs)), "min": int(min(rs)), "vals": rs}
    bs = []
    for _ in range(n_random):
        G = bollobas_aks_graph(n, seed=int(rng.integers(0, 10**9)))
        bs.append(f_ilp(G, time_limit_per_d=ilp_time_per_d))
    out["bollobas_aks"] = {"mean": float(np.mean(bs)), "min": int(min(bs)), "vals": bs}
    return out


def _selftest():
    print("=== self-test funsearch ===")
    from erdos82_core import paley_graph
    P = paley_graph(13)
    print(f"f_fast(Paley13) = {f_fast(P)} (Paley es 6-regular en 13 vért -> F=13)")
    G = random_graph(16, 0.5, seed=42)
    ff = f_fast(G)
    fe = f_ilp(G, time_limit_per_d=5)
    print(f"n=16 seed42: f_fast(LB)={ff}  f_ilp(exact)={fe}  (LB<=exact: {ff <= fe})")
    print("crossover/mutación shape check...")
    A = random_graph(10, 0.5, seed=1); B = random_graph(10, 0.5, seed=2)
    rng = np.random.default_rng(0)
    C = crossover(A, B, rng); M = mutate(C, 3, rng)
    assert C.shape == (10, 10) and np.array_equal(C, C.T)
    assert M.shape == (10, 10) and np.array_equal(M, M.T)
    print("OK")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Búsqueda evolutiva para Erdős #82")
    ap.add_argument("--mode", type=str, default="sa", choices=["sa", "ga"],
                    help="sa=recocido con F exacto (recomendado); ga=genético con proxy (deprecado)")
    ap.add_argument("--n", type=int, default=24)
    ap.add_argument("--steps", type=int, default=200)
    ap.add_argument("--pop", type=int, default=40)
    ap.add_argument("--gens", type=int, default=15)
    ap.add_argument("--verify", type=int, default=3, help="top-k verificados por ILP/gen")
    ap.add_argument("--ilp-time", type=float, default=6.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--out", type=str, default=None)
    ap.add_argument("--baselines", action="store_true", help="calcular baselines y salir")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args()

    if args.selftest:
        _selftest()
    elif args.baselines:
        print(f"=== baselines n={args.n} ===")
        b = baselines(args.n, ilp_time_per_d=args.ilp_time)
        print(json.dumps(b, indent=2))
    elif args.mode == "sa":
        out = args.out or f"best_n{args.n}_sa.json"
        print(f"=== Búsqueda SA (F exacto) Erdős #82 | n={args.n} steps={args.steps} ===", flush=True)
        anneal_graph(args.n, steps=args.steps, ilp_time_per_d=args.ilp_time,
                     seed=args.seed, out_json=out)
    else:
        out = args.out or f"best_n{args.n}.json"
        print(f"=== FunSearch GA (proxy) Erdős #82 | n={args.n} pop={args.pop} gens={args.gens} ===", flush=True)
        evolve(args.n, pop_size=args.pop, generations=args.gens,
               verify_top_k=args.verify, ilp_time_per_d=args.ilp_time,
               seed=args.seed, out_json=out)
