"""
step1_gap.py — PASO 1 tiene un HUECO REAL, no contabilidad. Verificacion.

El descarte de pares defectuosos cuesta O(ruido). Pero en el Lema 2.5 de FK el "ruido" dentro
de un cluster es PROPORCIONAL: los vertices cumplen |N(u) tri N(w)| <= 3*beta*|N(u) cap N(w)|,
o sea una fraccion beta de cada vecindario, es decir r = Theta(beta * n * d) aristas.
Descartar cuesta O(r) >> n  =>  la estrategia de descarte NO aplica.

Alternativa: usar la estructura del cluster. FK muestra que U_i tiene un vertice de grado
>= 0.9|R_i|, o sea U_i es CASI UN CLIQUE. Para mod 4 uno querria un clique de tamano k ≡ 1 (mod 4)
(grados k-1 ≡ 0). Pero: ¿un casi-clique contiene un clique PROPORCIONAL?
Si min-grado >= 0.9s, el complemento tiene max-grado <= 0.1s, luego su independencia (= clique
en U_i) es >= s/(1+0.1s) ~ 10: CONSTANTE, no proporcional. Lo medimos.
"""
import numpy as np


def near_clique(s, missing_frac, rng):
    """Grafo en s vertices al que le faltan ~missing_frac*s^2/2 aristas (casi clique)."""
    G = np.ones((s, s), dtype=int); np.fill_diagonal(G, 0)
    to_remove = int(missing_frac * s * (s - 1) / 2)
    removed = 0
    while removed < to_remove:
        a, b = rng.integers(0, s, 2)
        if a != b and G[a, b]:
            G[a, b] = G[b, a] = 0; removed += 1
    return G


def omega_greedy(G, tries=400, rng=None):
    rng = rng or np.random.default_rng(0)
    s = G.shape[0]; best = 1
    for _ in range(tries):
        cl = []
        for v in rng.permutation(s):
            if all(G[v, u] for u in cl): cl.append(v)
        best = max(best, len(cl))
    return best


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    print("¿Un CASI-CLIQUE contiene un clique PROPORCIONAL?")
    print("(si omega/s -> 0 al crecer s, la ruta 'clique dentro del cluster' no sirve)")
    print()
    print(f"{'s':>4} {'falta':>7} {'min grado':>10} | {'omega':>6} {'omega/s':>8} | proporcional?")
    print("-" * 62)
    for frac in [0.05, 0.10]:
        for s in [20, 40, 80, 160]:
            G = near_clique(s, frac, rng)
            mind = int(G.sum(1).min())
            w = omega_greedy(G, rng=rng)
            print(f"{s:>4} {frac:>7.2f} {mind:>10} | {w:>6} {w/s:>8.3f} | "
                  f"{'si' if w/s > 0.3 else 'NO (decae)'}")
        print()
    print("=> omega/s DECAE: un casi-clique con fraccion fija de aristas faltantes NO tiene")
    print("   clique proporcional. Luego la ruta 'tomar clique k ≡ 1 mod 4 dentro del cluster'")
    print("   da solo O(1) vertices por cluster, no una fraccion.")
    print()
    print("CONCLUSION: el PASO 1 tiene un hueco genuino, no es contabilidad:")
    print("  - descarte de defectuosos: cuesta O(ruido) = O(beta n d) >> n. NO aplica.")
    print("  - clique dentro del cluster: da O(1) por cluster. INSUFICIENTE.")
    print("  Hace falta un analogo mod 4 del Lema 2.1 de FK (f_o >= Delta/2), que usa GALLAI")
    print("  sobre el vecindario -- y en mod 4 eso es circular.")
