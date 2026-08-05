"""Rompe el empate de escalas que bloquea (P0): 2 log2 n vs n^{2/3} vs 0.3 n.

Contexto. La auditoria de testigos (witness_audit.py) dio F == max(omega, alpha) en 21 de 22
mejores testigos de C*: hasta n=64 la minimizacion de F sobre la familia residual estaba pegada
al piso de Ramsey, y ahi 2 log2 n, n^{2/3} y 0.3 n coinciden numericamente (n=40: 10.6, 11.7,
12.0). Ninguna conclusion sobre el crecimiento de C* se sostiene con esos datos.

Diseno. Se invierte la direccion del solver a la barata. Para un grafo G de la familia
(todos los grados en UNA clase residual mod q, luego M_q(G) = n por construccion) se miden:

  * omega, alpha EXACTOS por ILP con optimalidad obligatoria  -> el piso libre max(omega, alpha);
  * una COTA INFERIOR de F por busqueda de testigos: greedy peeling + ILP de factibilidad
    "existe inducido d-regular de tamano >= k", escalando k mientras aparezcan testigos.
    Todo testigo se VERIFICA (tamano y regularidad) antes de contarse. Hallar un testigo es la
    direccion facil del ILP, asi que esto escala a n donde minimizar F es imposible.

Lectura. Si F_lb se despega de max(omega, alpha) al crecer n, la familia residual NO vive en el
piso de Ramsey y los datos a n <= 64 eran ambiguos por tamano, no por naturaleza; entonces
C* <= n/F_lb para estos grafos y el orden observado (n^{1/3} si F ~ n^{2/3}) alcanza para #82.
Si F_lb se queda pegado al piso, la ruta del cruce con beta=1 da f >= sqrt(2 log2 n), peor que
Ramsey, y muere.

Ojo con la direccion: F_lb es cota INFERIOR de F para el grafo medido. No acota C*, que es un
maximo sobre G. Sirve para separar escalas, no para certificar C*.

Uso:
  python scale_separation.py --ns 40,56,80,112,160,224 --ilp-time 45
"""
import argparse
import json
import math
import os
import time

import numpy as np
import pulp


# ------------------------------------------------------------------ construccion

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


def shuffle_double_swaps(adj, n, rng, sweeps=25):
    """Cadena de dobles intercambios: preserva TODOS los grados y mezcla hacia el uniforme.

    Havel-Hakimi entrega un grafo casi umbral (muy estructurado), que subestima omega/alpha
    y sobreestima F. La cadena de swaps es el estandar para muestrear del conjunto de grafos
    con secuencia de grados fija. La lista de aristas se mantiene con un indice posicional
    (dict arista -> posicion); reconstruirla o buscar con .index() por swap hace la mezcla
    cuadratica y a n=224 no termina.
    """
    edges = [(i, j) for i in range(n) for j in range(i + 1, n) if adj[i] >> j & 1]
    pos = {e: i for i, e in enumerate(edges)}
    m = len(edges)
    objetivo = sweeps * m
    hechos = 0
    intentos = 0

    def reemplazar(viejo, nuevo):
        i = pos.pop(viejo)
        edges[i] = nuevo
        pos[nuevo] = i

    while hechos < objetivo and intentos < 40 * objetivo:
        intentos += 1
        a, b = edges[int(rng.integers(m))]
        c, e = edges[int(rng.integers(m))]
        if rng.random() < 0.5:
            c, e = e, c
        if len({a, b, c, e}) != 4:
            continue
        if (adj[a] >> c & 1) or (adj[b] >> e & 1):
            continue
        for x, y in ((a, b), (c, e)):
            adj[x] ^= 1 << y
            adj[y] ^= 1 << x
        for x, y in ((a, c), (b, e)):
            adj[x] |= 1 << y
            adj[y] |= 1 << x
        reemplazar((min(a, b), max(a, b)), (min(a, c), max(a, c)))
        reemplazar((min(c, e), max(c, e)), (min(b, e), max(b, e)))
        hechos += 1
    return adj, hechos


def build_two_class(n, q, a, d1, rng, tries=60):
    """Grafo con grados d1 (a veces) y d1+q (n-a veces), mezclado. None si no se realiza."""
    d2 = d1 + q
    if d2 > n - 1 or d1 < 1:
        return None
    for _ in range(tries):
        target = [d1] * a + [d2] * (n - a)
        if sum(target) % 2:
            return None
        adj = havel_hakimi(target, n, rng)
        if adj is None:
            continue
        adj, _ = shuffle_double_swaps(adj, n, rng)
        degs = sorted(adj[v].bit_count() for v in range(n))
        if degs != sorted(target):
            continue
        return adj
    return None


# ------------------------------------------------------------------ piso libre

