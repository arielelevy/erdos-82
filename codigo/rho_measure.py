"""rho(n) = min F con la restriccion aritmetica / min F libre: lo unico que el cruce entrega.

Por que este cociente y no n/F. La auditoria de testigos (witness_audit.py) dio F = max(omega,
alpha) en 21 de 22 mejores testigos de C*: la cota inferior n/F que se venia midiendo es el piso
de Ramsey del grafo hallado, no una senal modular, y por eso salia plana en 2.9-3.6 sin decir
nada sobre el crecimiento.

La cuenta que corrige la lectura. C* <= n/F_mod donde F_mod es el minimo de F sobre la familia
con todos los grados en una clase residual mod q, q >= F/2. Escribiendo F_mod = rho * f(n),

    f >= c sqrt(n / C*) = c sqrt(n / (n / (rho f))) = c sqrt(rho f)   ==>   f >= c^2 rho.

O sea: la cota que el cruce entrega ES el costo rho de forzar que todos los huecos de grado sean
multiplos de un q >= F/2. Si la restriccion no cuesta nada (rho acotado), el cruce da f >= O(1)
y la ruta muere, sin importar la densidad modular. Si rho = omega(log n), #82 sale.

El cociente cancela el piso de Ramsey: los dos lados se minimizan con el MISMO annealer, el
mismo presupuesto y el mismo F exacto certificado, y los dos quedan pegados a su propio piso.

Direccion del solver. Minimizar F exige certificar F <= k; un timeout DESCARTA el candidato
(nunca se acepta). El rechazo barato usa la direccion facil: si ya existe un regular de tamano
>= cur, el candidato no mejora y no hace falta el valor exacto.

Uso (un proceso por configuracion, en paralelo):
  python rho_measure.py --n 40 --modo libre    --pasos 600 --reinicios 3
  python rho_measure.py --n 40 --modo modular  --q 16 --pasos 600 --reinicios 3
"""
import argparse
import json
import math
import os
import random
import time

import numpy as np

from exact_F_fast import certified_F, exists_regular_at_least, greedy_F


# ------------------------------------------------------------------ construcciones

def havel_hakimi(target, n, rng):
    rem = list(target)
    adj = [0] * n
    guard = 0
    while any(rem):
        guard += 1
        if guard > 4 * n:
            return None
        v = max(range(n), key=lambda u: (rem[u], rng.random()))
        d = rem[v]
        if d == 0:
            break
        rem[v] = 0
        cands = sorted((u for u in range(n) if u != v and rem[u] > 0),
                       key=lambda u: (-rem[u], rng.random()))
        if len(cands) < d:
            return None
        for u in cands[:d]:
            if adj[v] >> u & 1:
                return None
            adj[v] |= 1 << u
            adj[u] |= 1 << v
            rem[u] -= 1
    return adj if all(r == 0 for r in rem) else None


def random_graph(n, rng, p=0.5):
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def residue_graph(n, q, rng, tries=400, min_classes=2):
    """Grados todos congruentes mod q, al menos min_classes valores distintos.

    Con V entero q-modular vale M_q(G) = n por construccion, sin solver.
    """
    opts = [d for d in range(1, n) if d % q == 0] or None
    for base in list(rng.permutation(q)):
        opts = [d for d in range(1, n) if d % q == int(base) % q]
        if len(opts) < min_classes:
            continue
        for _ in range(tries):
            target = [int(rng.choice(opts)) for _ in range(n)]
            if len(set(target)) < min_classes:
                continue
            if sum(target) % 2:
                continue
            adj = havel_hakimi(target, n, rng)
            if adj is None:
                continue
            degs = [adj[v].bit_count() for v in range(n)]
            if len({d % q for d in degs}) != 1 or len(set(degs)) < min_classes:
                continue
            return adj
    return None


def near_regular_ok(adj, n, c, densa=False):
    """Delta <= c*delta, sin vertices aislados. densa=True exige ademas delta >= (n-1)/(2c)."""
    ds = [adj[v].bit_count() for v in range(n)]
    lo, hi = min(ds), max(ds)
    if lo < 1 or hi > c * lo:
        return False
    return (not densa) or lo >= (n - 1) / (2 * c)


