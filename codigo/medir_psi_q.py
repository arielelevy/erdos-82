# Capas mod-q (q=3,4) de M2-min: Psi_q = q^y P(deg_S = 0 mod q, todo v en S)
# Baselines coherentes: q=3 -> 1 (solo t=0); q=4 -> 2 (t=0 y t=2*uno; el nivel 2
# es la sombra de la paridad). Contraejemplo: la mala mod-2 embebe en q=4 nivel 2:
# prediccion prefijada Psi_4(contra) en [2.6, 3.4]; minimizadores/control:
# Psi_3 en [0.85, 1.15], Psi_4 en [1.8, 2.2]. Psi_3(contra): exploratorio.
# Ademas: perfil (H_w-q=3): E|g_hat_1|/(m-w) para (c,t) aleatorios, w=1..5
# (piso esperado ~ sqrt(pi/4)*sqrt(1/m); el contraejemplo deberia encenderse abajo).
import json, random, itertools, cmath, math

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

def psi_q(adj, m, y, trials, rng):
    h3 = h4 = 0
    verts = list(range(m))
    for _ in range(trials):
        S = rng.sample(verts, y)
        mask = 0
        for v in S:
            mask |= 1 << v
        degs = [bin(adj[v] & mask).count('1') for v in S]
        if all(d % 3 == 0 for d in degs):
            h3 += 1
        if all(d % 4 == 0 for d in degs):
            h4 += 1
    return 3 ** y * h3 / trials, 4 ** y * h4 / trials

def hwq3(adj, m, w, trials, rng):
    om = [cmath.exp(2j * math.pi * k / 3) for k in range(3)]
    tot = 0.0
    verts = list(range(m))
    for _ in range(trials):
        c = rng.sample(verts, w)
        ts = [rng.randrange(1, 3) for _ in c]      # colores no nulos
        cm = 0
        for u in c:
            cm |= 1 << u
        g = [0] * m
        for u, t in zip(c, ts):
            row = adj[u]
            for v in range(m):
                if (row >> v) & 1:
                    g[v] = (g[v] + t) % 3
        s = sum(om[g[v]] for v in range(m) if not (cm >> v) & 1)
        tot += abs(s) / (m - w)
    return tot / trials

if __name__ == '__main__':
    rng = random.Random(82)
    y = 6
    hosts = []
    res = json.load(open('resultados_funsearch/transicion_heterogeneidad.json', encoding='utf-8'))
    vistos = set()
    for r in res:
        if r.get('certificado') and r['m'] >= 36 and (r['m'], r['h']) not in vistos:
            vistos.add((r['m'], r['h']))
            hosts.append((f"min m={r['m']} h={r['h']} F={r['F']}", rebuild(r['m'], int(r['grafo_hex'], 16)), r['m']))
        if len(hosts) == 4:
            break
    hosts.append(("G(40,1/2)", gnp(40, 7), 40))
    hosts.append(("contraejemplo m=40", cross_host(40, 7), 40))

    print(f"y={y}, MC 1M por host; piso (H_w) ~ {math.sqrt(math.pi/4)*math.sqrt(1/40):.3f}")
    for nombre, adj, m in hosts:
        p3, p4 = psi_q(adj, m, y, 1_000_000, rng)
        hw = [hwq3(adj, m, w, 8_000, rng) for w in range(1, 6)]
        print(f"{nombre:26s} Psi_3={p3:.3f}  Psi_4={p4:.3f}   (H_w,q=3): " +
              " ".join(f"w={w}:{v:.3f}" for w, v in enumerate(hw, 1)))
