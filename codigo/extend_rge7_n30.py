"""N_{>=7} >= 31: extender un testigo de orden 29 a orden 30, via la reduccion a clausulas.

Objetivo. N_{>=k} = min{n : R_{>=k}(n) = vacio}. Dyson-McKay 2026 dan N_{>=7} >= 30, o sea que
existe un grafo de orden 29 sin inducido regular de orden >= 7. Para N_{>=7} >= 31 hace falta uno
de orden 30. Sus muestras son publicas: regsub_ge7.29some.g6.gz (10^6 grafos de orden 29) en
users.cecs.anu.edu.au/~bdm/data/ramsey.html

La reduccion que lo vuelve tratable. Si G (orden 29) ya no tiene inducido regular de orden >= 7,
entonces TODO inducido regular de orden >= 7 de G+v contiene a v. Con S = T + {v} y |T| >= 6, que
G+v[S] sea d-regular equivale a

    deg_T(u) + [u en N] = d   para todo u en T,        |N & T| = d

donde N es la vecindad del vertice nuevo. Luego T es PELIGROSO solo si sus grados inducidos toman
a lo sumo dos valores consecutivos {d-1, d} (o sea G[T] tiene spread <= 1) y ademas
#{u : deg_T(u) = d-1} = d. En ese caso la unica N que rompe cumple

    N & T = D_T := {u en T : deg_T(u) = d-1}

Cada T peligroso aporta UNA clausula "N & T != D_T", trivial de satisfacer aislada; el problema es
satisfacerlas todas. Esto elimina el ILP por candidato: la lista de (T, D_T) depende solo de G y
se precomputa una vez.

Paridad, que recorta la enumeracion de |T| = 6: los grados suman par y hay que tener d vertices de
grado d-1 entre 6. Sale d en {0, 2, 4, 6}, que es exactamente el hecho de que un grafo regular de
orden 7 tiene grado par.
  d=0: T independiente, D_T vacio     -> la clausula es "N toca a T"
  d=2: grados {1,2} con 2 de grado 1  -> P6, P2+C4, P3+C3
  d=4: complemento dentro de T del caso d=2
  d=6: T = K_6, D_T = T entero        -> el caso K_6 -> K_7
d=1,3,5 son imposibles por paridad. Cuando los grados de T son todos iguales a g hay DOS
candidatos de d, no uno: d = g (que exige g = 0) y d = g+1 (que exige |T| = g+1). Omitir el
segundo deja pasar las cliques.

Generacion PEREZOSA para los ordenes >= 8. Enumerar todo |T| >= 7 es inviable, asi que las
clausulas restantes se agregan a demanda (CEGAR): se anilla N sobre el conjunto actual, se
certifica con el ILP forzando el vertice nuevo dentro, y si aparece un testigo S se convierte en
la clausula N & T != D_T con T = S - v. Solo se agregan las que hacen falta.

Verificacion final: el ILP tiene que devolver infactibilidad PROBADA para todo grado. Un timeout
se reporta como indeciso y NO se acepta como exito.

Uso:
  python extend_rge7_n30.py --grafos 40 --pasos 4000
"""
import argparse
import gzip
import itertools
import json
import os
import random
import time

from exact_F_fast import exists_regular_at_least


# ------------------------------------------------------------------ graph6

def graph6_a_adj(linea):
    """Decodifica una linea graph6 (n <= 62) a lista de mascaras de bits."""
    b = linea.strip()
    if isinstance(b, str):
        b = b.encode()
    if b.startswith(b">>graph6<<"):
        b = b[10:]
    n = b[0] - 63
    adj = [0] * n
    bits = []
    for ch in b[1:]:
        val = ch - 63
        for k in range(5, -1, -1):
            bits.append((val >> k) & 1)
    idx = 0
    for j in range(1, n):
        for i in range(j):
            if idx < len(bits) and bits[idx]:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
            idx += 1
    return n, adj


def leer_g6(path, limite):
    op = gzip.open if path.endswith(".gz") else open
    out = []
    with op(path, "rb") as fh:
        for linea in fh:
            if not linea.strip():
                continue
            out.append(graph6_a_adj(linea))
            if len(out) >= limite:
                break
    return out


# ------------------------------------------------------------------ clausulas

def peligrosos(adj, n, tam):
    """[(mascara de T, mascara de D_T)] para todo T de tamano 6 peligroso.

    Peligroso: los grados inducidos estan en {d-1, d} y hay exactamente d de grado d-1.
    """
    out = []
    for comb in itertools.combinations(range(n), tam):
        mask = 0
        for v in comb:
            mask |= 1 << v
        degs = [(adj[v] & mask).bit_count() for v in comb]
        lo, hi = min(degs), max(degs)
        if hi - lo > 1:
            continue
        # Los grados de T tienen que caer en {d-1, d}. Si son todos iguales a g hay DOS
        # candidatos de d, no uno: d = g (con D_T vacio, que exige g = 0) y d = g+1 (con
        # D_T = T entero, que exige |T| = g+1, o sea el caso K_6 -> K_7). Omitir el segundo
        # deja pasar las cliques, y es lo que delato el CEGAR al hallar un testigo de orden 7
        # y grado 6.
        candidatos = [hi] if hi != lo else [hi, hi + 1]
        for d in candidatos:
            bajos = [v for v, g in zip(comb, degs) if g == d - 1]
            if len(bajos) != d:
                continue
            dm = 0
            for v in bajos:
                dm |= 1 << v
            out.append((mask, dm))
    return out