def move_casi_regular(adj, n, pairs, rng, c=2.5, densa=False, intentos=300):
    """Toggle de pares que preserva Delta <= c*delta. Recorre la clase de AKS.

    Es la familia de la hipotesis (H_alpha): si el minimo de F sobre esta clase supera al
    minimo libre por un factor constante > 1 + O(1/c), iterar AKS da #82 (MAPA.md §4).
    """
    for _ in range(intentos):
        trial = list(adj)
        for _ in range(1 + int(rng.random() < 0.35)):
            i, j = pairs[int(rng.integers(len(pairs)))]
            trial[i] ^= 1 << j
            trial[j] ^= 1 << i
        if near_regular_ok(trial, n, c, densa):
            return trial
    return None


def random_near_regular(n, c, rng, densa=False, tries=600):
    """Arranque en la clase: secuencia casi regular realizada por Havel-Hakimi."""
    lo_min = max(2, int((n - 1) / (2 * c)) + 1)
    for _ in range(tries):
        d = int(rng.integers(lo_min, max(lo_min + 1, n - 2)))
        hi = min(n - 1, int(c * d))
        target = [int(rng.integers(d, hi + 1)) for _ in range(n)]
        if sum(target) % 2:
            target[0] += 1 if target[0] < hi else -1
        if sum(target) % 2 or min(target) < 1:
            continue
        adj = havel_hakimi(target, n, rng)
        if adj is not None and near_regular_ok(adj, n, c, densa):
            return adj
    return None


def repair_into_class(adj, n, c, rng, densa=False, max_pasos=4000):
    """Lleva un grafo cualquiera a la clase Delta <= c*delta agregando/quitando aristas.

    Sirve para SEMBRAR la busqueda restringida con el minimizador LIBRE reparado. Es el control
    del confundido central: si arrancando del optimo libre la clase igual no alcanza ese F, la
    ganancia no se puede atribuir a que el recocido restringido explore menos.

    Estrategia: subir el grado minimo conectando vertices de grado bajo entre si (o a los de
    grado bajo mas cercanos), y bajar el maximo borrando aristas entre vertices de grado alto.
    """
    adj = list(adj)
    for _ in range(max_pasos):
        if near_regular_ok(adj, n, c, densa):
            return adj
        ds = [adj[v].bit_count() for v in range(n)]
        lo, hi = min(ds), max(ds)
        objetivo_lo = max(1, int(math.ceil(hi / c)))
        if densa:
            objetivo_lo = max(objetivo_lo, int(math.ceil((n - 1) / (2 * c))))
        bajos = [v for v in range(n) if ds[v] < objetivo_lo]
        if bajos:
            # conectar dos vertices de grado bajo no adyacentes
            rng.shuffle(bajos) if hasattr(rng, "shuffle") else None
            hecho = False
            for u in bajos:
                for w in sorted(range(n), key=lambda x: ds[x]):
                    if w != u and not (adj[u] >> w & 1):
                        adj[u] |= 1 << w
                        adj[w] |= 1 << u
                        hecho = True
                        break
                if hecho:
                    break
            if hecho:
                continue
        # si no se puede subir el minimo, bajar el maximo
        altos = sorted(range(n), key=lambda x: -ds[x])
        hecho = False
        for u in altos:
            for w in altos:
                if w != u and (adj[u] >> w & 1) and ds[w] > objetivo_lo:
                    adj[u] ^= 1 << w
                    adj[w] ^= 1 << u
                    hecho = True
                    break
            if hecho:
                break
        if not hecho:
            return None
    return adj if near_regular_ok(adj, n, c, densa) else None


def cargar_semilla(path, n):
    """Lee el 'upper' del mejor testigo de un JSON de rho_measure y reconstruye el grafo."""
    d = json.load(open(path, encoding="utf-8"))
    m = d.get("mejor")
    if not m or d.get("n") != n:
        return None
    up = m["upper"]
    adj = [0] * n
    k = 0
    for i in range(n):
        for j in range(i + 1, n):
            if up[k]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            k += 1
    return adj


def move_libre(adj, n, pairs, rng):
    """Toggle de 1 o 2 pares: recorre TODOS los grafos, sin restriccion de grados."""
    trial = list(adj)
    for _ in range(1 + int(rng.random() < 0.35)):
        i, j = pairs[int(rng.integers(len(pairs)))]
        trial[i] ^= 1 << j
        trial[j] ^= 1 << i
    if any(trial[v] == 0 for v in range(n)):
        return None                      # un aislado regala F >= 1 trivial y ensucia
    return trial


