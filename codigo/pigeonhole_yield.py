"""Rendimiento del motor de pigeonhole sobre clases de grado exacto.

POR QUE ESTE Y NO OTRO. Toda reformulacion exacta de F es equivalente a F, asi que medir
su optimo nunca puede falsar nada (el conteo adversarial de la ventana W_q resulto
circular: da cero exactamente cuando F = max(omega,alpha), que es el caso duro de #82).
Lo unico falsable es un MECANISMO CONCRETO CON GARANTIA, que puede rendir menos de lo que
promete.

EL MECANISMO. Criterio de dispersion (mas fuerte que |U| <= q, misma prueba): si U es
q-modular y spread(U) = max deg - min deg < q, entonces G[U] es regular. Si U es
q-modular con dispersion s, los grados distintos difieren en multiplos de q, luego hay
a lo sumo s/q + 1 valores distintos y por pigeonhole alguna clase de grado EXACTO cumple

    |D| >= |U| / (s/q + 1)                                    [garantia dura]

Los tres contraejemplos verificados al cruce afilado tienen spread(V) = q exactamente
(7 con grados {1,8}; 8 con {4,12}; 9 con {4,13}), que es el minimo posible: M_q = n con
F < n fuerza spread >= q. O sea fallan el criterio de dispersion por exactamente 1, y la
clase de grado mas grande cubre al menos la mitad de V.

LO FALSABLE. G[D] no es regular en general: al borrar los vertices de U fuera de D, los
grados dentro de D cambian.
Este script mide cuanto sobrevive:
  - |D| contra la cota de pigeonhole
  - F(G[D]) contra |D|              (perdida de un paso)
  - el procedimiento ITERADO a punto fijo, contra F(G) y contra max(omega,alpha)

FALSADOR: si el procedimiento iterado colapsa a O(max(omega,alpha)) en grafos donde F es
genuinamente grande, el motor de pigeonhole no sirve. Eso es una propiedad del mecanismo,
no del valor de F, y por eso no es circular.

Salida incremental en resultados_funsearch/pigeonhole_yield.json.
"""
import argparse
import json
import os
import random
import time

OUT = "resultados_funsearch/pigeonhole_yield.json"


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def degs_in(adj, S):
    return {v: (adj[v] & S).bit_count() for v in bits(S)}


def is_qmod(adj, S, q):
    d = degs_in(adj, S)
    return len({x % q for x in d.values()}) <= 1


def spread(adj, S):
    d = list(degs_in(adj, S).values())
    return (max(d) - min(d)) if d else -1


def F_exact(adj, S):
    """Mayor subconjunto de S que induce un grafo regular."""
    vs = list(bits(S))
    k = len(vs)
    best = 0
    for m in range(1, 1 << k):
        sub = 0
        for i in bits(m):
            sub |= 1 << vs[i]
        if sub.bit_count() <= best:
            continue
        d = degs_in(adj, sub)
        if len(set(d.values())) == 1:
            best = sub.bit_count()
    return best


def max_qmod(adj, S, q):
    """Mayor subconjunto q-modular de S, por fuerza bruta."""
    vs = list(bits(S))
    k = len(vs)
    best, bestset = 0, 0
    for m in range(1, 1 << k):
        sub = 0
        for i in bits(m):
            sub |= 1 << vs[i]
        if sub.bit_count() <= best:
            continue
        if is_qmod(adj, sub, q):
            best, bestset = sub.bit_count(), sub
    return best, bestset


def omega_alpha(adj, n):
    full = (1 << n) - 1
    comp = [full ^ adj[v] ^ (1 << v) for v in range(n)]

    def mc(a):
        best = 0
        for s in range(1, 1 << n):
            if s.bit_count() <= best:
                continue
            if all((a[v] & s) == (s ^ (1 << v)) for v in bits(s)):
                best = s.bit_count()
        return best
    return mc(adj), mc(comp)


