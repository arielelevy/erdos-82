# Re-derivacion en frio de la identidad del flujo (RAM_switching_flow secc. 1) + medicion
# de las dos costuras de cuantificadores que M1 debe cerrar:
#   (a) promedios POR PAR de niveles vs agregados (E[Z|nivel] suma sobre todos los destinos)
#   (b) conectividad de la cadena: hay arista entre niveles ocupados consecutivos?
# La identidad en si es doble conteo bipartito (exacta); aca se verifica en enteros y se
# mide cuanto se pierde si M1 solo controla agregados.
import itertools, random

def phi(S, adj, y):
    degs = [bin(adj[v] & S_mask(S)).count('1') for v in S]
    best = None
    for r in range(0, y):
        if (y * r) % 2:      # target factible: y*r par (subreticulo de suma par)
            continue
        val = sum((d - r) ** 2 for d in degs)
        best = val if best is None else min(best, val)
    return best

def S_mask(S):
    m = 0
    for v in S:
        m |= 1 << v
    return m

def analizar(m, y, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for u, v in itertools.combinations(range(m), 2):
        if rng.random() < 0.5:
            adj[u] |= 1 << v; adj[v] |= 1 << u
    sets = list(itertools.combinations(range(m), y))
    idx = {S: i for i, S in enumerate(sets)}
    ph = [phi(S, adj, y) for S in sets]

    niveles = sorted(set(ph))
    ocup = {t: [i for i, p in enumerate(ph) if p == t] for t in niveles}

    # aristas = swaps S - u + w (todas); e[t][t'] = # aristas entre niveles
    from collections import defaultdict
    e = defaultdict(int)
    for i, S in enumerate(sets):
        Sset = set(S)
        for u in S:
            for w in range(m):
                if w in Sset:
                    continue
                T = tuple(sorted(Sset - {u} | {w}))
                j = idx[T]
                if j > i:            # cada arista una vez
                    a, b = sorted((ph[i], ph[j]))
                    e[(a, b)] += 1

    # (1) identidad por par: verificar en enteros contando de los dos lados
    fallas_identidad = 0
    for (a, b), cnt in e.items():
        if a == b:
            continue
        subidas = 0
        for i in ocup[a]:
            Sset = set(sets[i])
            for u in sets[i]:
                for w in range(m):
                    if w in Sset: continue
                    j = idx[tuple(sorted(Sset - {u} | {w}))]
                    if ph[j] == b:
                        subidas += 1
        if subidas != cnt:
            fallas_identidad += 1

    # (2) cadena de niveles ocupados consecutivos: mini-fosos (sin arista entre consecutivos)
    minifosos = []
    for t1, t2 in zip(niveles, niveles[1:]):
        if e.get((t1, t2), 0) == 0:
            minifosos.append((t1, t2))

    # (3) fraccion de aristas entre-niveles que SALTAN nivel ocupado (no consecutivos)
    cruzan = sum(c for (a, b), c in e.items() if a != b)
    salto = sum(c for (a, b), c in e.items()
                if a != b and niveles.index(b) - niveles.index(a) > 1)
    return {
        'm': m, 'y': y, 'niveles': len(niveles), 'S0': len(ocup.get(0, [])),
        'fallas_identidad': fallas_identidad,
        'minifosos': minifosos,
        'frac_salto': salto / cruzan if cruzan else 0.0,
    }

if __name__ == '__main__':
    for (m, y, seed) in [(12, 4, 1), (12, 4, 2), (13, 4, 3), (14, 4, 4), (12, 5, 5), (13, 5, 6), (14, 5, 7)]:
        r = analizar(m, y, seed)
        print(f"m={r['m']} y={r['y']} seed={seed}: niveles={r['niveles']} |S0|={r['S0']} "
              f"fallas_identidad={r['fallas_identidad']} minifosos={r['minifosos']} "
              f"frac_aristas_que_saltan={r['frac_salto']:.3f}")
