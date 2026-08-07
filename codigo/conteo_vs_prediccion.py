"""Transfiere el conteo de grafos aleatorios a grafos DETERMINISTAS? (dicotomia D1/D2)

Es la pieza abierta del paper (§5.2): la cota inferior por segundo momento usa la
independencia de las aristas. Para un grafo FIJO uno puede usar la aleatoriedad del
SUBCONJUNTO, y entonces cada deg_S(v) obedece un CLT local; lo que falta es el enunciado
CONJUNTO, que falla si las filas de A son aritmeticamente degeneradas (RLCD chico).

Este script mide la dicotomia: cuenta EXACTAMENTE (enumeracion exhaustiva)

    N_y(G) = #{S : |S| = y, G[S] regular}

y lo compara con la prediccion generica del primer momento

    log N_y ~ y*log(m/y) + y - (y/2)*log(y)        [entropia - CLT local]

sobre familias con distinta estructura aritmetica:
  * G(m,1/2)            generico
  * adversarial          (el peor grafo que fabrico el recocido)
  * union de cliques     estructurado
  * grados todos pares   degeneracion aritmetica (mod 2)
  * Paley                fuertemente regular / vertice-transitivo

Si los genericos siguen la prediccion y los degenerados se apartan, la dicotomia es real
y medible, y el programa (D1)/(D2) tiene su primer dato.

Uso: python conteo_vs_prediccion.py --m 20 --ys 4,5,6,7,8
"""
import argparse
import itertools
import json
import math
import os
import random

from half_degree_set import g_np, save
from refute_half import rebuild


def cuenta_regulares(adj, m, y):
    """#{S : |S| = y, G[S] regular} por enumeracion exhaustiva."""
    n = 0
    for comb in itertools.combinations(range(m), y):
        mask = 0
        for v in comb:
            mask |= 1 << v
        d0 = (adj[comb[0]] & mask).bit_count()
        ok = True
        for v in comb[1:]:
            if (adj[v] & mask).bit_count() != d0:
                ok = False
                break
        if ok:
            n += 1
    return n


def prediccion(m, y):
    """log del primer momento generico: C(m,y) * P(todos los grados iguales)."""
    if y < 2:
        return 0.0
    logC = (math.lgamma(m + 1) - math.lgamma(y + 1) - math.lgamma(m - y + 1))
    # P(todos iguales) ~ prod de CLT local: (1/sqrt(2 pi sigma^2))^{y-1} con sigma^2 ~ y/4
    sigma2 = max(y / 4.0, 0.25)
    logP = -(y - 1) / 2.0 * math.log(2 * math.pi * sigma2)
    return logC + logP


def cliques(m):
    adj = [0] * m
    v, k = 0, 2
    while v + k <= m:
        for i in range(v, v + k):
            for j in range(i + 1, v + k):
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        v += k
        k += 1
    return adj


def paley(q):
    """Grafo de Paley de orden q (q primo = 1 mod 4): i~j si i-j es residuo cuadratico."""
    qr = {(i * i) % q for i in range(1, q)}
    adj = [0] * q
    for i in range(q):
        for j in range(i + 1, q):
            if (i - j) % q in qr:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def hacer_pares(adj, m):
    """Fuerza todos los grados pares quitando aristas de un apareamiento de impares."""
    adj = list(adj)
    impares = [v for v in range(m) if adj[v].bit_count() % 2]
    while len(impares) >= 2:
        a, b = impares[0], impares[1]
        if adj[a] >> b & 1:
            adj[a] &= ~(1 << b); adj[b] &= ~(1 << a)
        else:
            adj[a] |= 1 << b; adj[b] |= 1 << a
        impares = [v for v in range(m) if adj[v].bit_count() % 2]
    return adj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m", type=int, default=20)
    ap.add_argument("--ys", default="4,5,6,7,8")
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default="resultados_funsearch/conteo_vs_prediccion.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    prng = random.Random(args.seed)
    m = args.m
    fams = [("G(m,1/2)", g_np(m, 0.5, prng)),
            ("G(m,1/2) #2", g_np(m, 0.5, prng)),
            ("cliques", cliques(m)),
            ("grados pares", hacer_pares(g_np(m, 0.5, prng), m))]
    try:
        d = json.load(open(f"resultados_funsearch/adversarial_retencion_m{m}.json",
                           encoding="utf-8"))
        fams.append(("adversarial", rebuild(m, d["upper"])))
    except Exception:
        pass
    if m in (13, 17, 29):
        fams.append(("Paley", paley(m)))
    ys = [int(x) for x in args.ys.split(",")]
    res = []
    print(f"{'familia':14} " + " ".join(f"{('y=' + str(y)):>12}" for y in ys), flush=True)
    print(f"{'(pred. log N)':14} " +
          " ".join(f"{prediccion(m, y):12.1f}" for y in ys), flush=True)
    for nombre, adj in fams:
        fila, filalog = [], []
        for y in ys:
            N = cuenta_regulares(adj, m, y)
            fila.append(N)
            filalog.append(math.log(N) if N > 0 else float("-inf"))
            res.append({"familia": nombre, "m": m, "y": y, "N": N,
                        "log_N": None if N == 0 else round(math.log(N), 2),
                        "pred_log": round(prediccion(m, y), 2)})
        save(args.out, res)
        print(f"{nombre:14} " + " ".join(
            (f"{N:12}" if N else f"{'0':>12}") for N in fila), flush=True)
        print(f"{'  desvio':14} " + " ".join(
            (f"{(l - prediccion(m, y)):12.1f}" if l != float('-inf') else f"{'-inf':>12}")
            for l, y in zip(filalog, ys)), flush=True)
    print("\nlectura: desvio ~ 0 => el conteo generico transfiere (D1). Desvio muy "
          "negativo o -inf => degeneracion aritmetica (D2), que es donde entra la "
          "escalera modular.", flush=True)


if __name__ == "__main__":
    main()