def pigeonhole_step(adj, U, q):
    """Toma la clase de grado exacto mas grande de G[U]. Devuelve (D, info)."""
    d = degs_in(adj, U)
    clases = {}
    for v, dv in d.items():
        clases.setdefault(dv, []).append(v)
    grado, miembros = max(clases.items(), key=lambda kv: len(kv[1]))
    D = 0
    for v in miembros:
        D |= 1 << v
    s = spread(adj, U)
    cota = U.bit_count() / (s // q + 1) if s >= 0 else 0
    return D, {"|U|": U.bit_count(), "spread": s, "clases_de_grado": len(clases),
               "grado_elegido": grado, "|D|": D.bit_count(),
               "cota_pigeonhole": round(cota, 2),
               "cumple_cota": D.bit_count() >= cota - 1e-9}


def iterar(adj, U, q, max_pasos=12):
    """Procedimiento iterado: pigeonhole sobre clases de grado exacto.

    OJO: al podar U a D el conjunto deja de ser q-modular en general, asi que el criterio
    de dispersion NO se puede volver a aplicar sin verificar q-modularidad. La unica
    salida valida es que todos los grados sean iguales.
    """
    traza = []
    cur = U
    for _ in range(max_pasos):
        d = degs_in(adj, cur)
        if not d:
            break
        if len(set(d.values())) == 1:
            traza.append({"paso": "regular", "|U|": cur.bit_count()})
            return cur, traza
        s = spread(adj, cur)
        qmod = is_qmod(adj, cur, q)
        if s < q and qmod:
            # inalcanzable en la practica (q-modular + spread<q ya implica grados iguales),
            # se deja como red de seguridad explicita
            traza.append({"paso": "spread<q y q-modular => regular",
                          "|U|": cur.bit_count()})
            return cur, traza
        D, info = pigeonhole_step(adj, cur, q)
        info["sigue_q_modular"] = qmod
        traza.append(info)
        if D == cur or D == 0:
            break
        cur = D
    return cur, traza


CONTRAEJEMPLOS = [
    ("contraej A n=14 (1^4,8^10)", 14,
     [512, 4096, 8192, 2048, 8160, 12240, 14256, 15216, 15600, 11505, 15216, 6072,
      11730, 6116]),
    ("contraej B n=14 (4^12,12^2)", 14,
     [4110, 10753, 12321, 12305, 13320, 12356, 13344, 13056, 14464, 12418, 12368,
      12546, 12285, 8190]),
    ("contraej C n=16 (4^12,13^4)", 16,
     [28674, 28673, 45064, 45060, 53280, 53264, 57472, 57408, 61440, 61440, 61440,
      61440, 61247, 57295, 49139, 32764]),
]


def random_graph(n, p, rng):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def paley(q):
    sq = {(x * x) % q for x in range(1, q)}
    adj = [0] * q
    for i in range(q):
        for j in range(i + 1, q):
            if (i - j) % q in sq:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def run(name, adj, n, qs, results, save):
    full = (1 << n) - 1
    F = F_exact(adj, full)
    om, al = omega_alpha(adj, n)
    piso = max(om, al)
    rec = {"grafo": name, "n": n, "F": F, "omega": om, "alpha": al, "piso": piso,
           "por_q": {}}
    print(f"\n### {name}  n={n}  F={F}  omega={om} alpha={al} piso={piso}")
    print("   q   M_q  spread  clases  |D|   cota_ph  cumple  F(G[D])  iterado  vs_piso")
    for q in qs:
        Mq, U = max_qmod(adj, full, q)
        if U == 0:
            continue
        s = spread(adj, U)
        D, info = pigeonhole_step(adj, U, q)
        FD = F_exact(adj, D)
        fin, traza = iterar(adj, U, q)
        it = fin.bit_count()
        # el resultado iterado es regular?
        dd = degs_in(adj, fin)
        es_reg = len(set(dd.values())) == 1 if dd else False
        rec["por_q"][q] = {
            "M_q": Mq, "spread_U": s, "clases_de_grado": info["clases_de_grado"],
            "|D|": info["|D|"], "cota_pigeonhole": info["cota_pigeonhole"],
            "cumple_cota": info["cumple_cota"], "F_de_D": FD,
            "iterado": it, "iterado_es_regular": es_reg,
            "iterado_menos_piso": it - piso if es_reg else None,
            "rendimiento_vs_F": round(it / F, 3) if F and es_reg else None,
            "traza": traza,
        }
        print(f"  {q:2d} {Mq:5d} {s:7d} {info['clases_de_grado']:7d}"
              f" {info['|D|']:4d} {info['cota_pigeonhole']:9.2f}"
              f"  {str(info['cumple_cota']):6s} {FD:8d} {it:8d}"
              f"  {(it - piso) if es_reg else '-':>7}")
    results.append(rec)
    save()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ns", type=int, nargs="+", default=[14, 16])
    ap.add_argument("--qs", type=int, nargs="+", default=[4, 5, 6, 7, 8, 9])
    ap.add_argument("--reps", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    results = []
    t0 = time.time()

    def save():
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args),
                       "segundos": round(time.time() - t0, 1),
                       "resultados": results}, fh, indent=1)

    print("=== contraejemplos (spread(V) = q exactamente, el caso apretado) ===")
    for name, n, adj in CONTRAEJEMPLOS:
        run(name, adj, n, [q for q in args.qs if q <= n], results, save)

    print("\n=== Paley ===")
    for q in (13, 17):
        run(f"Paley {q}", paley(q), q, [qq for qq in args.qs if qq <= q],
            results, save)

    print("\n=== aleatorios ===")
    for n in args.ns:
        for p_label, p in (("p=1/2", 0.5), ("p=1/5", 0.2)):
            for rep in range(args.reps):
                run(f"aleatorio {p_label} n={n} #{rep}", random_graph(n, p, rng), n,
                    [q for q in args.qs if q <= n], results, save)

    save()
    print(f"\nguardado en {args.out}  ({round(time.time() - t0, 1)} s)")


if __name__ == "__main__":
    main()
