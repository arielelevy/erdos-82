"""Selector simetrizado en quotients prime; extractor por cierre de pares.

No usa el extractor C1. El cierre añade todo vértice que distingue miembros
del conjunto, por lo que devuelve el menor módulo que contiene cada par.
Un nodo conexo y coconexo se particiona por sus módulos propios maximales.
Contraste literal independiente por subconjuntos sólo hasta n=5.
"""
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
from C3_selector_modelos import complement, corpus, join, selector, union


def induced(rows, vertices):
    return [sum(1 << j for j, v in enumerate(vertices) if rows[u] & (1 << v))
            for u in vertices]


def components(rows):
    remaining, output = set(range(len(rows))), []
    while remaining:
        found, todo = set(), [min(remaining)]
        while todo:
            u = todo.pop()
            if u in found:
                continue
            found.add(u)
            todo.extend(v for v in remaining-found if rows[u] & (1<<v))
        remaining -= found
        output.append(sorted(found))
    return output


def closure(rows, u, v):
    mask = (1<<u) | (1<<v)
    while True:
        new = mask
        for x, row in enumerate(rows):
            if not mask & (1<<x) and 0 < (row & mask).bit_count() < mask.bit_count():
                new |= 1<<x
        if new == mask:
            return mask
        mask = new


def prime_children(rows):
    n, full = len(rows), (1<<len(rows))-1
    groups = [{u} for u in range(n)]
    for u, v in itertools.combinations(range(n), 2):
        if closure(rows, u, v) == full:
            continue
        touching = [g for g in groups if u in g or v in g]
        merged = set().union(*touching)
        groups = [g for g in groups if g not in touching] + [merged]
    if len(groups) < 4:
        raise ValueError("Partición prime inválida en nodo conexo y coconexo")
    return sorted((sorted(g) for g in groups), key=lambda g: g[0])


def quotients(rows):
    if len(rows) <= 1:
        return []
    parts = components(rows)
    if len(parts) == 1:
        parts = components(complement(rows))
    if len(parts) > 1:
        return [q for p in parts for q in quotients(induced(rows, p))]
    parts = prime_children(rows)
    representatives = [p[0] for p in parts]
    q = induced(rows, representatives)
    for i, part in enumerate(parts):
        for j, other in enumerate(parts):
            if i == j:
                continue
            expected = bool(q[i] & (1<<j))
            assert all(bool(rows[u] & (1<<v)) == expected for u in part for v in other)
    assert all(closure(q,u,v) == (1<<len(q))-1
               for u,v in itertools.combinations(range(len(q)),2))
    return [q] + [child for p in parts for child in quotients(induced(rows,p))]


def sigma_sym(rows):
    value = selector(rows)
    if value["estado"] == "regular":
        return None
    t = max(abs(value["lambda"]), abs(value["lambda"]+1))/value["s"]
    return (t-value["R"]/value["s"]**2)/max(F(1), t)


def profile(rows):
    qs = quotients(rows)
    values = [sigma_sym(q) for q in qs]
    return {"quotient_orders": sorted(map(len, qs)),
            "nonregular_scores": [v for v in values if v is not None],
            "regular_quotient_orders": [len(q) for q,v in zip(qs,values) if v is None],
            "Psi": max([F(0)] + [v for v in values if v is not None])}


def literal_prime(rows):
    n = len(rows)
    for mask in range(1,1<<n):
        if not 2 <= mask.bit_count() < n:
            continue
        if all((row & mask).bit_count() in (0,mask.bit_count())
               for u,row in enumerate(rows) if not mask & (1<<u)):
            return False
    return True


def small_checks():
    count = 0
    for n in range(1,6):
        edges = list(itertools.combinations(range(n),2))
        for mask in range(1<<len(edges)):
            rows = [0]*n
            for i,(u,v) in enumerate(edges):
                if mask & (1<<i):
                    rows[u] |= 1<<v
                    rows[v] |= 1<<u
            if n >= 4:
                assert literal_prime(rows) == all(closure(rows,u,v) == (1<<n)-1
                           for u,v in edges)
            base = profile(rows)
            for graph in (union(rows,rows), complement(rows),
                          union(rows,complement(rows)), union(rows,join(rows,rows))):
                assert profile(graph)["Psi"] == base["Psi"]
            count += 1
    return count


def main():
    checked = small_checks()
    manifest = corpus(Path("O2_extremales"))
    from C3_selector_modelos import read_graph
    output = []
    for item in manifest:
        rows = read_graph(Path("O2_extremales")/item["archivo"],item["selector"]["n"])
        base = profile(rows)
        for graph in (union(rows,rows), complement(rows),
                      union(rows,complement(rows)), union(rows,join(rows,rows))):
            assert profile(graph)["Psi"] == base["Psi"]
        output.append({"archivo": item["archivo"], **base})
        print(item["archivo"], base, flush=True)
    Path("C3_pruebas/resultados/selector_primo.json").write_text(
        json.dumps({"small_bases": checked, "operaciones_por_base": 4,
                    "corpus": output, "sin_gate": True},default=str,indent=2),encoding="utf-8")
    print("Bases chicas",checked,"corpus",len(output),"identidades satisfechas",flush=True)


if __name__ == "__main__":
    main()
