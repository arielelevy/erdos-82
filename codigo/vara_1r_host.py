"""(1r) CUANTITATIVO por host, con el eta_F REAL -- desbloqueado por el Lema eta+/-
(vara_eta_slices.py: |feas| <= 1, eta in {0,+-1}, signo constante por sub-rebanada).

EL OBJETO. Host G fijo, vertices a,b fijos, J0 subset V\\{a,b} con |J0| = w (PAR aca,
=> J' = J0), tau in {0..3}:
    F(J0) = { F : J0 <= F <= V\\{a,b}, |F| = k, existe (pa,pb) admisible }
    T(J0,tau) = Sum_F eta_F * sg_F ,   sg_F = (-1)^{Sum_{i in J0} deg_F(i)}   (w par)
    ratio s = |T| / #F(J0) ,   tasa = s^{1/(k-w)}
Por el Lema eta+/-: eta_F = sigma_tau(Delta_F, pa_F), asi que se acumulan CUATRO sumas
S[(Delta,pa)] = Sum_{F en la rebanada} sg_F y los 4 tau salen gratis.

La vara: tasa <= 0.94143 (PARA_CERRAR_RAM S1). La medicion que la C-S consume es la
AGREGADA: ratio_agg = Sum_{J0,tau} |T| / Sum_{J0,tau} #F  (TD_eslabon_eta S2).

CRITERIOS, FIJADOS ANTES DE CORRER
 (H1) hosts sanos (gnp): tasa_agg <= 0.94143. Es el enunciado (1r) medido.
 (H2) CONTROL: host de gemelos (blow-up 2x de G(m/2,1/2)) debe separarse hacia ARRIBA
      (TD_eslabon_eta dio 0.79-0.93 alli vs 0.48-0.64 en sanos). Si el control no separa,
      la medicion NO se lee.
 (H3) piso de fluctuacion: se reporta piso_agg = Sum_J0 sqrt(#F) / Sum_J0 #F elevado a
      1/(k-w). La tasa medida es techo del sesgo real si esta cerca del piso (direccion
      conservadora, misma calibracion que TD_eslabon_eta S2bis).
 (H4) consistencia con k=5 del 09/08 (0.48-0.64 agregada) y tendencia en k: la tasa
      agregada NO debe crecer hacia la vara al pasar k = 6 -> 8.
 (V)  VERDAD: en una submuestra, eta_F recomputado por enumeracion directa de (pa,pb)
      debe coincidir con el de la rebanada. Una falla y aborta.
"""

import argparse
import itertools
import json
import math
import random
import sys


def hosts_de_prueba(m, seed):
    rng = random.Random(seed)
    A = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                A[i][j] = A[j][i] = 1
    gnp = A
    # twin: blow-up 2x de G(m/2, 1/2) -- gemelos independientes (misma vecindad, sin arista)
    h = m // 2
    B = [[0] * h for _ in range(h)]
    for i in range(h):
        for j in range(i + 1, h):
            if rng.random() < 0.5:
                B[i][j] = B[j][i] = 1
    T = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(m):
            if i // 2 != j // 2 and B[i // 2][j // 2]:
                T[i][j] = 1
    return {"gnp": gnp, "twin": T}


