"""Paridad del conteo de conjuntos q-modulares: hay un invariante?

POR QUE PARIDAD. Las tres rutas que murieron por medicion hoy (densidad modular, Fourier
L1 sobre Z_4^V, lift de Gallai en el coset) fallaron todas por lo mismo: pedian que algo
fuera GRANDE o estuviera SESGADO. Fourier necesitaba equidistribucion y la suma L1 crece
como 1.41^n. Gallai necesitaba un ensemble y dim ker(A+D) = O(1). La densidad necesitaba
que M_q grande signifique algo y M_q >= F lo vuelve una identidad.

Un argumento de paridad no pide nada de eso. Impar implica no nulo, y no nulo es todo lo
que el criterio terminal necesita: un conjunto q-modular de tamano en la ventana
[omega(log n), q+3] ya da F >= ese tamano.

Y a diferencia de W_q o del criterio de dispersion, la paridad NO es una reformulacion
exacta de F, asi que medirla puede falsar de verdad (los dos experimentos anteriores
resultaron circulares justamente por eso).

QUE MIDE. Para cada grafo y cada q, por enumeracion exacta sobre los 2^n subconjuntos:
  N[q][m]      = cantidad de conjuntos q-modulares de tamano m           (y su paridad)
  N[q][m][r]   = idem separado por residuo comun r
  ventana[q]   = suma de N[q][m] sobre m en [q, q+3]                     (y su paridad)
  vent_sobre_piso[q] = idem restringido a m > max(omega, alpha)
  total[q]     = suma sobre todo m >= 1
Y busca invariantes que valgan en TODOS los grafos:
  I1: N[q][m] impar para algun m en la ventana
  I2: N[q][m] = C(n,m) mod 2
  I3: ventana[q] impar
  I4: total[q] impar
  I5: N[q][m] = N[q'][m] mod 2 para q != q'  (independencia de q en paridad)
  I6: paridad de N[q][m] independiente del grafo (solo funcion de n, m, q)

Salida en resultados_funsearch/parity_census.json.
"""
import argparse
import itertools
import json
import math
import os
import random
import time
from collections import defaultdict

OUT = "resultados_funsearch/parity_census.json"


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def censo(adj, n, qs):
    """N[q][m] y N[q][m][r] exactos, mas omega/alpha/F."""
    N = {q: defaultdict(int) for q in qs}
    Nr = {q: defaultdict(int) for q in qs}
    om = al = F = 0
    for s in range(1, 1 << n):
        m = s.bit_count()
        degs = [(adj[v] & s).bit_count() for v in bits(s)]
        if len(set(degs)) == 1:
            if m > F:
                F = m
            if degs[0] == m - 1 and m > om:
                om = m
            if degs[0] == 0 and m > al:
                al = m
        for q in qs:
            rs = {d % q for d in degs}
            if len(rs) == 1:
                N[q][m] += 1
                Nr[q][(m, rs.pop())] += 1
    return N, Nr, om, al, F


def graphs_exhaustive(n):
    pares = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pares)):
        adj = [0] * n
        for k, (i, j) in enumerate(pares):
            if mask >> k & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
        yield adj


def random_graph(n, p, rng):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


CONTRAEJEMPLOS = [
    ("contraej A n=14", 14,
     [512, 4096, 8192, 2048, 8160, 12240, 14256, 15216, 15600, 11505, 15216, 6072,
      11730, 6116]),
    ("contraej B n=14", 14,
     [4110, 10753, 12321, 12305, 13320, 12356, 13344, 13056, 14464, 12418, 12368,
      12546, 12285, 8190]),
    ("contraej C n=16", 16,
     [28674, 28673, 45064, 45060, 53280, 53264, 57472, 57408, 61440, 61440, 61440,
      61440, 61247, 57295, 49139, 32764]),
]


