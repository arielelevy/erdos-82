"""
step1_M4_scale.py — PASO 1: medir M_4 (CUALQUIER residuo) en casi-cliques a s grande.

Clave metodologica: MD pide una COTA INFERIOR de M_4, asi que no hace falta el optimo exacto
(que necesitaria Gurobi). Una busqueda heuristica cuyo resultado se VERIFICA da cotas inferiores
validas, y eso alcanza. Asi llegamos a s = 400 sin ILP.

LECCION: el heuristico de peeling resulto MAS DEBIL que la cota trivial del clique, asi que la
cota inferior debe ser el MAXIMO de ambos. Con la cota correcta, M_4/s sigue de cerca a omega/s
y decae lento (0.43 -> 0.20 para s = 40..400): el resultado esta dominado por el clique y no
decide si M_4/s tiende a una constante o a 0.

Diferencia importante con los tests previos: aquellos median Gallai mod 4 con c=0 SOLAMENTE.
M_4 permite CUALQUIER residuo c, que es lo que MD realmente pide y es mucho mas flexible.

Busqueda: para cada residuo c, arrancar de todo V y quitar iterativamente el vertice cuyo grado
esta mas lejos de c (mod 4), con reinicios aleatorios; verificar 4-modularidad al final.
"""
import numpy as np


def near_clique_min1(s, cap, rng):
    """Casi-clique con todos los C-grados en [1, cap] (sin vertices de clique)."""
    targets = rng.integers(1, cap + 1, size=s)
    G = np.ones((s, s), dtype=int)
    np.fill_diagonal(G, 0)
    compdeg = np.zeros(s, dtype=int)
    idx = [(i, j) for i in range(s) for j in range(i + 1, s)]
    rng.shuffle(idx)
    for i, j in idx:
        if compdeg[i] == 0 and compdeg[j] == 0 and G[i, j]:
            G[i, j] = G[j, i] = 0
            compdeg[i] += 1
            compdeg[j] += 1
    for v in range(s):
        if compdeg[v] == 0:
            for u in range(s):
                if u != v and G[v, u] and compdeg[u] < cap:
                    G[v, u] = G[u, v] = 0
                    compdeg[v] += 1
                    compdeg[u] += 1
                    break
    for i, j in idx:
        if G[i, j] and compdeg[i] < targets[i] and compdeg[j] < targets[j]:
            G[i, j] = G[j, i] = 0
            compdeg[i] += 1
            compdeg[j] += 1
    return G


def peel_to_modular(G, q, c, rng, restarts=12):
    """
    Cota inferior de M_q via 'peeling': arrancar de todo V, quitar el vertice cuyo grado esta
    mas lejos de c (mod q), con desempate aleatorio. Devuelve el mayor conjunto q-modular hallado.
    """
    n = G.shape[0]
    best = 0
    for r in range(restarts):
        keep = np.ones(n, dtype=bool)
        if r > 0:                                  # perturbacion para diversidad
            drop = rng.choice(n, size=max(1, n // 20), replace=False)
            keep[drop] = False
        while True:
            idx = np.where(keep)[0]
            if len(idx) == 0:
                break
            degs = G[np.ix_(idx, idx)].sum(1)
            resid = (degs - c) % q
            if np.all(resid == 0):
                if len(idx) > best:
                    best = len(idx)
                break
            bad = idx[resid != 0]
            # quitar uno de los peores (mayor desviacion circular)
            dev = np.minimum(resid[resid != 0], q - resid[resid != 0])
            worst = bad[dev == dev.max()]
            keep[rng.choice(worst)] = False
    return best


def clique_mod4_floor(G, rng):
    """Piso valido y FUERTE: un clique de orden k tiene todos los grados k-1, asi que tomando
    k ≡ 1 (mod 4) queda 4-modular."""
    w = omega_greedy(G, tries=300, rng=rng)
    return max(0, w - ((w - 1) % 4))


def M4_lower(G, rng, restarts=12):
    """
    Cota inferior de M_4. IMPORTANTE: el peeling es un heuristico DEBIL -- es el mismo borrado
    iterativo que ya se sabe que colapsa (a s=400 reportaba 0.048 s cuando el clique da 0.20 s).
    Hay que tomar el maximo con la cota del clique.
    """
    peel = max(peel_to_modular(G, 4, c, rng, restarts) for c in range(4))
    return max(peel, clique_mod4_floor(G, rng))


def omega_greedy(G, tries=300, rng=None):
    rng = rng or np.random.default_rng(0)
    s = G.shape[0]
    best = 1
    for _ in range(tries):
        cl = []
        for v in rng.permutation(s):
            if all(G[v, u] for u in cl):
                cl.append(v)
        best = max(best, len(cl))
    return best


if __name__ == "__main__":
    import json
    rng = np.random.default_rng(0)
    print("PASO 1 (corrida grande): M_4 en casi-cliques hasta s=400, varias instancias, sin limites")
    print("Cotas inferiores VERIFICADAS. MD con c=1 pide M_4 >= s/4 = 0.250 s")
    print()
    print("%5s %6s %5s | %7s %8s | %8s %8s | %s" %
          ("s", "cap", "inst", "omega", "om/s", "M_4", "M_4/s", "MD (>=0.25)"))
    print("-" * 74)
    rows = []
    for s in [40, 60, 100, 150, 200, 300, 400]:
        cap = max(2, int(round(0.15 * s)))
        best_ratio = 0.0
        worst_ratio = 9.9
        for inst in range(3):
            G = near_clique_min1(s, cap, rng)
            w = omega_greedy(G, tries=200, rng=rng)
            m4 = M4_lower(G, rng, restarts=20)
            r = m4 / s
            best_ratio = max(best_ratio, r)
            worst_ratio = min(worst_ratio, r)
            print("%5d %6d %5d | %7d %8.3f | %8d %8.3f | %s" %
                  (s, cap, inst, w, w / s, m4, r,
                   "OK" if m4 >= s / 4 else "POR DEBAJO"), flush=True)
            rows.append({"s": s, "cap": cap, "inst": inst, "omega": int(w),
                         "M4_lower": int(m4), "ratio": r, "MD_ok": bool(m4 >= s / 4)})
            json.dump(rows, open("resultados_funsearch/step1_M4_scale.json", "w"), indent=2)
        print("      -> s=%d: M_4/s en [%.3f, %.3f]" % (s, worst_ratio, best_ratio), flush=True)
        print()
    print("=== TENDENCIA ===")
    for s in sorted(set(r["s"] for r in rows)):
        rs = [r["ratio"] for r in rows if r["s"] == s]
        oks = sum(1 for r in rows if r["s"] == s and r["MD_ok"])
        print("  s=%4d: M_4/s medio %.3f  (MD ok en %d/%d instancias)" %
              (s, sum(rs) / len(rs), oks, len(rs)), flush=True)
    print()
    print("Si M_4/s se mantiene >= ~0.25 al crecer s => MD sobrevive en esta familia.")
    print("Si decae => contraejemplo candidato a MD en q=4; habria que replantear el marco.")
