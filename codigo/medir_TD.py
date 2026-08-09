# (TD) — equidistribucion de clases de tipo a traves de D'_ac (R1_switching_TD secc. 2).
# Para plantillas (a,b,c) y cores F (|F| = y-3): clases T_pi por perfil sobre F u {a,b};
# z_pi = (|T_pi ∩ D'| - n·x) / sigma_hipergeom. Null: D' generico respecto de los tipos.
#
# CRITERIOS (fijados ANTES de correr; solo hosts G(m,1/2), clases con n >= 16):
#   CT1: media pooled de z^2 en [0.5, 2.0] por host x y.
#   CT2: fraccion de clases con |z| > 4 <= 2%.
#   Prediccion discriminante (lectura): el contraejemplo debe salir ELEVADO (D'
#   correlacionado con los bloques = el objeto coherente cuya ausencia es (TD)).
import json, random, itertools, math, time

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

def medir(adj, m, y, rondas, rng, nmin=16):
    zs = []
    for _ in range(rondas):
        a, c = rng.sample(range(m), 2)
        cand_b = adj[c] & ~adj[a] & ~((1 << a) | (1 << c))
        bs = [b for b in range(m) if (cand_b >> b) & 1]
        if not bs:
            continue
        b = rng.choice(bs)
        Dmask = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << b) | (1 << c))
        F = rng.sample([v for v in range(m) if v not in (a, b, c)], y - 3)
        base = list(F) + [a, b]
        excl = set(F) | {a, b, c}
        clases = {}
        M = 0; nD = 0
        for v in range(m):
            if v in excl:
                continue
            M += 1
            enD = (Dmask >> v) & 1
            nD += enD
            pi = 0
            for i, u in enumerate(base):
                pi |= ((adj[v] >> u) & 1) << i
            n, k = clases.get(pi, (0, 0))
            clases[pi] = (n + 1, k + enD)
        if M == 0 or nD in (0, M):
            continue
        x = nD / M
        for n, k in clases.values():
            if n < nmin:
                continue
            var = n * x * (1 - x) * (M - n) / (M - 1)
            if var <= 0:
                continue
            zs.append((k - n * x) / math.sqrt(var))
    z2 = [z * z for z in zs]
    return {'n_clases': len(zs),
            'media_z2': sum(z2) / len(z2) if z2 else None,
            'frac_z4': sum(1 for z in zs if abs(z) > 4) / len(zs) if zs else None,
            'max_abs_z': max(abs(z) for z in zs) if zs else None}

if __name__ == '__main__':
    rng = random.Random(82)
    hosts = [('G(256,1/2)', gnp(256, 7), 256, False),
             ('G(512,1/2)', gnp(512, 7), 512, False),
             ('contraejemplo m=40', cross_host(40, 7), 40, True)]
    fallas = []; salida = []
    for nombre, adj, m, control in hosts:
        for y in (4, 5):
            t0 = time.time()
            nmin = 16 if not control else 4   # control: m=40, clases chicas
            r = medir(adj, m, y, 300, rng, nmin)
            r.update({'host': nombre, 'm': m, 'y': y, 'control': control,
                      'segundos': round(time.time() - t0, 1)})
            salida.append(r)
            print(f"{nombre:20s} y={y} clases={r['n_clases']:5d} "
                  f"media_z2={r['media_z2']:.3f} frac|z|>4={r['frac_z4']:.4f} "
                  f"max|z|={r['max_abs_z']:.2f} ({r['segundos']}s)", flush=True)
            if not control and r['n_clases'] >= 500:
                if not (0.5 <= r['media_z2'] <= 2.0):
                    fallas.append(('CT1', nombre, y, r['media_z2']))
                if r['frac_z4'] > 0.02:
                    fallas.append(('CT2', nombre, y, r['frac_z4']))
    json.dump(salida, open('resultados_funsearch/medir_TD.json', 'w'), indent=1)
    print("\nVEREDICTO CT1/CT2:", "CUMPLEN" if not fallas else "FALLAN")
    for f in fallas:
        print("  FALLA:", f)