def move_modular(adj, n, pairs, rng, intentos=400):
    """Doble intercambio: preserva TODOS los grados, luego mantiene M_q = n."""
    for _ in range(intentos):
        trial = list(adj)
        (a, b) = pairs[int(rng.integers(len(pairs)))]
        (c, e) = pairs[int(rng.integers(len(pairs)))]
        if len({a, b, c, e}) != 4:
            continue
        if not (trial[a] >> b & 1) or not (trial[c] >> e & 1):
            continue
        if (trial[a] >> c & 1) or (trial[b] >> e & 1):
            continue
        for x, y in ((a, b), (c, e)):
            trial[x] ^= 1 << y
            trial[y] ^= 1 << x
        for x, y in ((a, c), (b, e)):
            trial[x] |= 1 << y
            trial[y] |= 1 << x
        return trial
    return None


# ------------------------------------------------------------------ utilidades

def gcd_gaps(adj, n):
    """gcd de todos los huecos del conjunto de grados; None si el grafo es regular."""
    ds = sorted({adj[v].bit_count() for v in range(n)})
    if len(ds) == 1:
        return None
    g = 0
    for d in ds[1:]:
        g = math.gcd(g, d - ds[0])
    return g


def registro(adj, n, F, d, rep, modo, q, filtrados, descartes):
    g = gcd_gaps(adj, n)
    return {"reinicio": rep, "modo": modo, "n": n, "q": q, "F": F, "F_sobre_n": F / n,
            "grado_testigo": d, "gcd_huecos": g,
            "gcd_ge_F_medios": (g is not None and g >= F / 2),
            "clases_de_grado": len({adj[v].bit_count() for v in range(n)}),
            "secuencia_grados": sorted(adj[v].bit_count() for v in range(n)),
            "filtrados": filtrados, "descartes": descartes,
            "upper": [1 if adj[i] >> j & 1 else 0
                      for i in range(n) for j in range(i + 1, n)]}


def save(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=1)
    # os.replace falla con PermissionError en Windows si otro proceso tiene el archivo
    # abierto un instante (indexador, antivirus, una lectura de estado). Sin reintento eso
    # mata una corrida de horas por un lock de milisegundos.
    for intento in range(40):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:
            time.sleep(0.25 * (intento + 1))
    os.replace(tmp, path)


# ------------------------------------------------------------------ minimizacion