def violaciones(N, clausulas):
    """Cuantas clausulas rompe N (o sea cuantos regulares de orden 7 aparecen)."""
    c = 0
    for T, D in clausulas:
        if (N & T) == D:
            c += 1
    return c


def clausula_cnf(T, D, n):
    """La restriccion "N & T != D" es UNA clausula CNF de ancho |T|.

    Prohibir el patron (x_u = 1 para u en D, x_u = 0 para u en T-D) es exactamente
        OR_{u en D} not x_u   OR   OR_{u en T-D} x_u
    con variables 1..n. Luego todo el problema de extension es SAT sobre n=29 variables, y se
    decide EXACTO: UNSAT es una demostracion de que ese testigo no admite extension por un
    vertice, no una busqueda fallida.
    """
    cl = []
    for u in range(n):
        if T >> u & 1:
            cl.append(-(u + 1) if (D >> u & 1) else (u + 1))
    return cl


def resolver_N(clausulas, n):
    """(N, True) si SAT, (None, False) si UNSAT. Decision exacta."""
    from pysat.solvers import Minisat22
    with Minisat22(bootstrap_with=[clausula_cnf(T, D, n) for T, D in clausulas]) as s:
        if not s.solve():
            return None, False
        modelo = s.get_model()
        N = 0
        for lit in modelo:
            if lit > 0 and lit <= n:
                N |= 1 << (lit - 1)
        return N, True


def buscar_N(adj, n, clausulas, rng, pasos, log):
    """Recocido sobre N para llevar las violaciones a cero."""
    N = 0
    for v in range(n):
        if rng.random() < 0.5:
            N |= 1 << v
    cur = violaciones(N, clausulas)
    mejor, mejor_N = cur, N
    T0, Tend = max(2.0, 0.05 * len(clausulas) or 2.0), 0.2
    ratio = (Tend / T0) ** (1.0 / max(1, pasos))
    temp = T0
    for paso in range(pasos):
        if cur == 0:
            return N, 0, paso
        cand = N
        for _ in range(1 + int(rng.random() < 0.3)):
            cand ^= 1 << rng.randrange(n)
        val = violaciones(cand, clausulas)
        if val <= cur or rng.random() < pow(2.718281828, -(val - cur) / max(temp, 1e-9)):
            N, cur = cand, val
            if val < mejor:
                mejor, mejor_N = val, N
        temp *= ratio
    return mejor_N, mejor, pasos


def testigo_regular_desde(adj, n, k, time_limit, forzar_v=None):
    """Devuelve (mascara de S, d) de un inducido regular de tamano >= k, o (None, None).

    (None, None) con certificado=True significa infactibilidad PROBADA para todo grado. El tercer
    valor distingue eso de un timeout, que no se puede leer como "no existe".
    """
    import pulp
    nbrs = [[u for u in range(n) if adj[v] >> u & 1] for v in range(n)]
    degs = [len(x) for x in nbrs]
    indeciso = False
    for d in sorted(range(max(degs) + 1), key=lambda d: abs(d - max(degs) / 3)):
        if sum(1 for g in degs if g >= d) < k:
            continue
        prob = pulp.LpProblem(f"t_d{d}", pulp.LpMaximize)
        x = [pulp.LpVariable(f"x{v}", cat="Binary") for v in range(n)]
        prob += pulp.lpSum(x)
        for v in range(n):
            s = pulp.lpSum(x[u] for u in nbrs[v])
            prob += s - d <= n * (1 - x[v])
            prob += d - s <= n * (1 - x[v])
            if degs[v] < d:
                prob += x[v] == 0
        prob += pulp.lpSum(x) >= k
        if forzar_v is not None:
            prob += x[forzar_v] == 1
        st = pulp.LpStatus[prob.solve(pulp.HiGHS(msg=False, timeLimit=time_limit))]
        mask = 0
        for v in range(n):
            val = x[v].value()
            if val is not None and round(val) == 1:
                mask |= 1 << v
        S = [v for v in range(n) if mask >> v & 1]
        if len(S) >= k and len({(adj[v] & mask).bit_count() for v in S}) == 1 \
                and (adj[S[0]] & mask).bit_count() == d:
            return mask, d, False
        if st != "Infeasible":
            indeciso = True
    return None, None, indeciso


def clausula_de_testigo(adj30, n30, maskS, d, v):
    """De un testigo S que contiene v, saca (T, D_T) con T = S - v.

    La condicion de que G+v[S] sea d-regular es deg_T(u) + [u en N] = d para u en T, luego
    D_T = {u en T : deg_T(u) = d-1} y la unica N que la habilita cumple N & T = D_T.
    """
    T = maskS & ~(1 << v)
    D = 0
    for u in range(n30 - 1):
        if T >> u & 1:
            if (adj30[u] & T).bit_count() == d - 1:
                D |= 1 << u
    return T, D


