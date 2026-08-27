"""(SW-2) a k = 20: el mecanismo de switching monotono medido DONDE TIENE ESPACIO.

A k <= 9 el test exhaustivo (vara_sw2_switching.py) mostro que los bloques (|A|~1,
|X'|~1) no dejan lugar a los movimientos: granularidad. Aca: k = 20, sub-fibra de
exacto_w2 (filas de v1=0, v2=1 fijas), REBANADA DE GRADOS FIJA (los 2-switches
preservan el vector de grados => compat y sub-fibra automaticas), y MCMC con tilt
e^{lambda*sigma} para alcanzar el rango de densidad alta.

Identidad que usa el instrumento (combinatoria, no del chain): cada 2-switch tiene un
reverso, asi que  sum_{G: sigma=s} up_D(G) = sum_{G: sigma=s+D} down_D(G)  para cada
salto D. Dentro de un nivel sigma=s el muestreo tilteado es uniforme => el cociente de
niveles  n_{s+D}/n_s = avg_up_D(s) / avg_down_D(s+D)  se estima por promedios por bin,
y la cola  log P(sigma >= s*)  se integra encadenando cocientes.

CRITERIOS, FIJADOS ANTES DE CORRER
 (M-1) fraccion de muestras con densidad >= 0.8 y CERO switches que bajen sigma: = 0.
 (M-2) el cociente de niveles n_s/n_{s-1} (via la identidad) es < 1 en el rango alto
       (densidad >= 0.75) y DECRECE al subir s; a densidad >= 0.9, <= 0.5.
 (M-3) cola integrada: log2 P(densidad >= 0.9) <= -k  (forma e^{-ck} debil); se reporta
       tambien contra la prediccion fuerte Theta(k^2) = Theta(q^2).
 (M-4) disponibilidad forward en densidad alta: mediana de #switches down > 0 y
       creciente con sigma en el rango alto (la inanicion es del BACKWARD, no del fwd).
"""

import random
import sys
from collections import defaultdict

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 82
LAM_MAX = float(sys.argv[2]) if len(sys.argv) > 2 else 3.0
random.seed(SEED)
K = 20
V1, V2 = 0, 1


def construir(k):
    """Anclas + grafo compatible inicial (Havel-Hakimi sobre una eleccion de ventana)."""
    for _ in range(2000):
        am = random.getrandbits(k)
        bm = random.getrandbits(k)
        alpha = bin(am).count("1")
        beta = bin(bm).count("1")
        if not (7 <= alpha <= 13):
            continue
        for pa in (0, 1):
            pb = alpha - beta + pa
            if pb not in (0, 1):
                continue
            q = alpha + pa
            T = q + 1 - pa - pb          # peso del vector t (numero de "bajos" en t=1)
            if not (0 <= T <= k):
                continue
            tvec = [1] * T + [0] * (k - T)
            random.shuffle(tvec)
            deg = [q + 1 - ((am >> i) & 1) - ((bm >> i) & 1) - tvec[i] for i in range(k)]
            if any(d < 0 or d > k - 1 for d in deg) or sum(deg) % 2:
                continue
            # Havel-Hakimi
            nodos = sorted(range(k), key=lambda i: -deg[i])
            rem = deg[:]
            adj = [set() for _ in range(k)]
            ok = True
            for _ in range(k):
                nodos.sort(key=lambda i: -rem[i])
                u = nodos[0]
                d = rem[u]
                if d == 0:
                    break
                cand = [v for v in nodos[1:] if rem[v] > 0][:d]
                if len(cand) < d:
                    ok = False
                    break
                for v in cand:
                    adj[u].add(v)
                    adj[v].add(u)
                    rem[v] -= 1
                rem[u] = 0
            if ok and all(len(adj[i]) == deg[i] for i in range(k)):
                return am, bm, adj
    raise RuntimeError("no construyo")


