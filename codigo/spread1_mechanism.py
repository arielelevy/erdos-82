"""De donde sale F = floor(m/2) en los grafos de spread 1: anatomia de los testigos.

Los minimos certificados de spread1_certified.py se sientan exactamente en floor(m/2) para
m = 20, 24, 28. Si eso es un teorema, el testigo tiene que tener una forma reconocible. Este
script la busca: para cada instancia con F = floor(m/2) reporta

  * el grado d' del testigo y su relacion con d (el grado del huesped);
  * como se reparte el testigo entre la clase A (grado d) y la clase B (grado d+1);
  * si el complemento del testigo dentro del grafo tiene alguna regularidad
    (cuantos vecinos tiene cada superviviente en el conjunto borrado);
  * si el testigo es un lado de una biparticion, o mezcla.

La cuenta que tiene que cerrar. Si S es el testigo y X = V - S, para v en S vale
deg_S(v) = deg(v) - |N(v) cap X|, luego S es d'-regular si y solo si

    |N(v) cap X| = d - d'      para todo v en S cap A,
    |N(v) cap X| = d + 1 - d'  para todo v en S cap B.

O sea: X tiene que ver a cada superviviente de A exactamente t veces y a cada superviviente de
B exactamente t+1 veces, con t = d - d'. Esa es la estructura a explicar, y el valor de t que
aparece en los datos dice si el mecanismo es local (t chico) o global (t ~ d/2).
"""
import collections
import glob
import json
import os
import sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")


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


def mayor_regular_de_tamano(adj, m, k):
    """Busca por ILP un inducido regular de tamano exactamente >= k y lo devuelve."""
    import pulp
    nbrs = [[u for u in range(m) if adj[v] >> u & 1] for v in range(m)]
    degs = [len(x) for x in nbrs]
    for d in range(max(degs) + 1):
        prob = pulp.LpProblem("w", pulp.LpMaximize)
        x = [pulp.LpVariable(f"x{v}", cat="Binary") for v in range(m)]
        prob += pulp.lpSum(x)
        for v in range(m):
            s = pulp.lpSum(x[u] for u in nbrs[v])
            prob += s - d <= m * (1 - x[v])
            prob += d - s <= m * (1 - x[v])
            if degs[v] < d:
                prob += x[v] == 0
        prob += pulp.lpSum(x) >= k
        pulp.LpStatus[prob.solve(pulp.HiGHS(msg=False, timeLimit=60))]
        mask = 0
        for v in range(m):
            val = x[v].value()
            if val is not None and round(val) == 1:
                mask |= 1 << v
        S = [v for v in range(m) if mask >> v & 1]
        if len(S) >= k and len({(adj[v] & mask).bit_count() for v in S}) == 1:
            return S, d
    return None, None


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "resultados_funsearch")
    datos = json.load(open(os.path.join(root, "spread1_certified.json"), encoding="utf-8"))
    # una instancia por m, la que alcanza el minimo certificado
    porm = {}
    for r in datos:
        if not r["certificado"]:
            continue
        m = r["m"]
        if m not in porm or r["F"] < porm[m]["F"]:
            porm[m] = r
    print("Anatomia de los testigos que alcanzan el minimo certificado\n")
    for m in sorted(porm):
        r = porm[m]
        if r["F"] != m // 2:
            print(f"m={m}: el minimo certificado es {r['F']} != floor(m/2)={m // 2}, se salta")
            continue
        adj = rebuild(m, r["upper"])
        degs = [adj[v].bit_count() for v in range(m)]
        d = min(degs)
        A = {v for v in range(m) if degs[v] == d}
        B = {v for v in range(m) if degs[v] == d + 1}
        S, dp = mayor_regular_de_tamano(adj, m, m // 2)
        if S is None:
            print(f"m={m}: no se recupero el testigo por ILP en 60s/grado")
            continue
        Sset = set(S)
        X = [v for v in range(m) if v not in Sset]
        maskX = 0
        for v in X:
            maskX |= 1 << v
        tA = sorted((adj[v] & maskX).bit_count() for v in Sset & A)
        tB = sorted((adj[v] & maskX).bit_count() for v in Sset & B)
        maskS = 0
        for v in S:
            maskS |= 1 << v
        gradosX = sorted((adj[v] & maskS).bit_count() for v in X)
        print(f"m={m}  d={d}  |A|={len(A)} |B|={len(B)}  F=|S|={len(S)}  grado del testigo d'={dp}")
        print(f"   t = d - d' = {d - dp}   (t=0 seria borrado sin tocar la vecindad)")
        print(f"   S se reparte: |S&A|={len(Sset & A)}  |S&B|={len(Sset & B)}"
              f"   (esperado si fuera una clase entera: {len(A)} o {len(B)})")
        print(f"   |N(v)&X| para v en S&A: {collections.Counter(tA).most_common()}")
        print(f"   |N(v)&X| para v en S&B: {collections.Counter(tB).most_common()}")
        print(f"   grados de los borrados hacia S: {collections.Counter(gradosX).most_common()}")
        print(f"   fraccion de la vecindad que se borra: t/d = {(d - dp) / d:.2f}")
        print()


if __name__ == "__main__":
    sys.exit(main())
