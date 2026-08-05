"""Medicion decisiva del gap del cruce C*(n) = max_G max{M_q(G)/F(G) : q >= F(G)/2}.

Por que decide: la cota garantizada del cruce es f(n) >= Theta(n^{1/(1+beta)} C*^{-beta/(1+beta)}),
y para beta=1 (densidad modular) f(n) >= Theta(sqrt(n/C*)). Con C* = o(n/log^2 n) #82 queda
resuelto; con C* = polylog sale f >= sqrt(n)/polylog. Los datos a n <= 18 no separan acotado de
polylog de polinomial porque log n, n^{2/3} y n/polylog coinciden numericamente ahi.

Diseno. Si todos los grados de G caen en UNA clase residual mod q, entonces V mismo es q-modular
y M_q(G) = n por construccion, sin solver. Luego C* >= n/F(G) para todo q <= min sobre pares de
|d_u - d_v| que respete la progresion, y basta MINIMIZAR F sobre esa familia. Se maximiza n/F.

DIRECCION DEL ILP. Minimizar F invierte la direccion segura: un ILP con timeout que halla un
conjunto regular entrega una cota INFERIOR de F. Para afirmar F <= k hace falta optimalidad
certificada. Aca:
  * F se calcula por fuerza bruta exacta (vectorizada) cuando n <= 26;
  * por encima, se exige status Optimal del ILP en TODOS los grados candidatos, y si alguno
    corta por tiempo el candidato se DESCARTA (no se acepta como minimo).
Nunca se reporta un F que no este certificado. Es el fallo que produjo min_M4 = 0 en n=28.

Guardado incremental en resultados_funsearch/cstar_search_n<n>.json.
"""
import argparse
import json
import math
import os
import time

import numpy as np


# ------------------------------------------------------------------ F exacto

class ExactF:
    """Mayor subgrafo inducido regular, fuerza bruta vectorizada sobre 2^n subconjuntos."""

    def __init__(self, n):
        if n > 26:
            raise ValueError("fuerza bruta exacta solo hasta n=26")
        self.n = n
        self.subsets = np.arange(1 << n, dtype=np.uint32)
        pc = np.zeros(1 << n, dtype=np.uint8)
        for v in range(n):
            half = 1 << v
            pc[half:2 * half] = pc[:half] + 1
        self.pc = pc
        self.in_s = [((self.subsets >> v) & 1).astype(bool) for v in range(n)]

    def f(self, adj):
        """(F, mascara testigo, grado). F >= 1 siempre; un vertice es 0-regular."""
        best, best_mask, best_d = 1, 1, 0
        deg = [self.pc[np.bitwise_and(np.uint32(adj[v]), self.subsets)]
               for v in range(self.n)]
        for d in range(self.n):
            ok = np.ones(1 << self.n, dtype=bool)
            for v in range(self.n):
                ok &= np.logical_or(~self.in_s[v], deg[v] == d)
            ok[0] = False
            if not ok.any():
                continue
            cand = self.pc[ok]
            m = int(cand.max())
            if m > best:
                best = m
                best_mask = int(self.subsets[ok][int(np.argmax(cand))])
                best_d = d
        return best, best_mask, best_d