def extender(adj29, n, N):
    """G + v con vecindad N. Devuelve (n+1, adj)."""
    adj = list(adj29) + [N]
    for v in range(n):
        if N >> v & 1:
            adj[v] |= 1 << n
    return n + 1, adj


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
    ap.add_argument("--datos", default="../datos/regsub_ge7.29some.g6.gz")
    ap.add_argument("--k", type=int, default=7,
                    help="se busca un grafo de orden n+1 sin inducido regular de orden >= k")
    ap.add_argument("--grafos", type=int, default=40, help="cuantos testigos de orden 29 probar")
    ap.add_argument("--pasos", type=int, default=4000)
    ap.add_argument("--rondas", type=int, default=60,
                    help="rondas de CEGAR por grafo: cada una agrega a lo sumo una clausula")
    ap.add_argument("--seed", type=int, default=82)
    ap.add_argument("--ilp-time", type=float, default=30.0)
    ap.add_argument("--out", default="resultados_funsearch/extend_rge7_n30.json")
    args = ap.parse_args()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    rng = random.Random(args.seed)
    ruta = args.datos
    if not os.path.exists(ruta):
        ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), args.datos)
    print(f"leyendo {ruta}", flush=True)
    grafos = leer_g6(ruta, args.grafos)
    print(f"{len(grafos)} grafos leidos, orden {grafos[0][0]}", flush=True)

    def log(s):
        print(s, flush=True)

    res = []
    t0 = time.time()
    for gi, (n, adj) in enumerate(grafos):
        # control de integridad: el testigo tiene que cumplir lo que dice el archivo
        if gi == 0:
            chk = exists_regular_at_least(adj, n, args.k, args.ilp_time, rng)
            log(f"  control del archivo: existe regular de orden >={args.k} en el grafo 0? {chk}"
                f"   (tiene que ser False)")
            if chk is not False:
                log("  ADVERTENCIA: el archivo no verifica; abortando")
                return 1
        tA = time.time()
        cl = peligrosos(adj, n, args.k - 1)
        tB = time.time()
        log(f"grafo {gi}: {len(cl)} clausulas de |T|={args.k - 1} ({tB - tA:.1f}s)"
            f"   umbral de conteo = {n * 0.6931 * (1 << (args.k - 1)):.0f}")
        # ------------------------------------------------------------------ CEGAR
        # Las clausulas de |T|=6 solo matan los regulares de ORDEN 7. Los de orden >= 8 se
        # agregan de forma PEREZOSA: se anilla N, se certifica con el ILP, y si aparece un
        # testigo S se convierte en la clausula N & T != D_T y se vuelve a anillar. Enumerar
        # todos los tamanos de antemano es inviable; esto solo agrega las que hacen falta.
        agregadas = 0
        exito = False
        for ronda in range(args.rondas):
            N, sat = resolver_N(cl, n)
            if not sat:
                log(f"  ronda {ronda}: UNSAT sobre {len(cl)} clausulas."
                    f"  PROBADO: este testigo no admite extension por un vertice")
                res.append({"grafo": gi, "clausulas": len(cl),
                            "clausulas_perezosas": agregadas,
                            "veredicto": "UNSAT: sin extension por un vertice"})
                save(args.out, res)
                break
            n30, adj30 = extender(adj, n, N)
            maskS, d, indeciso = testigo_regular_desde(adj30, n30, args.k, args.ilp_time,
                                                       forzar_v=n)
            if maskS is None and not indeciso:
                log(f"  ronda {ronda}: CERTIFICADO sin inducido regular de orden >={args.k}"
                    f"  (grado del vertice nuevo {N.bit_count()}, {agregadas} clausulas perezosas)")
                rec = {"grafo": gi, "clausulas_base": len(cl) - agregadas,
                       "clausulas_perezosas": agregadas, "N": N,
                       "grado_nuevo": N.bit_count(), "rondas": ronda,
                       "certificado": True,
                       "upper30": [1 if adj30[i] >> j & 1 else 0
                                   for i in range(n30) for j in range(i + 1, n30)]}
                res.append(rec)
                save(args.out, res)
                log(f"  *** N_{{>={args.k}}} >= {n + 2} : grafo de orden {n + 1} sin regular de orden >={args.k} ***")
                exito = True
                break
            if maskS is None:
                log(f"  ronda {ronda}: el ILP quedo indeciso; no se puede concluir, se descarta")
                break
            T, D = clausula_de_testigo(adj30, n30, maskS, d, n)
            cl.append((T, D))
            agregadas += 1
            if ronda % 5 == 0 or agregadas <= 3:
                log(f"  ronda {ronda}: testigo de orden {maskS.bit_count()} grado {d}"
                    f" -> clausula nueva (|T|={T.bit_count()}); total {len(cl)}")
        if exito:
            return 0
    log(f"\nsin exito en {len(grafos)} grafos ({time.time() - t0:.0f}s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
