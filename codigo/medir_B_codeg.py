# B(G): anisotropia de la matriz de codegrees — el parametro de la dicotomia
# contraer-o-contar para T2 (EQ_T2_cuarto_acceso secc. 2).
#   z_uv = (codeg(u,v) - d_u d_v/m) / sqrt((m-2) p_u p_v (1 - p_u p_v)),  p_u = d_u/m
#   B_par  = sqrt(media z^2)                     (anisotropia por pares)
#   B_spec = lambda_max(C) / (2 s_medio sqrt(m)) (anisotropia direccional, escala Wigner)
# CRITERIO (fijado antes): C1: B_par < 1.5 en todos los minimizadores certificados
# (=> hosts duros codegree-balanceados => rama "contar"); C2: B_par > 2 en contraejemplo
# y blow-up (control positivo del estadistico).
import json, random, itertools, math
import numpy as np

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

def gnp(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < 0.5:
            adj[u] |= 1 << v; adj[v] |= 1 << u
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

def star_blowup(m, seed):
    rng = random.Random(seed)
    bs = m // 4
    adj = [0] * m
    for u in range(bs):
        for v in range(bs, m):
            adj[u] |= 1 << v; adj[v] |= 1 << u
    for b in range(4):
        for u, v in itertools.combinations(range(b * bs, (b + 1) * bs), 2):
            if rng.random() < 0.5:
                adj[u] |= 1 << v; adj[v] |= 1 << u
    return adj

def B_de_G(adj, m):
    d = [bin(adj[u]).count('1') for u in range(m)]
    p = [du / m for du in d]
    C = np.zeros((m, m))
    z2 = []
    for u in range(m):
        for v in range(u + 1, m):
            cod = bin(adj[u] & adj[v]).count('1')
            esp = d[u] * d[v] / m
            var = (m - 2) * p[u] * p[v] * (1 - p[u] * p[v])
            z = (cod - esp) / math.sqrt(var) if var > 0 else 0.0
            z2.append(z * z)
            C[u, v] = C[v, u] = cod - esp
    B_par = math.sqrt(sum(z2) / len(z2))
    s_med = math.sqrt(np.mean([(m - 2) * p[u] * p[v] * (1 - p[u] * p[v])
                               for u in range(m) for v in range(u + 1, m)]))
    lam = np.max(np.abs(np.linalg.eigvalsh(C)))
    B_spec = lam / (2 * s_med * math.sqrt(m))
    return B_par, B_spec

if __name__ == '__main__':
    hosts = []
    res = json.load(open('resultados_funsearch/transicion_heterogeneidad.json', encoding='utf-8'))
    vistos = set()
    for r in res:
        if r.get('certificado') and r['m'] >= 36 and (r['m'], r['h']) not in vistos:
            vistos.add((r['m'], r['h']))
            hosts.append((f"min m={r['m']} h={r['h']} F={r['F']}", rebuild(r['m'], int(r['grafo_hex'], 16)), r['m']))
        if len(hosts) == 8:
            break
    for s in (7, 8, 9):
        hosts.append((f"G(40,1/2) s{s}", gnp(40, s), 40))
    hosts.append(("contraejemplo m=40", cross_host(40, 7), 40))
    hosts.append(("blow-up estrella m=40", star_blowup(40, 7), 40))

    fallas = []
    for nombre, adj, m in hosts:
        bp, bs = B_de_G(adj, m)
        print(f"{nombre:26s} B_par={bp:.3f}  B_spec={bs:.3f}")
        if nombre.startswith('min') and bp >= 1.5:
            fallas.append(('C1', nombre, bp))
        if (nombre.startswith('contra') or nombre.startswith('blow')) and bp <= 2:
            fallas.append(('C2', nombre, bp))
    print("\nC1 (min B_par<1.5) y C2 (estructura B_par>2):",
          "CUMPLEN" if not fallas else f"FALLAN: {fallas}")
