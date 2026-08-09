# Test de escalamiento de (H-barra-final): P_{|J|=j}( beta_J > m^{-1/4} ) vs m.
# El Teorema H-cola (layer-cake) pide cola <= m^{-C} con C > c + 1/4 ~ 0.8.
# CRITERIO (fijado antes): C1: G(m,1/2) con 0 excedencias en 100k muestras para todo
# m in {100,200,400,800}, j in {4,6}  (=> cola < 1e-5, C_emp >= 5 ln10/ln m: 2.5 a m=100,
# 1.7 a m=800 — cumple C > 0.8 con margen). C2: host con XOR-modulos (bloque cruzante):
# masa > 1% constante en m (control positivo: sin decaimiento, C ~ 0).
import random, math

def gnp(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for u in range(m):
        for v in range(u + 1, m):
            if rng.random() < 0.5:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
    return adj

def cross_host(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for u in range(m // 2):
        for v in range(m // 2, 3 * m // 4):
            adj[u] |= 1 << v; adj[v] |= 1 << u
    for a, b in ((0, m // 2), (m // 2, m)):
        for u in range(a, b):
            for v in range(u + 1, b):
                if rng.random() < 0.5:
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
    return adj

def cola(adj, m, j, trials, rng):
    t = m ** -0.25
    exc = 0
    verts = list(range(m))
    for _ in range(trials):
        J = rng.sample(verts, j)
        s = 0
        jm = 0
        for u in J:
            s ^= adj[u]
            jm |= 1 << u
        beta = abs(1 - 2 * bin(s & ~jm).count('1') / (m - j))
        if beta > t:
            exc += 1
    return exc

if __name__ == '__main__':
    rng = random.Random(82)
    T = 100_000
    print(f"umbral m^(-1/4); {T} muestras por celda")
    fallas = []
    for m in (100, 200, 400, 800):
        fila = []
        for j in (4, 6):
            e = cola(gnp(m, m), m, j, T, rng)
            fila.append(f"j={j}: {e}")
            if e > 0:
                fallas.append(('C1', m, j, e))
        cemp = 5 * math.log(10) / math.log(m)
        print(f"G({m},1/2):  excedencias  " + "   ".join(fila) +
              f"   (0 excedencias => C_emp >= {cemp:.2f})")
    for m in (100, 400):
        fila = []
        for j in (4, 6):
            e = cola(cross_host(m, m), m, j, T, rng)
            fila.append(f"j={j}: {e/T:.4f}")
            if j == 4 and e / T <= 0.01:
                fallas.append(('C2', m, j, e / T))
        print(f"cross({m}):  masa de cola  " + "   ".join(fila))
    print("\nC1 (aleatorios: 0 excedencias) y C2 (XOR-modulos: masa > 1%):",
          "CUMPLEN" if not fallas else f"FALLAN: {fallas}")