class IlpF:
    """F exacto por ILP, un programa por grado candidato, con optimalidad OBLIGATORIA.

    Para grado d fijo: maximizar sum x_v sujeto a, para todo v,
        |sum_{u in N(v)} x_u - d| <= n (1 - x_v),
    que fuerza grado inducido exactamente d en cada vertice elegido. F = max sobre d.

    Si CUALQUIER d no cierra en optimalidad, f() devuelve None y el llamador DEBE descartar
    el candidato. Nunca se devuelve un F no certificado: una cota inferior sirve para
    maximizar F, no para minimizarlo, y esta busqueda minimiza.
    """

    def __init__(self, n, time_limit=20.0):
        import pulp
        self.pulp = pulp
        self.n = n
        self.time_limit = time_limit
        self.timeouts = 0

    def f(self, adj):
        pulp = self.pulp
        n = self.n
        nbrs = [[u for u in range(n) if adj[v] >> u & 1] for v in range(n)]
        degs = [len(x) for x in nbrs]
        best, best_mask, best_d = 1, 1, 0
        for d in range(max(degs) + 1):
            prob = pulp.LpProblem(f"F_d{d}", pulp.LpMaximize)
            x = [pulp.LpVariable(f"x{v}", cat="Binary") for v in range(n)]
            prob += pulp.lpSum(x)
            for v in range(n):
                s = pulp.lpSum(x[u] for u in nbrs[v])
                prob += s - d <= n * (1 - x[v])
                prob += d - s <= n * (1 - x[v])
                if degs[v] < d:
                    prob += x[v] == 0
            # Sólo interesa superar el mejor ya certificado. Si esto es Infeasible, queda
            # PROBADO que F_d <= best, que es la dirección que necesita una minimización.
            prob += pulp.lpSum(x) >= best + 1
            slv = (pulp.HiGHS(msg=False) if self.time_limit is None
                   else pulp.HiGHS(msg=False, timeLimit=self.time_limit))
            status = prob.solve(slv)
            name = pulp.LpStatus[status]
            if name == "Infeasible":
                continue
            if name != "Optimal":
                self.timeouts += 1
                return None, None, None
            val = int(round(pulp.value(prob.objective)))
            if val > best:
                mask = 0
                for v in range(n):
                    if round(pulp.value(x[v])) == 1:
                        mask |= 1 << v
                best, best_mask, best_d = val, mask, d
        return best, best_mask, best_d


def exists_regular_at_least(adj, n, k, pulp, time_limit):
    """Hay un conjunto inducido regular de tamano >= k? Devuelve True/False/None.

    True  = se hallo uno (testigo verificado): F >= k, direccion FACIL para el ILP.
    False = se probo infactibilidad certificada para TODO grado: F < k.
    None  = algun grado corto por tiempo sin decidir: no se puede concluir.

    Se usa para RECHAZAR propuestas en la minimizacion: si F(cand) >= cur la propuesta no
    mejora y no hace falta calcular F exacto. Hallar un testigo termina rapido; probar que
    no existe es la parte cara, y solo ocurre cuando la propuesta de verdad mejora.
    """
    nbrs = [[u for u in range(n) if adj[v] >> u & 1] for v in range(n)]
    degs = [len(x) for x in nbrs]
    indeciso = False
    for d in range(max(degs) + 1):
        if d + 1 > n:
            continue
        prob = pulp.LpProblem(f"feas_d{d}", pulp.LpMaximize)
        x = [pulp.LpVariable(f"y{v}", cat="Binary") for v in range(n)]
        prob += pulp.lpSum(x)
        for v in range(n):
            sm = pulp.lpSum(x[u] for u in nbrs[v])
            prob += sm - d <= n * (1 - x[v])
            prob += d - sm <= n * (1 - x[v])
            if degs[v] < d:
                prob += x[v] == 0
        prob += pulp.lpSum(x) >= k
        slv = pulp.HiGHS(msg=False, timeLimit=time_limit)
        st = pulp.LpStatus[prob.solve(slv)]
        if st == "Optimal":
            mask = 0
            for v in range(n):
                if round(pulp.value(x[v])) == 1:
                    mask |= 1 << v
            got = mask.bit_count()
            if got >= k and len({(adj[v] & mask).bit_count()
                                for v in range(n) if mask >> v & 1}) == 1:
                return True
            indeciso = True
        elif st != "Infeasible":
            indeciso = True
    return None if indeciso else False


