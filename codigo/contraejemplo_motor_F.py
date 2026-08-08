# El otro lado del contraejemplo al eslabon "gemelos-entre-clases => A1 => F lineal":
# host G con bloque cruzante completo A0 x Y (rango 1, sesgo ~1/2 medido) pero
# ALEATORIO dentro de las clases => sin gemelos de fila completa => A1 no aplica.
# Se mide F exacto y se compara contra el host "bloque puro" (que si tiene gemelos
# plenos: A0 entero es clase de gemelos => F >= |A0| = m/2 por A1).
import itertools, random, sys
from exact_F_cpsat import certified_F

def host(m, seed, dentro_aleatorio):
    rng = random.Random(seed)
    adj = [0] * m
    A0 = range(m // 2)
    Y = range(m // 2, 3 * m // 4)
    for u in A0:
        for v in Y:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    if dentro_aleatorio:
        for clase in (list(range(m // 2)), list(range(m // 2, m))):
            for u, v in itertools.combinations(clase, 2):
                if rng.random() < 0.5:
                    adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

if __name__ == '__main__':
    m = 24
    print("host bloque puro (control: A1 aplica, F >= m/2 = 12):")
    adj = host(m, 0, False)
    F, cert, dg = certified_F(adj, m, None, 60.0, 300.0, workers=2)
    print(f"  F={F} cert={cert} d={dg}")
    print("host contraejemplo (aleatorio dentro de clases, sin gemelos plenos):")
    for seed in (1, 2, 3):
        adj = host(m, seed, True)
        F, cert, dg = certified_F(adj, m, None, 60.0, 300.0, workers=2)
        print(f"  seed={seed}: F={F} cert={cert} d={dg}", flush=True)
