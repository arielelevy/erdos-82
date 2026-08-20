"""El endgame REAL de la arquitectura: descenso por k-swaps desde el S del pipeline.
phi = sum_u (deg_S(u) - r)^2 minimizado sobre r. Fases: k=1 goloso (vectorizado exacto);
al atascarse, caminata k=1 tipo Metropolis con subidas acotadas; cada 40 pasos atascados,
rescate k=2 EXHAUSTIVO. Exito = phi = 0: regular inducido exacto, verificado a mano."""
import json
import sys
import time

import numpy as np

from R1_pr_pipeline import gnp, leer


def phi_de(degs):
    r = int(round(np.median(degs)))
    cand = [(int(((degs - rr) ** 2).sum()), rr) for rr in (r - 1, r, r + 1)]
    return min(cand)


def movs_k1(A, Sa, degs, fuera, r):
    """phi(nuevo) para todos los 1-swaps (v_i sale, w entra), exacto."""
    y = len(Sa)
    out = []
    for i in range(y):
        v = Sa[i]
        base = np.delete(degs - A[Sa, v], i)
        resto = np.delete(Sa, i)
        dw = A[np.ix_(fuera, resto)].sum(1)
        todo = np.concatenate([base[None, :] + A[np.ix_(fuera, resto)], dw[:, None]], axis=1)
        ph = ((todo - r) ** 2).sum(1)
        out.append(ph)
    return out                      # lista de arrays (por v_i, sobre fuera)


def rescate_k2(A, Sa, degs, fuera, phi, r):
    """el mejor 2-swap, exhaustivo, vectorizado sobre pares entrantes."""
    y, nf = len(Sa), len(fuera)
    iw1, iw2 = np.triu_indices(nf, k=1)
    Af = A[np.ix_(fuera, Sa)]
    cruz = A[np.ix_(fuera, fuera)]
    for i1 in range(y):
        for i2 in range(i1 + 1, y):
            v1, v2 = Sa[i1], Sa[i2]
            keep = np.delete(np.arange(y), [i1, i2])
            resto = Sa[keep]
            base = degs[keep] - A[resto, v1] - A[resto, v2]
            Br = Af[:, keep]
            dpar = Br[iw1] + Br[iw2]
            s_in = Br.sum(1)
            d1 = s_in[iw1] + cruz[iw1, iw2]
            d2 = s_in[iw2] + cruz[iw1, iw2]
            for rr in (r - 1, r, r + 1):
                ph = ((base[None, :] + dpar - rr) ** 2).sum(1) + (d1 - rr) ** 2 + (d2 - rr) ** 2
                j = int(ph.argmin())
                if ph[j] < phi:
                    S2 = np.concatenate([resto, [fuera[iw1[j]], fuera[iw2[j]]]])
                    return [int(v) for v in S2], int(ph[j])
    return None, None


def descenso(A, S, max_pasos=600, semilla=3):
    m = len(A)
    rng = np.random.default_rng(semilla)
    S = list(S)
    mejor_phi = 10 ** 9
    atascado = 0
    for paso in range(max_pasos):
        Sa = np.array(S)
        degs = A[np.ix_(S, S)].sum(1)
        phi, r = phi_de(degs)
        if phi == 0:
            return S, int(degs[0]), paso
        if phi < mejor_phi:
            mejor_phi, atascado = phi, 0
        else:
            atascado += 1
        fuera = np.array([w for w in range(m) if w not in set(S)])
        phs = movs_k1(A, Sa, degs, fuera, r)
        gmin = min(int(p.min()) for p in phs)
        if gmin < phi:                          # goloso
            for i, p in enumerate(phs):
                if int(p.min()) == gmin:
                    S[i] = int(fuera[int(p.argmin())])
                    break
            continue
        if atascado > 0 and atascado % 40 == 0:  # rescate k=2 exhaustivo
            S2, p2 = rescate_k2(A, Sa, degs, fuera, phi, r)
            if S2 is not None:
                S = S2
                continue
        # caminata Metropolis k=1 con subida acotada
        cand = []
        for i, p in enumerate(phs):
            for j in np.where(p <= phi + 4)[0]:
                cand.append((int(p[j]), i, int(fuera[j])))
        if not cand:
            return S, None, paso
        pesos = np.array([np.exp(-0.9 * (c[0] - phi)) for c in cand])
        k = rng.choice(len(cand), p=pesos / pesos.sum())
        S[cand[k][1]] = cand[k][2]
    return S, None, max_pasos


def main():
    host = sys.argv[1]
    arch = sys.argv[2] if len(sys.argv) > 2 else f"pr_S_{host}.json"
    m = 256
    A = gnp(m, 82) if host == "gnp" else leer("j3_m256_d11.txt")
    S0 = json.load(open(arch))["S"]
    t0 = time.time()
    S, r, pasos = descenso(A, S0)
    if r is not None:
        degs = [sum(int(A[u, v]) for v in S if v != u) for u in S]
        assert len(set(degs)) == 1 and degs[0] == r
        nsw = len(set(S) - set(S0))
        print(f"{host}: ★★ REGULAR EXACTO — |S| = {len(S)}, {r}-regular inducido, "
              f"{pasos} pasos, {nsw} vertices cambiados, verificado a mano "
              f"({time.time()-t0:.0f}s)")
        json.dump({"S": sorted(S), "r": r, "pasos": pasos},
                  open(f"pr_regular_{host}.json", "w"))
    else:
        degs = A[np.ix_(S, S)].sum(1)
        print(f"{host}: atascado en phi = {phi_de(degs)[0]} tras {pasos} pasos "
              f"(spread {int(degs.max()-degs.min())}) ({time.time()-t0:.0f}s)")


if __name__ == "__main__":
    main()