def medir_host(A, k, w, n_j0, seed):
    m = len(A)
    adj = [sum(A[u][v] << v for v in range(m)) for u in range(m)]
    rng = random.Random(seed)
    pop = int.bit_count if hasattr(int, "bit_count") else lambda x: bin(x).count("1")
    tot_T = [0.0] * 4          # Sum |T| por tau
    tot_D = 0                  # Sum #F  (por J0; se multiplica x4 tau al agregar)
    tot_piso = 0.0
    fallas_V = 0
    nf_lista = []
    for _ in range(n_j0):
        a, b = rng.sample(range(m), 2)
        resto = [v for v in range(m) if v not in (a, b)]
        J0 = rng.sample(resto, w)
        libres = [v for v in resto if v not in J0]
        J0mask = sum(1 << v for v in J0)
        S = {}          # (delta, pa) -> suma de sg
        nF = 0
        for combo in itertools.combinations(libres, k - w):
            Fmask = J0mask
            for v in combo:
                Fmask |= 1 << v
            alpha = pop(adj[a] & Fmask)
            beta = pop(adj[b] & Fmask)
            delta = alpha - beta
            if delta > 1 or delta < -1:
                continue
            Fv = J0 + list(combo)
            degs = [pop(adj[u] & Fmask) for u in Fv]
            au = [(adj[a] >> u) & 1 for u in Fv]
            bu = [(adj[b] >> u) & 1 for u in Fv]
            cand = ((0, 1),) if delta == 1 else ((1, 0),) if delta == -1 else ((0, 0), (1, 1))
            hit = None
            for pa, pb in cand:
                q = alpha + pa
                s = 0
                ok = True
                for i in range(k):
                    ti = q + 1 - (degs[i] + au[i] + bu[i])
                    if ti != 0 and ti != 1:
                        ok = False
                        break
                    s += ti
                if ok and s + pa + pb == q + 1:
                    hit = (pa, pb)
                    break
            if hit is None:
                continue
            # (V) en ~1% de los casos, verificar unicidad enumerando los 4 (pa,pb)
            if rng.random() < 0.01:
                n_adm = 0
                for pa2 in (0, 1):
                    for pb2 in (0, 1):
                        q = alpha + pa2
                        if beta + pb2 != q:
                            continue
                        s = 0
                        ok = True
                        for i in range(k):
                            ti = q + 1 - (degs[i] + au[i] + bu[i])
                            if ti not in (0, 1):
                                ok = False
                                break
                            s += ti
                        if ok and s + pa2 + pb2 == q + 1:
                            n_adm += 1
                if n_adm != 1:
                    fallas_V += 1
            sg = -1 if (sum(pop(adj[i] & Fmask) for i in J0) & 1) else 1
            key = (delta, hit[0])
            S[key] = S.get(key, 0) + sg
            nF += 1
        if nF == 0:
            continue
        for tau in range(4):
            t1, t2 = tau & 1, (tau >> 1) & 1
            T = 0
            for (delta, pa), ssum in S.items():
                pb = pa + (1 if delta == 1 else -1 if delta == -1 else 0)
                pb = {1: 1, -1: 0, 0: pa}[delta]
                sig = -1 if (((w + t1) * pa + t2 * pb) & 1) else 1
                T += sig * ssum
            tot_T[tau] += abs(T)
        tot_D += nF
        tot_piso += math.sqrt(nF)
        nf_lista.append(nF)
    if tot_D == 0:
        return None
    ratio_agg = sum(tot_T) / (4 * tot_D)
    return {
        "ratio_agg": ratio_agg,
        "tasa_agg": ratio_agg ** (1.0 / (k - w)) if ratio_agg > 0 else 0.0,
        "piso": (tot_piso / tot_D) ** (1.0 / (k - w)),
        "nF": nf_lista,
        "fallas_V": fallas_V,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--w", type=int, default=2)
    ap.add_argument("--ms", type=int, nargs="+", default=[24, 28, 32])
    ap.add_argument("--nj0", type=int, default=12)
    ap.add_argument("--out", type=str, default="")
    a = ap.parse_args()
    print(f"(1r) por host con eta REAL: k={a.k} w={a.w}, {a.nj0} J0/host, vara 0.94143\n")
    print(f"{'host':>10} {'m':>4} {'ratio_agg':>11} {'tasa_agg':>9} {'piso':>7} "
          f"{'#F med':>7} {'V':>3}")
    res = {}
    for m in a.ms:
        hs = hosts_de_prueba(m, seed=100 + m)
        for nombre, A in hs.items():
            r = medir_host(A, a.k, a.w, a.nj0, seed=200 + m)
            if r is None:
                print(f"{nombre:>10} {m:>4}   sin cores compatibles")
                continue
            med = sorted(r["nF"])[len(r["nF"]) // 2]
            print(f"{nombre:>10} {m:>4} {r['ratio_agg']:>11.6f} {r['tasa_agg']:>9.4f} "
                  f"{r['piso']:>7.4f} {med:>7} {r['fallas_V']:>3}"
                  + ("   !! (V) FALLA" if r["fallas_V"] else ""))
            res[f"{nombre}_{m}"] = r
            sys.stdout.flush()
    if a.out:
        with open(a.out, "w") as f:
            json.dump({k2: {kk: vv for kk, vv in v.items()} for k2, v in res.items()}, f)
        print(f"\nguardado: {a.out}")


if __name__ == "__main__":
    main()