def greedy_regular_witness(adj, n, d, rng, tries=6):
    """Testigo d-regular inducido por peeling greedy. Devuelve su tamano.

    Es una COTA INFERIOR de F. Sirve para RECHAZAR una propuesta (si ya hay un regular
    de tamano >= cur, la propuesta no mejora y no hace falta certificar F), nunca para
    aceptarla como minimo: eso exige optimalidad, y es la direccion que rompio min_M4=0.
    """
    best = 0
    for _ in range(tries):
        alive = [v for v in range(n) if adj[v].bit_count() >= d]
        rng.shuffle(alive)
        S = set(alive)
        for _ in range(n + 1):
            mask = 0
            for v in S:
                mask |= 1 << v
            bad = [v for v in S if (adj[v] & mask).bit_count() != d]
            if not bad:
                break
            over = [v for v in bad if (adj[v] & mask).bit_count() > d]
            S.discard(over[0] if over else bad[0])
            if not S:
                break
        if S:
            mask = 0
            for v in S:
                mask |= 1 << v
            if all((adj[v] & mask).bit_count() == d for v in S):
                best = max(best, len(S))
    return best


def cheap_lower_bound_F(adj, n, rng, dmax=None):
    """max sobre d de un testigo greedy. Cota inferior de F, barata."""
    degs = [adj[v].bit_count() for v in range(n)]
    hi = dmax if dmax is not None else max(degs)
    best = 1
    for d in range(hi + 1):
        best = max(best, greedy_regular_witness(adj, n, d, rng))
    return best


def validate_regular(adj, mask, claimed, n):
    verts = [v for v in range(n) if mask >> v & 1]
    if len(verts) != claimed or claimed < 1:
        raise AssertionError(f"testigo de tamano {len(verts)} contra F={claimed}")
    degs = {(adj[v] & mask).bit_count() for v in verts}
    if len(degs) != 1:
        raise AssertionError(f"el testigo no es regular: grados {degs}")
    return True


# ------------------------------------------------------------------ familia

def residue_class_graph(n, q, base, rng, tries=200, min_classes=2):
    """Grafo con todos los grados congruentes con `base` mod q, por reparacion local.

    `min_classes` exige que la secuencia use al menos ese numero de grados DISTINTOS.
    Sin esa exigencia la mayoria de las bases produce un unico grado, o sea un grafo
    regular con F = n y n/F = 1, que no informa nada sobre C*.

    Devuelve None si no logra realizar la secuencia. Al lograrlo, V es q-modular y M_q = n.
    """
    opts_all = [d for d in range(n) if d % q == base % q and 1 <= d <= n - 1]
    if len(opts_all) < min_classes:
        return None
    for _ in range(tries):
        # secuencia objetivo dentro de la clase residual, suma par y grados validos
        opts = opts_all
        if not opts:
            return None
        target = [int(rng.choice(opts)) for _ in range(n)]
        if sum(target) % 2:
            for i in range(n):
                bigger = [d for d in opts if d > target[i]]
                smaller = [d for d in opts if d < target[i]]
                if bigger:
                    target[i] = min(bigger)
                    break
                if smaller:
                    target[i] = max(smaller)
                    break
            else:
                continue
            if sum(target) % 2:
                continue
        if len(set(target)) < min_classes:
            continue
        adj = havel_hakimi(target, n, rng)
        if adj is not None:
            assert all((adj[v].bit_count() % q) == base % q for v in range(n))
            if len({adj[v].bit_count() for v in range(n)}) < min_classes:
                continue
            return adj, target
    return None


def havel_hakimi(target, n, rng):
    """Realiza la secuencia por Havel-Hakimi aleatorizado; None si no es grafica."""
    rem = list(target)
    adj = [0] * n
    order = list(range(n))
    guard = 0
    while any(rem):
        guard += 1
        if guard > 4 * n:
            return None
        rng.shuffle(order)
        v = max(order, key=lambda u: rem[u])
        d = rem[v]
        if d == 0:
            break
        rem[v] = 0
        cands = sorted((u for u in range(n) if u != v and rem[u] > 0),
                       key=lambda u: -rem[u])
        if len(cands) < d:
            return None
        for u in cands[:d]:
            if adj[v] >> u & 1:
                return None
            adj[v] |= 1 << u
            adj[u] |= 1 << v
            rem[u] -= 1
    return adj if all(r == 0 for r in rem) else None