class Invariantes:
    """Acumula contraejemplos para cada invariante candidato."""

    def __init__(self):
        self.fallas = defaultdict(list)
        self.chequeos = defaultdict(int)
        self.paridad_universal = {}   # (n,m,q) -> paridad vista, para I6

    def check(self, etiqueta, n, qs, N, om, al, F):
        piso = max(om, al)
        for q in qs:
            # I1: existe m en la ventana con N[q][m] impar
            self.chequeos["I1_impar_en_ventana"] += 1
            ventana_ms = [m for m in range(q, min(n, q + 3) + 1)]
            if not any(N[q][m] % 2 == 1 for m in ventana_ms):
                self.fallas["I1_impar_en_ventana"].append((etiqueta, q))

            # I2: N[q][m] = C(n,m) mod 2
            for m in ventana_ms:
                self.chequeos["I2_binomial"] += 1
                if N[q][m] % 2 != math.comb(n, m) % 2:
                    self.fallas["I2_binomial"].append((etiqueta, q, m,
                                                       N[q][m] % 2,
                                                       math.comb(n, m) % 2))

            # I3: suma de la ventana impar
            self.chequeos["I3_ventana_impar"] += 1
            if sum(N[q][m] for m in ventana_ms) % 2 == 0:
                self.fallas["I3_ventana_impar"].append((etiqueta, q))

            # I4: total impar
            self.chequeos["I4_total_impar"] += 1
            if sum(N[q].values()) % 2 == 0:
                self.fallas["I4_total_impar"].append((etiqueta, q))

            # I1b: existe m en la ventana Y sobre el piso con N impar
            self.chequeos["I1b_impar_sobre_piso"] += 1
            ms2 = [m for m in ventana_ms if m > piso]
            if ms2 and not any(N[q][m] % 2 == 1 for m in ms2):
                self.fallas["I1b_impar_sobre_piso"].append((etiqueta, q))

            # I6: la paridad de N[q][m] depende solo de (n,m,q)?
            for m in range(1, n + 1):
                clave = (n, m, q)
                par = N[q][m] % 2
                if clave in self.paridad_universal:
                    self.chequeos["I6_paridad_universal"] += 1
                    if self.paridad_universal[clave] != par:
                        self.fallas["I6_paridad_universal"].append((etiqueta, q, m))
                else:
                    self.paridad_universal[clave] = par

        # I5: paridad independiente de q
        for m in range(1, n + 1):
            pares = {N[q][m] % 2 for q in qs}
            self.chequeos["I5_indep_de_q"] += 1
            if len(pares) > 1:
                self.fallas["I5_indep_de_q"].append((etiqueta, m))

    def reporte(self):
        out = {}
        for k in sorted(self.chequeos):
            nf = len(self.fallas.get(k, []))
            out[k] = {"chequeos": self.chequeos[k], "fallas": nf,
                      "sobrevive": nf == 0,
                      "ejemplos": self.fallas.get(k, [])[:5]}
        return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exh-n", type=int, default=7,
                   help="orden maximo para el barrido exhaustivo de grafos etiquetados")
    ap.add_argument("--exh-cap", type=int, default=200000,
                   help="tope de grafos por n en el exhaustivo")
    ap.add_argument("--rand-n", type=int, nargs="+", default=[8, 9, 10, 11, 12])
    ap.add_argument("--rand-reps", type=int, default=40)
    ap.add_argument("--qs", type=int, nargs="+", default=[3, 4, 5, 6, 7])
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    inv = Invariantes()
    tablas = []
    t0 = time.time()

    def save():
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args),
                       "segundos": round(time.time() - t0, 1),
                       "invariantes": inv.reporte(),
                       "tablas_ejemplo": tablas}, fh, indent=1)

    print("=== exhaustivo sobre grafos etiquetados ===")
    for n in range(3, args.exh_n + 1):
        qs = [q for q in args.qs if q <= n]
        if not qs:
            continue
        cnt = 0
        for adj in graphs_exhaustive(n):
            if cnt >= args.exh_cap:
                break
            N, Nr, om, al, F = censo(adj, n, qs)
            inv.check(f"exh n={n} #{cnt}", n, qs, N, om, al, F)
            cnt += 1
        print(f"  n={n}: {cnt} grafos")
        save()

    print("\n=== aleatorios ===")
    for n in args.rand_n:
        qs = [q for q in args.qs if q <= n]
        for p in (0.2, 0.5, 0.8):
            for rep in range(args.rand_reps):
                adj = random_graph(n, p, rng)
                N, Nr, om, al, F = censo(adj, n, qs)
                inv.check(f"rand n={n} p={p} #{rep}", n, qs, N, om, al, F)
        print(f"  n={n}: {3*args.rand_reps} grafos")
        save()

    print("\n=== contraejemplos verificados ===")
    for name, n, adj in CONTRAEJEMPLOS:
        qs = [q for q in args.qs if q <= n]
        N, Nr, om, al, F = censo(adj, n, qs)
        inv.check(name, n, qs, N, om, al, F)
        piso = max(om, al)
        t = {"grafo": name, "n": n, "F": F, "omega": om, "alpha": al, "piso": piso,
             "tabla": {}}
        print(f"\n  {name}  F={F} piso={piso}")
        print("     q " + " ".join(f"m={m:2d}" for m in range(1, min(n, 12) + 1)))
        for q in qs:
            fila = [N[q][m] % 2 for m in range(1, min(n, 12) + 1)]
            t["tabla"][q] = {"paridades": fila,
                             "conteos": [N[q][m] for m in range(1, min(n, 12) + 1)]}
            print(f"    {q:2d} " + " ".join(f"  {b:2d}" for b in fila))
        tablas.append(t)
        save()

    print("\n=== INVARIANTES ===")
    rep = inv.reporte()
    for k, v in rep.items():
        estado = "SOBREVIVE" if v["sobrevive"] else f"muere ({v['fallas']} fallas)"
        print(f"  {k:28s} chequeos={v['chequeos']:8d}  {estado}")
        if not v["sobrevive"]:
            print(f"      ej: {v['ejemplos'][:2]}")
    save()
    print(f"\nguardado en {args.out}  ({round(time.time() - t0, 1)} s)")


if __name__ == "__main__":
    main()
