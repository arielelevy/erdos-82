# Capa mod-2 de M2-min: Psi = 2^y P(deg_S = 0 mod 2) = sum_w C(y,w) beta_w
#   beta_w = E_{c,T}[(-1)^{e_G(c,T)}], |c|=w, |T|=y-w disjuntos
#   e_G(c,T) = |T inter O_c| con O_c = soporte de sum_{u in c} A_u (F2) fuera de c
# (H_w): E_c |1 - 2|O_c|/(m-w)| chico => beta_w chico via W1.
# Prediccion prefijada: minimizadores certificados y G(m,1/2): Psi en [1.8, 2.2];
# host contraejemplo (bloque A0xY completo): Psi ~ 3.0 con exceso localizado en w.
import json, random, itertools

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

def psi_mc(adj, m, y, trials, rng):
    hits = 0
    verts = list(range(m))
    for _ in range(trials):
        S = rng.sample(verts, y)
        mask = 0
        for v in S:
            mask |= 1 << v
        if all(bin(adj[v] & mask).count('1') % 2 == 0 for v in S):
            hits += 1
    return (1 << y) * hits / trials

def beta_w_mc(adj, m, y, w, trials, rng):
    tot = 0
    verts = list(range(m))
    for _ in range(trials):
        sel = rng.sample(verts, y)
        c = sel[:w]; T = sel[w:]
        cm = 0
        for u in c:
            cm |= 1 << u
        e = sum(bin(adj[v] & cm).count('1') for v in T)
        tot += -1 if e & 1 else 1
    return tot / trials

def hw_mc(adj, m, w, trials, rng):
    tot = 0.0
    verts = list(range(m))
    for _ in range(trials):
        c = rng.sample(verts, w)
        cm = 0; s = 0
        for u in c:
            cm |= 1 << u
        for u in c:
            s ^= adj[u]
        o = bin(s & ~cm).count('1')
        tot += abs(1 - 2 * o / (m - w))
    return tot / trials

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

if __name__ == '__main__':
    from math import comb
    rng = random.Random(82)
    y = 8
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

    for nombre, adj, m in hosts:
        psi = psi_mc(adj, m, y, 300_000, rng)
        fila = []
        suma = 2.0  # w=0 y w=y
        for w in range(1, y):
            b = beta_w_mc(adj, m, y, w, 60_000, rng)
            contrib = comb(y, w) * b
            suma += contrib
            fila.append(f"w={w}:{contrib:+.2f}")
        print(f"{nombre:26s} Psi={psi:.3f}  (2 + sum C*beta = {suma:.3f})")
        print(f"    contribs C(y,w)*beta_w: " + "  ".join(fila))
        hw = [hw_mc(adj, m, w, 20_000, rng) for w in range(1, 7)]
        print(f"    (H_w) E|1-2|O_c||/(m-w): " + "  ".join(f"w={w}:{v:.3f}" for w, v in enumerate(hw, 1)))