def degree_spread_q(adj, n):
    """Mayor q tal que todos los grados son congruentes mod q (0 si todos iguales)."""
    ds = sorted({adj[v].bit_count() for v in range(n)})
    if len(ds) == 1:
        return None  # regular: F = n, inutil
    g = 0
    for d in ds[1:]:
        g = math.gcd(g, d - ds[0])
    return g


def spread(adj, n):
    ds = [adj[v].bit_count() for v in range(n)]
    return max(ds) - min(ds)


def random_bounded_spread(n, t, rng, tries=3000):
    """Grafo aleatorio con Delta - delta <= t, por Havel-Hakimi sobre una secuencia
    casi-regular. La reparacion greedy anterior fallaba para t chico y n grande: no
    lograba construir ni el grafo inicial, y las configuraciones t=1,2 quedaban vacias.
    """
    lo_min = max(1, t + 1)
    hi_max = n - 2 - t
    if hi_max < lo_min:
        lo_min, hi_max = 1, max(1, n - 2)
    for _ in range(tries):
        d = int(rng.integers(lo_min, hi_max + 1)) if hi_max > lo_min else lo_min
        target = [d + int(rng.integers(0, t + 1)) for _ in range(n)]
        if sum(target) % 2:
            i = int(rng.integers(n))
            if target[i] < d + t:
                target[i] += 1
            elif target[i] > d:
                target[i] -= 1
            else:
                continue
            if sum(target) % 2:
                continue
        if max(target) - min(target) > t:
            continue
        adj = havel_hakimi(target, n, rng)
        if adj is not None and spread(adj, n) <= t:
            return adj
    return None


