# S1 (costura del ensamblaje, M2min_ensamblaje secc. 4): herencia de la normalizacion
# bajo borrado de D'_ac. Para pares plantilla (a,c): D' = N(a) sym-dif N(c) menos {a,c};
# para v fuera de D': dev(v) = (deg(v,D') - |D'| d_v/m) / sqrt(|D'| (d_v/m)(1-d_v/m)).
# Se mide la fraccion de vertices con |dev| > 3 por par, sobre 2000 pares aleatorios.
# CRITERIO (fijado antes): C1: minimizadores con media <= 0.02 y P95 <= 0.05;
# C2: contraejemplo con media > 0.10 (sus pares a,c en A0 tienen D' en A0 y todo Y
# queda outlier exacto: deg(v,D') = |D'| vs esperado 0.6|D'|).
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

def medir(adj, m, pares, rng):
    d = [bin(adj[u]).count('1') for u in range(m)]
    fracs = []
    for _ in range(pares):
        a, c = rng.sample(range(m), 2)
        Dp = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << c))
        nD = bin(Dp).count('1')
        if nD < 4:
            continue
        out = 0; tot = 0
        for v in range(m):
            if (Dp >> v) & 1 or v == a or v == c:
                continue
            p = d[v] / m
            var = nD * p * (1 - p)
            if var <= 0:
                continue
            dev = (bin(adj[v] & Dp).count('1') - nD * p) / math.sqrt(var)
            tot += 1
            if abs(dev) > 3:
                out += 1
        if tot:
            fracs.append(out / tot)
    fracs.sort()
    media = sum(fracs) / len(fracs)
    p95 = fracs[int(0.95 * len(fracs))]
    return media, p95, len(fracs)

if __name__ == '__main__':
    rng = random.Random(82)
    hosts = []
    res = json.load(open('resultados_funsearch/transicion_heterogeneidad.json', encoding='utf-8'))
    vistos = set()
    for r in res:
        if r.get('certificado') and r['m'] >= 36 and (r['m'], r['h']) not in vistos:
            vistos.add((r['m'], r['h']))
            hosts.append((f"min m={r['m']} h={r['h']}", rebuild(r['m'], int(r['grafo_hex'], 16)), r['m']))
        if len(hosts) == 6:
            break
    hosts.append(("G(40,1/2)", gnp(40, 7), 40))
    hosts.append(("contraejemplo m=40", cross_host(40, 7), 40))

    fallas = []
    for nombre, adj, m in hosts:
        media, p95, n = medir(adj, m, 2000, rng)
        print(f"{nombre:22s} frac>3sigma: media={media:.4f}  P95={p95:.4f}  (n={n})")
        if nombre.startswith('min') and (media > 0.02 or p95 > 0.05):
            fallas.append(('C1', nombre, media, p95))
        if nombre.startswith('contra') and media <= 0.10:
            fallas.append(('C2', nombre, media))
    print("\nC1 (min: media<=2%, P95<=5%) y C2 (contra: media>10%):",
          "CUMPLEN" if not fallas else f"FALLAN: {fallas}")