def main():
    k = K
    am, bm, adj = construir(k)
    N1 = frozenset(adj[V1]) - {V2}
    N2 = frozenset(adj[V2]) - {V1}
    D = N1 & N2
    smax_teo = sum(1 for x in N1 for y in N2 if x != y)
    print(f"k={k} |N1|={len(N1)} |N2|={len(N2)} |D|={len(D)} smax_teo={smax_teo}")

    def omega(p, q2):
        return (p in N1 and q2 in N2) + (q2 in N1 and p in N2)

    def sigma_de(adj):
        return sum(1 for x in N1 for y in N2 if x != y and y in adj[x])

    libre = lambda a, b: a >= 2 and b >= 2

    def switches(adj):
        """Lista de (a,b,c,d, dsig): borrar ab,cd; agregar ac,bd. Solo pares libres."""
        edges = [(a, b) for a in range(2, k) for b in adj[a] if b > a and b >= 2]
        out = []
        ne = len(edges)
        for i in range(ne):
            a, b = edges[i]
            for j in range(i + 1, ne):
                c, d = edges[j]
                if len({a, b, c, d}) < 4:
                    continue
                for (c2, d2) in ((c, d), (d, c)):
                    if c2 in adj[a] or d2 in adj[b]:
                        continue
                    ds = -omega(a, b) - omega(c2, d2) + omega(a, c2) + omega(b, d2)
                    out.append((a, b, c2, d2, ds))
        return out

    sig = sigma_de(adj)
    # estadistica por nivel: sum up_1, up_2, down_1, down_2, #muestras, #fwd-total
    S = defaultdict(lambda: [0, 0, 0, 0, 0, 0])
    m1_viol = 0
    m1_tot = 0
    pasos_por_lambda = 6000
    muestreo_cada = 15
    lams = [0.0, 0.15, 0.3, 0.45, 0.6, 0.8, 1.0, 1.3, 1.7, 2.2, 3.0, 4.0, 5.0, 6.5, 8.0]
    for lam in [x for x in lams if x <= LAM_MAX]:
        for paso in range(pasos_por_lambda):
            sw = switches(adj)
            if not sw:
                break
            a, b, c, d, ds = random.choice(sw)
            import math
            if ds >= 0 or random.random() < math.exp(lam * ds):
                adj[a].discard(b); adj[b].discard(a)
                adj[c].discard(d); adj[d].discard(c)
                adj[a].add(c); adj[c].add(a)
                adj[b].add(d); adj[d].add(b)
                sig += ds
            if paso % muestreo_cada == 0 and paso > pasos_por_lambda // 3:
                st = S[sig]
                n_dn = 0
                for (_, _, _, _, ds2) in sw:
                    if ds2 == 1:
                        st[0] += 1
                    elif ds2 == 2:
                        st[1] += 1
                    elif ds2 == -1:
                        st[2] += 1
                        n_dn += 1
                    elif ds2 == -2:
                        st[3] += 1
                        n_dn += 1
                st[4] += 1
                st[5] += n_dn
                if sig >= 0.8 * smax_teo:
                    m1_tot += 1
                    if n_dn == 0:
                        m1_viol += 1
    niveles = sorted(S)
    print(f"rango de sigma visitado: {niveles[0]}..{niveles[-1]} "
          f"(densidad max {niveles[-1]/smax_teo:.3f})")
    print("nivel  dens   muestras  avg_up1  avg_dn1  avg_up2  avg_dn2  fwd_med")
    for s in niveles:
        u1, u2, d1, d2, n, fw = S[s]
        if n < 20:
            continue
        print(f"{s:5d}  {s/smax_teo:.3f}  {n:7d}  {u1/n:7.2f}  {d1/n:7.2f}  "
              f"{u2/n:7.2f}  {d2/n:7.2f}  {fw/n:7.1f}")
    # cocientes de nivel y cola integrada (usando salto 1 si hay, si no salto 2)
    import math
    logratio_acum = 0.0
    print("\ncocientes n_s/n_{s-1} (identidad up/down), rango alto:")
    cola = {}
    for s in niveles:
        u1p, _, d1p, _, np_, _ = S[s - 1] if (s - 1) in S else (0,) * 6
        u1, u2, d1, d2, n, fw = S[s]
        if np_ >= 20 and n >= 20 and d1 > 0 and u1p > 0:
            r = (u1p / np_) / (d1 / n)
            logratio_acum += math.log(r)
            cola[s] = logratio_acum
            if s / smax_teo >= 0.6:
                print(f"  s={s} dens={s/smax_teo:.3f}  n_s/n_(s-1) = {r:.4f}")
    if cola:
        base = min(cola)
        objetivo = 0.9 * smax_teo
        alcanz = [s for s in cola if s >= objetivo]
        if alcanz:
            s9 = min(alcanz)
            log2_cola = (cola[s9] - cola[base]) / math.log(2)
            print(f"\n(M-3) log2[n_(dens 0.9)/n_(dens {base/smax_teo:.2f})] ~ {log2_cola:.1f}"
                  f"   (criterio: <= -{k})")
        else:
            print(f"\n(M-3) el chain no alcanzo densidad 0.9 (max {niveles[-1]/smax_teo:.3f})"
                  " — reportar como esta: la cola es mas chica que lo medible con este tilt")
    print(f"\n(M-1) muestras con dens>=0.8 y CERO switches down: {m1_viol}/{m1_tot}")


if __name__ == "__main__":
    main()
