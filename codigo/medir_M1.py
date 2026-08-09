# M1 (bulk): mediciones con criterio prefijado — 2026-08-09.
# Insumos de M1 (documentos/M1_bulk_2026-08-09.md): tilt condicional de Z, bajadas por
# nivel del potencial Phi, y el Lema S1 formal (teorema deterministico, se verifica exacto).
#
# CRITERIOS (fijados ANTES de correr):
#   C2 (tilt acotado):   E[Z | Phi <= t*] / E[Z] en [1/4, 4], t* = max(4, mediana(Phi)//4),
#                        en todos los hosts NO-control con >= 200 muestras bajo t*.
#   C3 (bajadas/nivel):  en todo nivel t >= 4 con >= 50 muestras (hosts no-control):
#                        fraccion de S sin bajada estricta <= 1/2  y  avg-bajadas >= 1.
#   C4 (S1 exacta):      para todo par (a,c) muestreado: sum_v dev(v)^2 <= lam/kappa0,
#                        lam = ||A - p 1^T||_2^2. CERO violaciones (es teorema: una falla
#                        es error de algebra o de codigo, no del host).
#   Control (no criterio): contraejemplo m=40 (cross_host) puede fallar C2/C3 — rama A1.
#   Lectura (no criterio): Var(ln Z) — a escala medible el regimen log-normal no arranca
#                        (sigma^2 ~ y/4 - ln4 <= 0 para y <= 5); se reporta contra 1/E[Z].
#
# Salida incremental: resultados_funsearch/medir_M1.json (se reescribe por host).
import json, random, itertools, math, os, sys, time

PYJSON = 'resultados_funsearch/medir_M1.json'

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

def phi(degs, y):
    # min sobre targets factibles (y*r par) de sum (d-r)^2
    best = None
    for r in range(y):
        if (y * r) % 2:
            continue
        s = sum((d - r) * (d - r) for d in degs)
        if best is None or s < best:
            best = s
    return best