def search_spread(n, t, steps, restarts, seed, out, ilp_time=25.0):
    """Minimiza F sobre grafos con spread <= t. F exacto y certificado."""
    usa_ilp = n > 22
    solver = IlpF(n, time_limit=ilp_time) if usa_ilp else ExactF(n)
    motor = (f"ILP HiGHS certificado ({ilp_time}s/grado) con rechazo por factibilidad"
             if usa_ilp else "fuerza bruta exacta")
    rng = np.random.default_rng(seed)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    best_global, history = None, []
    t0 = time.time()
    print(f"n={n} spread<={t}: minimizar F. motor: {motor}", flush=True)
    for rep in range(restarts):
        adj = random_bounded_spread(n, t, rng)
        if adj is None:
            print(f"  reinicio {rep}: no se pudo construir spread<={t}", flush=True)
            continue
        Fv, mask, d = solver.f(adj)
        if Fv is None:
            print(f"  reinicio {rep}: arranque sin certificar, descartado", flush=True)
            continue
        validate_regular(adj, mask, Fv, n)
        cur, best_local, best_adj = Fv, Fv, list(adj)
        T0, Tend = max(2.0, 0.12 * n), 0.3
        ratio = (Tend / T0) ** (1.0 / max(1, steps))
        T = T0
        descartes = 0
        filtrados = 0
        import random as _r
        prng = _r.Random(seed + 977 * rep)
        print(f"  reinicio {rep}: arranque F={Fv} F/n={Fv / n:.3f} spread={spread(adj, n)}",
              flush=True)
        for st in range(steps):
            cand = None
            for _ in range(600):
                trial = list(adj)
                for _ in range(1 + int(rng.random() < 0.5)):
                    i, j = pairs[int(rng.integers(len(pairs)))]
                    trial[i] ^= 1 << j
                    trial[j] ^= 1 << i
                if spread(trial, n) <= t:
                    cand = trial
                    break
            if cand is None:
                break
            # rechazo barato: si existe un regular de tamano >= cur, no mejora
            if usa_ilp:
                hay = exists_regular_at_least(cand, n, cur, solver.pulp, solver.time_limit)
                if hay is True:
                    filtrados += 1
                    if rng.random() < math.exp(-1.0 / max(T, 1e-9)):
                        adj = cand   # movida lateral; cur no baja
                    T *= ratio
                    continue
                if hay is None:
                    descartes += 1
                    T *= ratio
                    continue
            val, cmask, _ = solver.f(cand)
            if val is None:
                descartes += 1
                continue
            if val <= cur or rng.random() < math.exp(-(val - cur) / max(T, 1e-9)):
                adj, cur = cand, val
                if val < best_local:
                    validate_regular(adj, cmask, val, n)
                    best_local, best_adj = val, list(adj)
                    print(f"    paso {st}: F={val}  F/n={val / n:.3f}"
                          f"  [filtrados {filtrados}]", flush=True)
            T *= ratio
        Fv, mask, d = solver.f(best_adj)
        assert Fv == best_local, (Fv, best_local)
        validate_regular(best_adj, mask, Fv, n)
        rec = {"reinicio": rep, "F": Fv, "F_sobre_n": Fv / n, "spread": spread(best_adj, n),
               "t": t, "clases_de_grado": len(set(adj_degrees(best_adj, n))),
               "secuencia_grados": sorted(adj_degrees(best_adj, n)),
               "descartes_por_timeout": descartes, "filtrados_por_cota_barata": filtrados,
               "upper": adj_upper(best_adj, n)}
        history.append(rec)
        if best_global is None or rec["F"] < best_global["F"]:
            best_global = rec
        save(out, {"modo": "spread", "n": n, "t": t, "pasos": steps,
                   "reinicios": restarts, "seed": seed, "mejor": best_global,
                   "historial": history, "segundos": round(time.time() - t0, 1)})
        print(f"  reinicio {rep} cerrado: F={Fv} F/n={Fv / n:.3f} clases={rec['clases_de_grado']}",
              flush=True)
    return best_global


# ------------------------------------------------------------------ busqueda

