"""Degeneracion de reticulo del vector de grados: medicion directa (plan I3, P2).

La reduccion de T1 (MAPA 4octies): el conteo de conjuntos regulares es el CLT local del
vector w = A*1_S en Z^m, y lo unico que puede romperlo es que w viva en un subreticulo
propio mas alla del de paridad (que es cuadratico y esta demostrado). Las degeneraciones
LINEALES mod q son exactamente los vectores c con c^T A = 0 (mod q): para todo S,
<c, w> = 0 (mod q). Como A es simetrica, nucleo izquierdo = nucleo.

Medimos, por grafo:
  * corank de A mod q, q in {2,3,5,7}  (corank 0 => ninguna degeneracion lineal mod q);
  * soporte minimo entre los vectores de una base del nucleo (una degeneracion RALA es
    la peligrosa: toca pocos vertices y sobrevive al restringir a S);
  * factores invariantes != 1 de la SNF entera de A (degeneraciones sobre Z, todas las q
    de un saque).

Instancias: minimizadores certificados de spread 1 (los duros), minimizadores
ADVERSARIALES (los mas duros que tenemos), los hosts densos de m=64, y controles
G(m,1/2) con moneda por par.

Uso:  python latice_degeneracion.py [--out resultados_funsearch/latice_degeneracion.json]
"""
import argparse
import json
import random

PRIMES = (2, 3, 5, 7)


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


def matrix(adj, m):
    return [[(adj[i] >> j) & 1 for j in range(m)] for i in range(m)]


def kernel_mod_q(A, m, q):
    """Base del nucleo de A mod q (q primo). Devuelve (corank, soportes de la base)."""
    M = [row[:] for row in A]
    piv_col_de_fila = []
    fila = 0
    for col in range(m):
        piv = next((r for r in range(fila, m) if M[r][col] % q), None)
        if piv is None:
            continue
        M[fila], M[piv] = M[piv], M[fila]
        inv = pow(M[fila][col], -1, q)
        M[fila] = [(x * inv) % q for x in M[fila]]
        for r in range(m):
            if r != fila and M[r][col] % q:
                f = M[r][col]
                M[r] = [(a - f * b) % q for a, b in zip(M[r], M[fila])]
        piv_col_de_fila.append(col)
        fila += 1
        if fila == m:
            break
    libres = [c for c in range(m) if c not in piv_col_de_fila]
    soportes = []
    for cl in libres:
        v = [0] * m
        v[cl] = 1
        for r, cp in enumerate(piv_col_de_fila):
            v[cp] = (-M[r][cl]) % q
        soportes.append(sum(1 for x in v if x))
    return len(libres), sorted(soportes)


def snf_factores(A, m):
    """Factores invariantes != 1 de la SNF entera (algoritmo clasico, enteros de Python)."""
    M = [row[:] for row in A]

    def buscar_pivote(t):
        mejor = None
        for i in range(t, m):
            for j in range(t, m):
                if M[i][j] and (mejor is None or abs(M[i][j]) < abs(M[mejor[0]][mejor[1]])):
                    mejor = (i, j)
        return mejor

    factores = []
    for t in range(m):
        pos = buscar_pivote(t)
        if pos is None:
            break
        while True:
            i0, j0 = pos
            M[t], M[i0] = M[i0], M[t]
            for r in range(m):
                M[r][t], M[r][j0] = M[r][j0], M[r][t]
            p = M[t][t]
            listo = True
            for r in range(t + 1, m):
                if M[r][t] % p:
                    c = M[r][t] // p
                    M[r] = [a - c * b for a, b in zip(M[r], M[t])]
                    listo = False
                elif M[r][t]:
                    c = M[r][t] // p
                    M[r] = [a - c * b for a, b in zip(M[r], M[t])]
            for ccol in range(t + 1, m):
                if M[t][ccol] % p:
                    c = M[t][ccol] // p
                    for r in range(m):
                        M[r][ccol] -= c * M[r][t]
                    listo = False
                elif M[t][ccol]:
                    c = M[t][ccol] // p
                    for r in range(m):
                        M[r][ccol] -= c * M[r][t]
            if listo:
                resto_ok = all(M[r][cc] % p == 0 for r in range(t + 1, m)
                               for cc in range(t + 1, m))
                if resto_ok:
                    break
                rr, cc = next((r, c) for r in range(t + 1, m) for c in range(t + 1, m)
                              if M[r][c] % p)
                M[t] = [a + b for a, b in zip(M[t], M[rr])]
            pos = buscar_pivote(t)
        factores.append(abs(M[t][t]))
    return [f for f in factores if f != 1]


def medir(nombre, adj, m):
    A = matrix(adj, m)
    rec = {"grafo": nombre, "m": m}
    for q in PRIMES:
        corank, sops = kernel_mod_q(A, m, q)
        rec[f"corank_mod{q}"] = corank
        rec[f"sop_min_mod{q}"] = sops[0] if sops else None
    if m <= 40:
        rec["snf_no1"] = snf_factores(A, m)
    degs = sorted(adj[v].bit_count() for v in range(m))
    rec["spread"] = degs[-1] - degs[0]
    print(rec, flush=True)
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="resultados_funsearch")
    ap.add_argument("--out", default="resultados_funsearch/latice_degeneracion.json")
    args = ap.parse_args()
    res = []

    cert = json.load(open(f"{args.dir}/spread1_certified.json", encoding="utf-8"))
    for m in (20, 24, 28, 32, 36):
        cands = sorted((r for r in cert if r["m"] == m and r.get("certificado")
                        and "upper" in r), key=lambda r: r["F"])[:2]
        for i, r in enumerate(cands):
            res.append(medir(f"cert_m{m}_F{r['F']}_{i}", rebuild(m, r["upper"]), m))

    for f, m in (("adversarial_spread1_m24_d10", 24), ("adversarial_spread1_m28_d12", 28),
                 ("adversarial_spread1_m32_d14", 32)):
        try:
            r = json.load(open(f"{args.dir}/{f}.json", encoding="utf-8"))
            res.append(medir(f"adv_m{m}", rebuild(m, r["upper"]), m))
        except FileNotFoundError:
            pass

    for f in ("boot64_d29_s1", "boot64_d30_s1"):
        r = json.load(open(f"{args.dir}/{f}.json", encoding="utf-8"))
        res.append(medir(f, rebuild(r["m"], r["upper"]), r["m"]))

    for m in (20, 32, 64):
        for s in (1, 2):
            res.append(medir(f"gnp_m{m}_s{s}", gnp_half(m, 100 + s), m))

    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1)

    print("\n=== resumen ===")
    malos = [r for r in res if any(r[f"corank_mod{q}"] > 0 for q in PRIMES)]
    print(f"{len(res)} grafos; con corank > 0 en algun q: {len(malos)}")
    for r in malos:
        print("  ", r["grafo"], {q: r[f"corank_mod{q}"] for q in PRIMES
                                 if r[f"corank_mod{q}"]})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
