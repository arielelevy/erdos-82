"""Piloto del Lema B1 (plan I5, P3): medir las condicionales del conteo, exhaustivo.

El Caso B de T1 (T1_dicotomia_gemelos §3) propone la induccion sobre vertices:

    c_j = P( deg_S(v_j) = r | deg_S(v_1) = ... = deg_S(v_{j-1}) = r )

con v_1 < ... < v_y los elementos de S en orden fijo, y quiere c_j >= c/sqrt(y) uniforme.
Notar prod_j c_j = P(S es r-regular): las c_j son exactamente los factores del conteo.

Medicion EXHAUSTIVA (sin Monte Carlo, que muere en j >= 5): para cada S de tamano y,
computar el mayor j tal que los primeros j vertices tienen grado interno exactamente r,
y acumular N_j = #{S : E_j}. Entonces c_j = N_j / N_{j-1}, y el veredicto es la serie
c_j * sqrt(y): piso => B1 plausible; decaimiento con j => el condicionamiento dana y la
induccion esta mal planteada tal cual.

Paridad: y*r debe ser par (2e(S) = y*r); si es impar, N_y = 0 de entrada.

Uso:
  python medir_B1.py --m 20            # instancias de spread1_certified + control G(m,1/2)
  python medir_B1.py --m 24
"""
import argparse
import json
import math
import random
from itertools import combinations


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


def contar(adj, m, y, r):
    """N_j = #{S : |S|=y, los primeros j elementos (orden creciente) tienen deg_S = r}."""
    N = [0] * (y + 1)
    N[0] = 0
    total = 0
    for S in combinations(range(m), y):
        total += 1
        mask = 0
        for v in S:
            mask |= 1 << v
        j = 0
        for v in S:
            if (adj[v] & mask).bit_count() != r:
                break
            j += 1
        for t in range(1, j + 1):
            N[t] += 1
    N[0] = total
    return N


def reporte(nombre, adj, m, y):
    degs = [adj[v].bit_count() for v in range(m)]
    d_medio = sum(degs) / m
    r_centro = round(d_medio * (y - 1) / (m - 1))
    candidatos = sorted({r for r in (r_centro - 1, r_centro, r_centro + 1)
                         if 0 <= r < y and (y * r) % 2 == 0})
    filas = []
    for r in candidatos:
        N = contar(adj, m, y, r)
        if N[y] == 0 and N[max(1, y - 3)] == 0:
            continue
        c = [N[j] / N[j - 1] if N[j - 1] else float("nan") for j in range(1, y + 1)]
        cs = [round(x * math.sqrt(y), 3) for x in c]
        filas.append({"grafo": nombre, "m": m, "y": y, "r": r, "N_y": N[y],
                      "c_sqrt_y": cs})
        print(f"{nombre} m={m} y={y} r={r}  N_y={N[y]}")
        print(f"   c_j*sqrt(y): {cs}", flush=True)
    return filas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, required=True)
    ap.add_argument("--dir", default="resultados_funsearch")
    ap.add_argument("--y", type=int, default=None)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    m = args.m
    y = args.y or round(1.4 * m ** (2 / 3))
    out = args.out or f"{args.dir}/medir_B1_m{m}.json"

    res = []
    cert = json.load(open(f"{args.dir}/spread1_certified.json", encoding="utf-8"))
    cands = sorted((r for r in cert if r["m"] == m and r.get("certificado")
                    and "upper" in r), key=lambda r: r["F"])[:2]
    for i, rec in enumerate(cands):
        res += reporte(f"cert_m{m}_F{rec['F']}_{i}", rebuild(m, rec["upper"]), m, y)
    try:
        adv = json.load(open(f"{args.dir}/adversarial_spread1_m{m}_d{m // 2 - 2}.json",
                             encoding="utf-8"))
        res += reporte(f"adv_m{m}", rebuild(m, adv["upper"]), m, y)
    except FileNotFoundError:
        pass
    res += reporte(f"gnp_m{m}", gnp_half(m, 101), m, y)

    with open(out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