def minimize_F(n, modo, q, steps, restarts, seed, out, ilp_time, presupuesto,
               c=2.5, densa=False, semilla=None):
    rng = np.random.default_rng(seed)
    prng = random.Random(seed)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    hist, mejor = [], None
    t0 = time.time()
    print(f"n={n} modo={modo} q={q}: minimizar F con F exacto certificado por factibilidad",
          flush=True)
    for rep in range(restarts):
        if modo == "libre":
            adj = random_graph(n, rng, 0.5)
        elif modo == "casi_regular":
            adj = None
            if semilla and rep == 0:
                base = cargar_semilla(semilla, n)
                if base is not None:
                    adj = repair_into_class(base, n, c, prng, densa)
                    ds = [adj[v].bit_count() for v in range(n)] if adj else None
                    print(f"  reinicio 0: SEMBRADO desde {os.path.basename(semilla)}"
                          f" -> {'reparado, grados %d..%d' % (min(ds), max(ds)) if adj else 'no se pudo reparar'}",
                          flush=True)
            if adj is None:
                adj = random_near_regular(n, c, rng, densa)
            if adj is None:
                print(f"  reinicio {rep}: no se realizo secuencia casi regular c={c}", flush=True)
                continue
        else:
            adj = residue_graph(n, q, rng)
            if adj is None:
                print(f"  reinicio {rep}: no se realizo ninguna secuencia mod {q}", flush=True)
                continue
        F, cert, d = certified_F(adj, n, prng, ilp_time, presupuesto)
        if not cert:
            print(f"  reinicio {rep}: arranque sin certificar (F>={F}), se descarta", flush=True)
            continue
        cur, best_local, best_adj = F, F, list(adj)
        T0, Tend = max(1.5, 0.10 * n), 0.25
        ratio = (Tend / T0) ** (1.0 / max(1, steps))
        T = T0
        descartes = filtrados = 0
        print(f"  reinicio {rep}: arranque F={F} F/n={F / n:.3f}", flush=True)
        for st in range(steps):
            if modo == "libre":
                cand = move_libre(adj, n, pairs, rng)
            elif modo == "casi_regular":
                cand = move_casi_regular(adj, n, pairs, rng, c, densa)
            else:
                cand = move_modular(adj, n, pairs, rng)
            if cand is None:
                continue
            # rechazo barato en la direccion facil: si ya hay un regular >= cur no mejora
            hay = exists_regular_at_least(cand, n, cur, ilp_time, prng)
            if hay is True:
                filtrados += 1
                if rng.random() < math.exp(-1.0 / max(T, 1e-9)):
                    adj = cand                       # movida lateral, cur no cambia
                T *= ratio
                continue
            if hay is None:
                descartes += 1
                T *= ratio
                continue
            # hay is False: F(cand) < cur, certificado. Se calcula el valor exacto.
            val, cert, dd = certified_F(cand, n, prng, ilp_time, presupuesto)
            if not cert:
                descartes += 1
                T *= ratio
                continue
            adj, cur = cand, val
            if val < best_local:
                best_local, best_adj = val, list(adj)
                print(f"    paso {st}: F={val} F/n={val / n:.3f}"
                      f" [filtrados {filtrados} descartes {descartes}]", flush=True)
                # guardado incremental: estas corridas duran horas y la maquina puede suspender
                parcial = registro(best_adj, n, val, dd, rep, modo, q, filtrados, descartes)
                save(out, {"n": n, "modo": modo, "q": q, "pasos": steps,
                           "reinicios": restarts, "seed": seed, "en_curso": True,
                           "paso": st,
                           "mejor": (parcial if mejor is None or val < mejor["F"] else mejor),
                           "historial": hist, "segundos": round(time.time() - t0, 1)})
            T *= ratio
        F, cert, d = certified_F(best_adj, n, prng, ilp_time, None)
        assert cert and F == best_local, (F, cert, best_local)
        rec = registro(best_adj, n, F, d, rep, modo, q, filtrados, descartes)
        hist.append(rec)
        if mejor is None or rec["F"] < mejor["F"]:
            mejor = rec
        save(out, {"n": n, "modo": modo, "q": q, "pasos": steps, "reinicios": restarts,
                   "seed": seed, "mejor": mejor, "historial": hist,
                   "segundos": round(time.time() - t0, 1)})
        print(f"  reinicio {rep} cerrado: F={F} gcd={rec['gcd_huecos']}"
              f" gcd>=F/2={rec['gcd_ge_F_medios']}", flush=True)
    return mejor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--modo", choices=("libre", "modular", "casi_regular"), required=True)
    ap.add_argument("--c", type=float, default=2.5,
                    help="modo casi_regular: cota Delta <= c*delta (AKS pide c > 2.1)")
    ap.add_argument("--semilla", default=None,
                    help="JSON de rho_measure del que tomar el mejor grafo y repararlo dentro de "
                         "la clase; control del confundido de busqueda")
    ap.add_argument("--densa", action="store_true",
                    help="modo casi_regular: exigir ademas delta >= (n-1)/(2c)")
    ap.add_argument("--q", type=int, default=None, help="modulo diadico; modo modular")
    ap.add_argument("--pasos", type=int, default=600)
    ap.add_argument("--reinicios", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--ilp-time", type=float, default=15.0)
    ap.add_argument("--presupuesto", type=float, default=240.0,
                    help="segundos por evaluacion de F antes de declararla indecisa")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    q = args.q if args.modo == "modular" else 0
    if args.modo == "modular" and not q:
        q = 1 << max(1, int(round(math.log2(max(2, args.n / 3)))))
    suf = (f"_q{q}" if args.modo == "modular"
           else (f"_c{args.c}" + ("_densa" if args.densa else "")
                 if args.modo == "casi_regular" else ""))
    out = args.out or f"resultados_funsearch/rho_n{args.n}_{args.modo}{suf}.json"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    m = minimize_F(args.n, args.modo, q, args.pasos, args.reinicios, args.seed, out,
                   args.ilp_time, args.presupuesto, c=args.c, densa=args.densa,
                   semilla=args.semilla)
    if m:
        print(f"\nn={args.n} modo={args.modo} q={q}: mejor F={m['F']} "
              f"F/n={m['F_sobre_n']:.3f} gcd={m['gcd_huecos']}", flush=True)
    print(f"guardado en {out}", flush=True)


if __name__ == "__main__":
    main()