def search(n, q, steps, restarts, seed, out, modo="auto", ilp_time=20.0, min_classes=2):
    if modo == "bruta" or (modo == "auto" and n <= 22):
        solver = ExactF(n)
        motor = "fuerza bruta exacta"
    else:
        solver = IlpF(n, time_limit=ilp_time)
        motor = f"ILP HiGHS, optimalidad obligatoria, {ilp_time}s por grado"
    rng = np.random.default_rng(seed)
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    best_global = None
    history = []
    t0 = time.time()
    print(f"n={n} q={q}: minimizar F sobre grados en una clase residual mod q", flush=True)
    print(f"  motor de F: {motor}", flush=True)
    for rep in range(restarts):
        built = None
        for base in rng.permutation(q):
            built = residue_class_graph(n, q, int(base), rng, min_classes=min_classes)
            if built:
                break
        if not built:
            print(f"  reinicio {rep}: no se pudo realizar ninguna secuencia", flush=True)
            continue
        adj, target = built
        Fv, mask, d = solver.f(adj)
        if Fv is None:
            print(f"  reinicio {rep}: el arranque no certifico F, se descarta", flush=True)
            continue
        validate_regular(adj, mask, Fv, n)
        cur = Fv
        best_local, best_adj = Fv, list(adj)
        T0, Tend = max(2.0, 0.12 * n), 0.3
        ratio = (Tend / T0) ** (1.0 / max(1, steps))
        T = T0
        print(f"  reinicio {rep}: arranque F={Fv} n/F={n / Fv:.2f} grados={sorted(set(target))}",
              flush=True)
        descartes = 0
        for s in range(steps):
            # doble intercambio que preserva TODOS los grados: mantiene M_q = n
            cand = None
            for _ in range(400):
                trial = list(adj)
                (a, b), (c, e) = (pairs[int(rng.integers(len(pairs)))],
                                  pairs[int(rng.integers(len(pairs)))])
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
                cand = trial
                break
            if cand is None:
                break
            val, cmask, _ = solver.f(cand)
            if val is None:
                # ILP no certifico optimalidad: el candidato se DESCARTA, no se acepta
                descartes += 1
                continue
            if val <= cur or rng.random() < math.exp(-(val - cur) / max(T, 1e-9)):
                adj, cur = cand, val
                if val < best_local:
                    validate_regular(adj, cmask, val, n)
                    best_local, best_adj = val, list(adj)
                    print(f"    paso {s}: F={val}  n/F={n / val:.2f}", flush=True)
            T *= ratio
        qq = degree_spread_q(best_adj, n)
        Fv, mask, d = solver.f(best_adj)
        assert Fv == best_local, (Fv, best_local)
        validate_regular(best_adj, mask, Fv, n)
        rec = {"reinicio": rep, "F": Fv, "n_sobre_F": n / Fv, "q_pedido": q,
               "q_real_gcd": qq, "q_ge_F_medios": (qq is not None and qq >= Fv / 2),
               "grado_testigo": d,
               "clases_de_grado": len(set(adj_degrees(best_adj, n))),
               "secuencia_grados": sorted(adj_degrees(best_adj, n)),
               "upper": adj_upper(best_adj, n),
               "descartes_por_timeout": descartes}
        history.append(rec)
        if best_global is None or rec["F"] < best_global["F"]:
            best_global = rec
        save(out, {"n": n, "q": q, "pasos": steps, "reinicios": restarts, "seed": seed,
                   "mejor": best_global, "historial": history,
                   "segundos": round(time.time() - t0, 1)})
        print(f"  reinicio {rep} cerrado: F={Fv} n/F={n / Fv:.2f} q_real={qq}"
              f" q>=F/2={rec['q_ge_F_medios']}", flush=True)
    return best_global


def adj_degrees(adj, n):
    return [adj[v].bit_count() for v in range(n)]


def adj_upper(adj, n):
    return [1 if adj[i] >> j & 1 else 0
            for i in range(n) for j in range(i + 1, n)]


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--q", type=int, default=None,
                    help="modulo de la clase residual; por defecto ~n/3")
    ap.add_argument("--pasos", type=int, default=1200)
    ap.add_argument("--reinicios", type=int, default=3)
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--modo", choices=("auto", "bruta", "ilp"), default="auto")
    ap.add_argument("--clases", type=int, default=2,
                    help="minimo de grados DISTINTOS exigido; evita el caso regular inutil")
    ap.add_argument("--ilp-time", type=float, default=20.0)
    ap.add_argument("--spread", type=int, default=None,
                    help="si se pasa, minimiza F sobre grafos con Delta-delta <= spread")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    if args.spread is not None:
        out = args.out or f"resultados_funsearch/spreadF_n{args.n}_t{args.spread}.json"
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        b = search_spread(args.n, args.spread, args.pasos, args.reinicios, args.seed,
                          out, ilp_time=args.ilp_time)
        if b:
            print(f"\nn={args.n} spread<={args.spread}: mejor F={b['F']} "
                  f"F/n={b['F_sobre_n']:.3f}", flush=True)
        print(f"guardado en {out}", flush=True)
        return
    q = args.q or max(2, args.n // 3)
    out = args.out or f"resultados_funsearch/cstar_search_n{args.n}_q{q}.json"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    best = search(args.n, q, args.pasos, args.reinicios, args.seed, out,
                  modo=args.modo, ilp_time=args.ilp_time, min_classes=args.clases)
    if best:
        print(f"\nn={args.n} q={q}: mejor F={best['F']}, cota inferior de C* = n/F = "
              f"{best['n_sobre_F']:.2f}", flush=True)
    print(f"guardado en {out}", flush=True)


if __name__ == "__main__":
    main()