def medir_host(nombre, adj, m, y, muestras, rng, control):
    t0 = time.time()
    datos = []          # (Phi, Z, Zdesc)
    for _ in range(muestras):
        S = rng.sample(range(m), y)
        Smask = 0
        for v in S:
            Smask |= 1 << v
        degs = {v: (adj[v] & Smask).bit_count() for v in S}
        f0 = phi(list(degs.values()), y)
        Z = 0; Zd = 0
        for u in S:
            au = adj[u]
            resto = Smask & ~(1 << u)
            for c in range(m):
                if (Smask >> c) & 1 or c == u:
                    continue
                diff = (au ^ adj[c]) & resto
                if diff.bit_count() != 1:
                    continue
                Z += 1
                w = diff.bit_length() - 1
                # vector de grados de S-u+c, directo (sin teoria de signos)
                nueva = [degs[v] for v in S if v != u and v != w]
                nueva.append(degs[w] + (1 if (adj[c] >> w) & 1 else -1))
                nueva.append((adj[c] & resto).bit_count())
                if phi(nueva, y) < f0:
                    Zd += 1
        datos.append((f0, Z, Zd))

    n = len(datos)
    EZ = sum(z for _, z, _ in datos) / n
    lnzs = [math.log(z) for _, z, _ in datos if z > 0]
    frac0 = 1 - len(lnzs) / n
    if len(lnzs) > 1:
        mu = sum(lnzs) / len(lnzs)
        varln = sum((x - mu) ** 2 for x in lnzs) / (len(lnzs) - 1)
    else:
        varln = None
    fis = sorted(f for f, _, _ in datos)
    mediana = fis[n // 2]
    tstar = max(4, mediana // 4)
    bajo = [z for f, z, _ in datos if f <= tstar]
    tilt = (sum(bajo) / len(bajo) / EZ) if (bajo and EZ > 0) else None

    niveles = {}
    for f, z, zd in datos:
        a = niveles.setdefault(f, [0, 0, 0, 0])
        a[0] += 1; a[1] += z; a[2] += zd; a[3] += (zd == 0)
    tabla = {t: {'n': a[0], 'avgZ': a[1] / a[0], 'avgBaj': a[2] / a[0],
                 'fracMuertos': a[3] / a[0]} for t, a in sorted(niveles.items())}

    c = y / math.log2(m)
    res = {'host': nombre, 'm': m, 'y': y, 'c': round(c, 3), 'control': control,
           'muestras': n, 'EZ': EZ, 'pred_EZ': y * y * m ** (1 - c),
           'VarlnZ': varln, 'fracZ0': frac0, 'medianaPhi': mediana,
           'tstar': tstar, 'n_bajo_tstar': len(bajo), 'tilt': tilt,
           'niveles': tabla, 'segundos': round(time.time() - t0, 1)}
    return res

def medir_S1_exacta(nombre, adj, m, rng, pares=300):
    import numpy as np
    A = np.zeros((m, m))
    for v in range(m):
        for u in range(m):
            if (adj[v] >> u) & 1:
                A[v, u] = 1.0
    p = A.sum(1) / m
    B = A - p[:, None]
    lam = float(np.linalg.norm(B, 2) ** 2)
    peor = 0.0; viol = 0; usados = 0
    for _ in range(pares):
        a, c = rng.sample(range(m), 2)
        Dmask = (adj[a] ^ adj[c]) & ~((1 << a) | (1 << c))
        Dl = [v for v in range(m) if (Dmask >> v) & 1]
        D = len(Dl)
        if D < 4:
            continue
        usados += 1
        fuera = [v for v in range(m) if not ((Dmask >> v) & 1) and v not in (a, c)
                 and 0 < p[v] < 1]
        kappa0 = min(p[v] * (1 - p[v]) for v in fuera)
        X = A[np.ix_(fuera, Dl)].sum(1)
        pv = p[fuera]
        dev2 = ((X - D * pv) ** 2 / (D * pv * (1 - pv))).sum()
        cota = lam / kappa0
        peor = max(peor, dev2 / cota)
        if dev2 > cota * (1 + 1e-9):
            viol += 1
    return {'host': nombre, 'm': m, 'lam': lam, 'lam_sobre_m': lam / m,
            'pares': usados, 'violaciones': viol, 'peor_ratio': peor}

if __name__ == '__main__':
    rng = random.Random(82)
    hosts = []   # (nombre, adj, m, ys, muestras, control)
    mins = []
    for intento in range(3):
        try:
            res = json.load(open('resultados_funsearch/transicion_heterogeneidad.json',
                                 encoding='utf-8'))
            break
        except Exception:
            time.sleep(5)
    vistos = set()
    for r in res:
        if r.get('certificado') and r['m'] >= 36 and (r['m'], r['h']) not in vistos:
            vistos.add((r['m'], r['h']))
            mins.append((f"min m={r['m']} h={r['h']}", rebuild(r['m'], int(r['grafo_hex'], 16)), r['m']))
        if len(mins) == 4:
            break
    for nombre, adj, m in mins:
        hosts.append((nombre, adj, m, [4, 5], 60000, False))
    hosts.append(('G(128,1/2)', gnp(128, 7), 128, [5], 30000, False))
    hosts.append(('G(256,1/2)', gnp(256, 7), 256, [5], 20000, False))
    hosts.append(('G(512,1/2)', gnp(512, 7), 512, [5], 12000, False))
    hosts.append(('contraejemplo m=40', cross_host(40, 7), 40, [5], 60000, True))

    salida = {'Z': [], 'S1': []}
    for nombre, adj, m, ys, muestras, control in hosts:
        for y in ys:
            r = medir_host(nombre, adj, m, y, muestras, rng, control)
            salida['Z'].append(r)
            print(f"{nombre:20s} y={y} c={r['c']:.3f} n={r['muestras']} "
                  f"E[Z]={r['EZ']:.1f} (pred {r['pred_EZ']:.0f}) VarlnZ={r['VarlnZ']:.4f} "
                  f"fracZ0={r['fracZ0']:.4f} medianaPhi={r['medianaPhi']} "
                  f"tilt={r['tilt'] if r['tilt'] is None else round(r['tilt'], 3)} "
                  f"({r['segundos']}s)", flush=True)
            json.dump(salida, open(PYJSON, 'w'), indent=1)
    for nombre, adj, m, ys, muestras, control in hosts:
        s1 = medir_S1_exacta(nombre, adj, m, rng)
        salida['S1'].append(s1)
        print(f"S1 {nombre:20s} lam/m={s1['lam_sobre_m']:.3f} pares={s1['pares']} "
              f"violaciones={s1['violaciones']} peor_ratio={s1['peor_ratio']:.4f}", flush=True)
        json.dump(salida, open(PYJSON, 'w'), indent=1)

    # ---- veredicto con los criterios prefijados ----
    fallas = []
    for r in salida['Z']:
        if r['control']:
            continue
        if r['tilt'] is not None and r['n_bajo_tstar'] >= 200 and not (0.25 <= r['tilt'] <= 4):
            fallas.append(('C2', r['host'], r['y'], r['tilt']))
        for t, a in r['niveles'].items():
            if int(t) >= 4 and a['n'] >= 50:
                if a['fracMuertos'] > 0.5:
                    fallas.append(('C3-muertos', r['host'], r['y'], t, a['fracMuertos']))
                if a['avgBaj'] < 1:
                    fallas.append(('C3-avgbaj', r['host'], r['y'], t, a['avgBaj']))
    for s1 in salida['S1']:
        if s1['violaciones']:
            fallas.append(('C4', s1['host'], s1['violaciones']))
    print("\nVEREDICTO C2/C3/C4:", "CUMPLEN" if not fallas else "FALLAN")
    for f in fallas:
        print("  FALLA:", f)
