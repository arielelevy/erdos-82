"""Verificacion independiente del corolario del cruce.

El auditor loss-budget afirma (veredicto WRONG sobre el encuadre del programa):

  (1) M_q(G) >= F(G) para TODO q, porque el mayor subgrafo inducido regular tiene todos
      los grados iguales, luego congruentes mod q. Trivial pero decisivo.
  (2) Luego M_q <= q fuerza q >= F, o sea q* >= F(G) SIEMPRE.
  (3) Con el criterio terminal F >= M_{q*} se obtiene M_{q*} = F(G) EXACTAMENTE:
      el corolario del cruce es una IDENTIDAD sin holgura, no una cota inferior util.
  (4) El "cruce afilado" F >= min(q, M_q) es FALSO (tendria contraejemplos a n=14,16).

Este script no comparte codigo con el del auditor. Implementa F, M_q y q* por fuerza
bruta directa sobre subconjuntos y chequea las cuatro afirmaciones.

Salida en resultados_funsearch/verify_crossover_identity.json.
"""
import argparse
import itertools
import json
import os
import random
import time

OUT = "resultados_funsearch/verify_crossover_identity.json"


def bits(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def F_exact(adj, n):
    """Mayor subgrafo inducido REGULAR (todos los grados iguales sobre Z)."""
    best = 0
    for s in range(1, 1 << n):
        if s.bit_count() <= best:
            continue
        deg = -1
        ok = True
        for v in bits(s):
            d = (adj[v] & s).bit_count()
            if deg < 0:
                deg = d
            elif d != deg:
                ok = False
                break
        if ok:
            best = s.bit_count()
    return best


def Mq_exact(adj, n, q):
    """Mayor subgrafo inducido con todos los grados congruentes entre si mod q."""
    best = 0
    for s in range(1, 1 << n):
        if s.bit_count() <= best:
            continue
        res = -1
        ok = True
        for v in bits(s):
            r = (adj[v] & s).bit_count() % q
            if res < 0:
                res = r
            elif r != res:
                ok = False
                break
        if ok:
            best = s.bit_count()
    return best


def analyse(adj, n, qmax):
    F = F_exact(adj, n)
    M = {q: Mq_exact(adj, n, q) for q in range(2, qmax + 1)}
    fallas = []
    # (1) M_q >= F para todo q
    for q, m in M.items():
        if m < F:
            fallas.append(("M_q<F", q, m, F))
    # (2)(3) q* y la identidad
    qstar = None
    for q in range(2, qmax + 1):
        if M[q] <= q:
            qstar = q
            break
    if qstar is not None:
        if qstar < F:
            fallas.append(("qstar<F", qstar, F, None))
        if M[qstar] != F:
            fallas.append(("M_qstar!=F", qstar, M[qstar], F))
    # (4) cruce afilado F >= min(q, M_q)
    sharp = []
    for q, m in M.items():
        if F < min(q, m):
            sharp.append({"q": q, "M_q": m, "F": F, "min": min(q, m)})
    return {"F": F, "q_estrella": qstar, "M": M, "fallas": fallas,
            "violaciones_cruce_afilado": sharp}


def graphs_exhaustive(n):
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        adj = [0] * n
        for k, (i, j) in enumerate(pairs):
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


def two_class_graph(n, d1, d2, rng, tries=400):
    """Host quasi-aleatorio con dos clases de grado, la forma de los contraejemplos."""
    half = n // 2
    seq = [d1] * half + [d2] * (n - half)
    for _ in range(tries):
        stubs = []
        for v, d in enumerate(seq):
            stubs.extend([v] * d)
        if len(stubs) % 2:
            continue
        rng.shuffle(stubs)
        adj = [0] * n
        ok = True
        for i in range(0, len(stubs), 2):
            a, b = stubs[i], stubs[i + 1]
            if a == b or (adj[a] >> b & 1):
                ok = False
                break
            adj[a] |= 1 << b
            adj[b] |= 1 << a
        if ok:
            return adj
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exh-n", type=int, default=6)
    ap.add_argument("--rand-n", type=int, nargs="+", default=[8, 10, 12, 14])
    ap.add_argument("--rand-reps", type=int, default=60)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rng = random.Random(args.seed)
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    t0 = time.time()
    resumen = {"fallas_totales": [], "cruce_afilado_violaciones": [],
               "grafos_testeados": 0}

    def save():
        with open(args.out, "w", encoding="utf-8") as fh:
            json.dump({"parametros": vars(args),
                       "segundos": round(time.time() - t0, 1),
                       "resumen": resumen}, fh, indent=1)

    print(f"=== exhaustivo n<={args.exh_n} ===")
    for n in range(3, args.exh_n + 1):
        cnt = 0
        for adj in graphs_exhaustive(n):
            r = analyse(adj, n, 2 * n)
            cnt += 1
            resumen["grafos_testeados"] += 1
            if r["fallas"]:
                resumen["fallas_totales"].append({"n": n, "adj": adj, **r})
            if r["violaciones_cruce_afilado"]:
                resumen["cruce_afilado_violaciones"].append(
                    {"n": n, "adj": adj, "F": r["F"], "q_estrella": r["q_estrella"],
                     "casos": r["violaciones_cruce_afilado"][:4]})
        print(f"  n={n}: {cnt} grafos etiquetados, fallas acumuladas="
              f"{len(resumen['fallas_totales'])}, "
              f"violaciones cruce afilado={len(resumen['cruce_afilado_violaciones'])}")
        save()

    print(f"\n=== aleatorios ===")
    for n in args.rand_n:
        for p in (0.2, 0.5, 0.8):
            for _ in range(args.rand_reps):
                adj = random_graph(n, p, rng)
                r = analyse(adj, n, 2 * n)
                resumen["grafos_testeados"] += 1
                if r["fallas"]:
                    resumen["fallas_totales"].append({"n": n, "adj": adj, **r})
                if r["violaciones_cruce_afilado"]:
                    resumen["cruce_afilado_violaciones"].append(
                        {"n": n, "p": p, "adj": adj, "F": r["F"],
                         "q_estrella": r["q_estrella"],
                         "casos": r["violaciones_cruce_afilado"][:4]})
        print(f"  n={n}: fallas={len(resumen['fallas_totales'])}, "
              f"violaciones cruce afilado={len(resumen['cruce_afilado_violaciones'])}")
        save()

    print("\n=== hosts de dos clases de grado (la forma de los contraejemplos) ===")
    for n, d1, d2 in ((14, 1, 8), (14, 4, 12), (16, 4, 13), (14, 2, 9), (16, 3, 11)):
        for _ in range(30):
            adj = two_class_graph(n, d1, d2, rng)
            if adj is None:
                continue
            r = analyse(adj, n, 2 * n)
            resumen["grafos_testeados"] += 1
            if r["fallas"]:
                resumen["fallas_totales"].append({"n": n, "adj": adj, **r})
            if r["violaciones_cruce_afilado"]:
                resumen["cruce_afilado_violaciones"].append(
                    {"n": n, "grados": [d1, d2], "adj": adj, "F": r["F"],
                     "q_estrella": r["q_estrella"],
                     "casos": r["violaciones_cruce_afilado"][:4]})
        print(f"  n={n} grados ({d1},{d2}): fallas={len(resumen['fallas_totales'])}, "
              f"violaciones={len(resumen['cruce_afilado_violaciones'])}")
        save()

    print(f"\ngrafos testeados: {resumen['grafos_testeados']}")
    print(f"FALLAS de (1)(2)(3) [M_q>=F, q*>=F, M_q*=F]: "
          f"{len(resumen['fallas_totales'])}")
    print(f"VIOLACIONES del cruce afilado F>=min(q,M_q): "
          f"{len(resumen['cruce_afilado_violaciones'])}")
    if resumen["cruce_afilado_violaciones"]:
        v = resumen["cruce_afilado_violaciones"][0]
        print(f"  primer contraejemplo: n={v['n']} F={v['F']} "
              f"q*={v['q_estrella']} casos={v['casos']}")
    save()
    print(f"\nguardado en {args.out}  ({round(time.time() - t0, 1)} s)")


if __name__ == "__main__":
    main()