def max_clique(adj, n, complement=False, time_limit=600.0):
    def edge(i, j):
        e = bool(adj[i] >> j & 1)
        return (not e) if complement else e

    prob = pulp.LpProblem("clq", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x{v}", cat="Binary") for v in range(n)]
    prob += pulp.lpSum(x)
    for i in range(n):
        for j in range(i + 1, n):
            if not edge(i, j):
                prob += x[i] + x[j] <= 1
    st = pulp.LpStatus[prob.solve(pulp.HiGHS(msg=False, timeLimit=time_limit))]
    S = [v for v in range(n) if x[v].value() and round(x[v].value()) == 1]
    ok = all(edge(S[i], S[j]) for i in range(len(S)) for j in range(i + 1, len(S)))
    if not ok:
        S = []
    return (len(S) if S else 0), (st == "Optimal")


# ------------------------------------------------------------------ cota inferior de F

def greedy_regular(adj, n, d, rng, tries=12):
    """Mayor inducido d-regular por peeling greedy aleatorizado. Cota inferior, verificada."""
    best = 0
    for _ in range(tries):
        S = [v for v in range(n) if adj[v].bit_count() >= d]
        rng.shuffle(S)
        S = set(S)
        for _ in range(n + 2):
            mask = 0
            for v in S:
                mask |= 1 << v
            excesos = [(abs((adj[v] & mask).bit_count() - d), v) for v in S]
            malos = [(e, v) for e, v in excesos if e]
            if not malos:
                break
            malos.sort(key=lambda t: -t[0])
            S.discard(malos[0][1])
            if not S:
                break
        if S:
            mask = 0
            for v in S:
                mask |= 1 << v
            if all((adj[v] & mask).bit_count() == d for v in S):
                best = max(best, len(S))
    return best


def ilp_regular_at_least(adj, n, d, k, time_limit):
    """Busca un inducido d-regular de tamano >= k. Devuelve el tamano del testigo o 0.

    Direccion FACIL del ILP: alcanza con que aparezca un incumbente factible, incluso si el
    solver corta por tiempo. El testigo se verifica aca y nunca se confia en el status.
    """
    nbrs = [[u for u in range(n) if adj[v] >> u & 1] for v in range(n)]
    degs = [len(x) for x in nbrs]
    if sum(1 for g in degs if g >= d) < k:
        return 0
    prob = pulp.LpProblem(f"reg_d{d}_k{k}", pulp.LpMaximize)
    x = [pulp.LpVariable(f"z{v}", cat="Binary") for v in range(n)]
    prob += pulp.lpSum(x)
    for v in range(n):
        s = pulp.lpSum(x[u] for u in nbrs[v])
        prob += s - d <= n * (1 - x[v])
        prob += d - s <= n * (1 - x[v])
        if degs[v] < d:
            prob += x[v] == 0
    prob += pulp.lpSum(x) >= k
    prob.solve(pulp.HiGHS(msg=False, timeLimit=time_limit))
    mask = 0
    for v in range(n):
        val = x[v].value()
        if val is not None and round(val) == 1:
            mask |= 1 << v
    S = [v for v in range(n) if mask >> v & 1]
    if len(S) >= k and len({(adj[v] & mask).bit_count() for v in S}) == 1 and \
            (adj[S[0]] & mask).bit_count() == d:
        return len(S)
    return 0


def lower_bound_F(adj, n, rng, ilp_time, piso, log, presupuesto=2700.0):
    """Cota inferior de F: greedy en la ventana de grados y luego ILP en TODOS los d de la
    ventana, ordenados por cercania al grado que predice el primer momento.

    Ventana. Un inducido d-regular tiene tamano >= d+1, y el primer momento pone el optimo de
    G(n,p) en tamano ~n^{2/3} con grado ~p n^{2/3}. Se barre d <= 3 n^{2/3}, muy por encima de
    donde se espera el optimo; cortar la ventana solo DEBILITA una cota inferior, nunca la
    invalida, y sin cortarla el barrido no termina a n=224.

    El orden importa: el greedy casi siempre solo ve d=0,1 (independientes y matchings), asi
    que elegir los d por resultado del greedy deja sin ILP justo la zona donde vive el optimo.
    """
    grados = [adj[v].bit_count() for v in range(n)]
    dmax = max(grados)
    p = (sum(grados) / n) / (n - 1)
    hi = int(min(dmax, max(8, 3 * n ** (2 / 3))))
    d_est = max(1, int(round(p * n ** (2 / 3))))
    mejor, mejor_d = 1, 0
    for d in range(hi + 1):
        g = greedy_regular(adj, n, d, rng)
        if g > mejor:
            mejor, mejor_d = g, d
    log(f"      greedy: mejor {mejor} en d={mejor_d}; ventana d<={hi}; d estimado={d_est}")
    t0 = time.time()
    orden = sorted(range(hi + 1), key=lambda d: abs(d - d_est))
    agotado = False
    for d in orden:
        if time.time() - t0 > presupuesto:
            agotado = True
            log(f"      presupuesto de {presupuesto}s agotado; quedaron d sin barrer"
                f" (la cota inferior sigue siendo valida, solo mas floja)")
            break
        k = mejor + 1
        fallos = 0
        while fallos < 2 and time.time() - t0 <= presupuesto:
            got = ilp_regular_at_least(adj, n, d, k, ilp_time)
            if got > mejor:
                mejor, mejor_d = got, d
                log(f"      ILP d={d}: regular de tamano {got}  (piso {piso})")
                k = got + 1
                fallos = 0
            else:
                fallos += 1
                k = mejor + 1 + fallos
    return mejor, mejor_d, agotado


# ------------------------------------------------------------------ corrida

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
    ap.add_argument("--ns", default="40,56,80,112,160,224")
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--ilp-time", type=float, default=45.0)
    ap.add_argument("--clique-time", type=float, default=600.0)
    ap.add_argument("--presupuesto", type=float, default=2700.0,
                    help="segundos de ILP por n para la cota inferior de F")
    ap.add_argument("--out", default="resultados_funsearch/scale_separation.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = np.random.default_rng(args.seed)
    res = []

    def log(s):
        print(s, flush=True)

    for n in [int(x) for x in args.ns.split(",")]:
        # q potencia de 2 cerca de n/3: respeta la definicion diadica de C* y deja
        # q >= F/2 holgado mientras F ~ n^{2/3}
        q = 1 << max(1, int(round(math.log2(max(2, n / 3)))))
        # se elige el primer (d1, a) con suma de grados par y secuencia realizable
        elegido = None
        for dd in (n // 3, n // 3 + 1, n // 3 - 1):
            for aa in (n // 2, n // 2 + 1, n // 2 - 1):
                if dd < 1 or dd + q > n - 1 or not (1 <= aa <= n - 1):
                    continue
                if (aa * dd + (n - aa) * (dd + q)) % 2:
                    continue
                elegido = (dd, aa)
                break
            if elegido:
                break
        if not elegido:
            log(f"\nn={n} q={q}: ningun (d1,a) con suma par")
            continue
        d1, a = elegido
        log(f"\nn={n} q={q} grados {d1}^{a} {d1 + q}^{n - a}"
            f"   piso teorico 2log2n={2 * math.log2(n):.1f}  n^(2/3)={n ** (2 / 3):.1f}")
        t0 = time.time()
        adj = build_two_class(n, q, a, d1, rng)
        if adj is None:
            log("  no se pudo realizar la secuencia")
            continue
        degs = sorted(adj[v].bit_count() for v in range(n))
        assert len({d % q for d in degs}) == 1, "los grados no estan en una clase mod q"
        w, w_ok = max_clique(adj, n, False, args.clique_time)
        al, a_ok = max_clique(adj, n, True, args.clique_time)
        piso = max(w, al)
        log(f"  omega={w}{'' if w_ok else ' (no certificado)'}"
            f"  alpha={al}{'' if a_ok else ' (no certificado)'}  piso={piso}")
        F_lb, d_star, agotado = lower_bound_F(adj, n, rng, args.ilp_time, piso, log,
                                              presupuesto=args.presupuesto)
        rec = {"n": n, "q": q, "d1": d1, "d2": d1 + q, "a": a,
               "presupuesto_agotado": agotado,
               "omega": w, "omega_certificado": w_ok,
               "alpha": al, "alpha_certificado": a_ok, "piso": piso,
               "F_lb": F_lb, "grado_optimo": d_star,
               "F_lb_sobre_piso": F_lb / piso if piso else None,
               "dos_log2n": 2 * math.log2(n), "n_dos_tercios": n ** (2 / 3),
               "C_star_ub_este_grafo": n / F_lb,
               "q_ge_F_medios": q >= F_lb / 2,
               "segundos": round(time.time() - t0, 1),
               "upper": [1 if adj[i] >> j & 1 else 0
                         for i in range(n) for j in range(i + 1, n)]}
        res.append(rec)
        save(args.out, res)
        log(f"  n={n}: F_lb={F_lb} (d={d_star})  piso={piso}  F_lb/piso={rec['F_lb_sobre_piso']:.2f}"
            f"  n/F_lb={n / F_lb:.2f}  [{rec['segundos']}s]")
    log("\n" + f"{'n':>4} {'piso':>5} {'F_lb':>5} {'F/piso':>7} {'2log2n':>7} {'n^2/3':>7} {'n/F_lb':>7}")
    for r in res:
        log(f"{r['n']:4d} {r['piso']:5d} {r['F_lb']:5d} {r['F_lb_sobre_piso']:7.2f} "
            f"{r['dos_log2n']:7.1f} {r['n_dos_tercios']:7.1f} {r['C_star_ub_este_grafo']:7.2f}")


if __name__ == "__main__":
    main()
