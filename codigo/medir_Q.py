# (Q) — el cociente central de M2-min (M2min_ensamblaje 2026-08-08, secc. 1):
#   (Q) = W1(a,b,c) / |W(a,b)|  vs  volumen V = C(m-3-|D'|, y-2)/C(m-3, y-2),
# con W(a,b) = ventana-1 deficiente en (a,b) (a no~ b, ambos en r-1, E en r) y
# W1 = los que ademas evitan D'_ac = (N(a) xor N(c)) \ {a,b,c}; plantilla valida:
# c ~ b, b en N(c)\N(a), b no~ a. Conteo EXHAUSTIVO sobre E (m<=40: C(37,3) <= 7770).
#
# CRITERIOS (fijados ANTES de correr; hosts no-control con >= 30 plantillas utiles):
#   CQ1 (agregado):  sum W1 / sum(|W(a,b)|*V) en [2/3, 3/2] por host y por y.
#   CQ2 (mediana):   mediana del ratio por plantilla (|W(a,b)| >= 5) en [1/2, 2].
#   Control (no criterio): contraejemplo m=40 — se reporta.
import json, random, itertools, math, time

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

def medir(adj, m, y, plantillas, rng):
    ratios = []; sw1 = 0.0; swv = 0.0; utiles = 0; sin_W = 0
    for _ in range(plantillas):
        a, c = rng.sample(range(m), 2)
        if (adj[a] >> c) & 1 == 0 and a != c:
            pass
        cand_b = adj[c] & ~adj[a] & ~((1 << a) | (1 << c))
        bs = [b for b in range(m) if (cand_b >> b) & 1 and not (adj[a] >> b) & 1]
        if not bs:
            continue
        b = rng.choice(bs)
        Dmask = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
        nD = bin(Dmask).count('1')
        resto = [v for v in range(m) if v not in (a, b, c)]
        V = (math.comb(m - 3 - nD, y - 2) / math.comb(m - 3, y - 2)) if m - 3 - nD >= y - 2 else 0.0
        if V == 0.0:
            continue
        nW = 0; nW1 = 0
        for E in itertools.combinations(resto, y - 2):
            Em = 0
            for v in E:
                Em |= 1 << v
            da = bin(adj[a] & Em).count('1')
            db = bin(adj[b] & Em).count('1')
            if da != db:
                continue
            Sm = Em | (1 << a) | (1 << b)
            ok = True
            for v in E:
                if bin(adj[v] & Sm).count('1') != da + 1:
                    ok = False
                    break
            if ok:
                nW += 1
                if Em & Dmask == 0:
                    nW1 += 1
        if nW == 0:
            sin_W += 1
            continue
        utiles += 1
        sw1 += nW1
        swv += nW * V
        if nW >= 5:
            ratios.append((nW1 / nW) / V)
    ratios.sort()
    return {'plantillas_utiles': utiles, 'sin_W': sin_W,
            'agregado': sw1 / swv if swv else None,
            'mediana': ratios[len(ratios) // 2] if ratios else None,
            'n_ratios': len(ratios)}

if __name__ == '__main__':
    rng = random.Random(82)
    hosts = []
    res = json.load(open('resultados_funsearch/transicion_heterogeneidad.json', encoding='utf-8'))
    vistos = set()
    for r in res:
        if r.get('certificado') and r['m'] >= 36 and (r['m'], r['h']) not in vistos:
            vistos.add((r['m'], r['h']))
            hosts.append((f"min m={r['m']} h={r['h']}", rebuild(r['m'], int(r['grafo_hex'], 16)), r['m'], False))
        if len(hosts) == 4:
            break
    hosts.append(('G(40,1/2)', gnp(40, 7), 40, False))
    hosts.append(('contraejemplo m=40', cross_host(40, 7), 40, True))

    fallas = []
    salida = []
    for nombre, adj, m, control in hosts:
        for y in (4, 5):
            t0 = time.time()
            r = medir(adj, m, y, 250, rng)
            r.update({'host': nombre, 'm': m, 'y': y, 'control': control,
                      'segundos': round(time.time() - t0, 1)})
            salida.append(r)
            print(f"{nombre:20s} y={y} utiles={r['plantillas_utiles']:3d} sin_W={r['sin_W']:3d} "
                  f"agregado={r['agregado'] if r['agregado'] is None else round(r['agregado'], 3)} "
                  f"mediana={r['mediana'] if r['mediana'] is None else round(r['mediana'], 3)} "
                  f"(n={r['n_ratios']}, {r['segundos']}s)", flush=True)
            json.dump(salida, open('resultados_funsearch/medir_Q.json', 'w'), indent=1)
            if not control and r['plantillas_utiles'] >= 30:
                if r['agregado'] is not None and not (2/3 <= r['agregado'] <= 1.5):
                    fallas.append(('CQ1', nombre, y, r['agregado']))
                if r['mediana'] is not None and not (0.5 <= r['mediana'] <= 2):
                    fallas.append(('CQ2', nombre, y, r['mediana']))
    print("\nVEREDICTO CQ1/CQ2:", "CUMPLEN" if not fallas else "FALLAN")
    for f in fallas:
        print("  FALLA:", f)
