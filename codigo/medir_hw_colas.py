# Colas de (H_w): P_c( |1 - 2 wt(A 1_c)/(m-w)| > umbral ) para c aleatorio de tamano w.
# El Teorema Psi necesita la cola en umbral y^{-2} (asintotico); a m computable el piso
# sqrt(2/pi m) ~ 0.14 domina, asi que se mide la cola en 2*piso y 3*piso como proxy.
# Prediccion: hosts reales ~ colas gaussianas chicas; contraejemplo: cola gorda en w>=2
# (sus XOR-modulos = subconjuntos pares de Y).
import json, random, itertools, math

def rebuild(m, cod):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if (cod >> k) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj

def cross_host(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for u in range(m // 2):
        for v in range(m // 2, 3 * m // 4):
            adj[u] |= 1 << v; adj[v] |= 1 << u
    for clase in (range(m // 2), range(m // 2, m)):
        for u, v in itertools.combinations(clase, 2):
            if rng.random() < 0.5:
                adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def gnp(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < 0.5:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def colas(adj, m, w, trials, rng, umbrales):
    exc = [0] * len(umbrales)
    verts = list(range(m))
    for _ in range(trials):
        c = rng.sample(verts, w)
        cm = 0; s = 0
        for u in c:
            cm |= 1 << u
            s ^= adj[u]
        beta = abs(1 - 2 * bin(s & ~cm).count('1') / (m - w))
        for i, t in enumerate(umbrales):
            if beta > t:
                exc[i] += 1
    return [e / trials for e in exc]

if __name__ == '__main__':
    rng = random.Random(82)
    T = 30_000
    hosts = []
    res = json.load(open('resultados_funsearch/transicion_heterogeneidad.json', encoding='utf-8'))
    vistos = set()
    for r in res:
        if r.get('certificado') and r['m'] >= 36 and (r['m'], r['h']) not in vistos:
            vistos.add((r['m'], r['h']))
            hosts.append((f"min m={r['m']} h={r['h']}", rebuild(r['m'], int(r['grafo_hex'], 16)), r['m']))
        if len(hosts) == 3:
            break
    hosts.append(("G(40,1/2)", gnp(40, 7), 40))
    hosts.append(("contraejemplo m=40", cross_host(40, 7), 40))

    for nombre, adj, m in hosts:
        piso = math.sqrt(2 / (math.pi * m))
        u2, u3 = 2 * piso, 3 * piso
        print(f"{nombre:22s} (piso={piso:.3f})  P(beta > 2piso) | P(beta > 3piso):")
        for w in range(1, 7):
            p2, p3 = colas(adj, m, w, T, rng, (u2, u3))
            print(f"    w={w}:  {p2:.4f} | {p3:.4f}")
