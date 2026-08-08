"""Umbral de movimientos locales (RAM_umbral_swaps_2026-08-08, seccion 3), medido.

Un 1-swap para S es un par (u en S, v fuera) cuyas vecindades dentro de S\\{u} difieren en
EXACTAMENTE un vertice: al intercambiar, todos los grados quedan intactos salvo dos. Es el
movimiento que necesita cualquier argumento constructivo (greedy, absorcion, steering).

Prediccion (host con densidad q, vecindades tipo independientes):

    #1-swaps  ~  y*(m-y) * (y-1) * (1-rho) * rho^{y-2},     rho = q^2 + (1-q)^2

que con q = 1/2 es y(m-y)(y-1)2^{-(y-1)} ~ y^2 m^{1-c} para y = c*log2(m): umbral en c = 1.
Se mide contra c creciente en hosts duros y controles.

Uso:  python medir_swaps.py
"""
import json
import math
import random

MUESTRAS = 200


def rebuild(m, upper):
    adj = [0] * m
    k = 0
    for i in range(m):
        for j in range(i + 1, m):
            if upper[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def gnp_half(m, seed):
    rng = random.Random(seed)
    adj = [0] * m
    for i in range(m):
        for j in range(i + 1, m):
            if rng.random() < 0.5:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def contar_swaps(adj, m, S):
    """#pares (u en S, v fuera) con dist_Hamming(N(u), N(v)) sobre S\\{u} igual a 1."""
    maskS = 0
    for v in S:
        maskS |= 1 << v
    total = 0
    for u in S:
        resto = maskS & ~(1 << u)
        au = adj[u] & resto
        for v in range(m):
            if (maskS >> v) & 1:
                continue
            if ((adj[v] & resto) ^ au).bit_count() == 1:
                total += 1
    return total


def medir(nombre, adj, m, seed):
    rng = random.Random(seed)
    q = sum(adj[v].bit_count() for v in range(m)) / (m * (m - 1))
    rho = q * q + (1 - q) ** 2
    log2m = math.log2(m)
    filas = []
    for c in (0.5, 0.75, 1.0, 1.25, 1.5, 2.0):
        y = max(3, round(c * log2m))
        if y >= m - 2:
            continue
        obs = [contar_swaps(adj, m, rng.sample(range(m), y)) for _ in range(MUESTRAS)]
        media = sum(obs) / len(obs)
        pred = y * (m - y) * (y - 1) * (1 - rho) * rho ** (y - 2)
        filas.append({"grafo": nombre, "m": m, "q": round(q, 3), "c": c, "y": y,
                      "swaps_medios": round(media, 2),
                      "prediccion": round(pred, 2),
                      "obs_sobre_pred": round(media / pred, 3) if pred else None,
                      "frac_S_sin_swaps": round(sum(1 for o in obs if o == 0) / len(obs), 3)})
        print(filas[-1], flush=True)
    return filas


def main():
    d = "resultados_funsearch"
    res = []
    r = json.load(open(f"{d}/boot64_d29_s1.json", encoding="utf-8"))
    res += medir("boot64_d29_s1", rebuild(64, r["upper"]), 64, 1)
    cert = json.load(open(f"{d}/spread1_certified.json", encoding="utf-8"))
    for m in (32, 36):
        cand = sorted((rr for rr in cert if rr["m"] == m and "upper" in rr),
                      key=lambda rr: rr["F"])[0]
        res += medir(f"cert_m{m}_F{cand['F']}", rebuild(m, cand["upper"]), m, 1)
    for m in (64, 128):
        res += medir(f"gnp_m{m}", gnp_half(m, 101), m, 1)
    with open(f"{d}/medir_swaps.json", "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
