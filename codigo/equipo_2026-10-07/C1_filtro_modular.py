"""DESVIO en quotients prime: filtro literal de cuatro operaciones."""
import json
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path

def comp(rows):
    mask = (1 << len(rows))-1
    return tuple(mask ^ r ^ (1 << u) for u,r in enumerate(rows))

def union(*blocks):
    out = []
    for block in blocks:
        offset = len(out)
        out.extend(r << offset for r in block)
    return tuple(out)

def induced(rows,vertices):
    return tuple(sum(1 << j for j,v in enumerate(vertices) if rows[u] >> v & 1) for u in vertices)

def components(rows):
    unseen = set(range(len(rows)))
    out = []
    while unseen:
        stack = [unseen.pop()]
        part = []
        while stack:
            u = stack.pop()
            part.append(u)
            nxt = {v for v in unseen if rows[u] >> v & 1}
            unseen.difference_update(nxt)
            stack.extend(nxt)
        out.append(sorted(part))
    return out

def deviation(rows):
    n = len(rows)
    d = [r.bit_count() for r in rows]
    f = [n*x-sum(d) for x in d]
    norm = sum(x*x for x in f)
    if not norm: return Q()
    twiceW = 2*sum(f[u]*f[v] for u in range(n) for v in range(u+1,n) if rows[u] >> v & 1)
    return abs(Q(twiceW,norm)+Q(1,2))

@lru_cache(maxsize=None)
def cores(rows):
    n = len(rows)
    if n < 2: return ()
    parts = components(rows)
    if len(parts) == 1: parts = components(comp(rows))
    if len(parts) > 1:
        return tuple(q for part in parts for q in cores(induced(rows,part)))
    # Connected and co-connected: determine all strong modules literally.
    full = (1 << n)-1
    modules = []
    for s in range(1,full+1):
        if all((r & s) in (0,s) for u,r in enumerate(rows) if not s >> u & 1):
            modules.append(s)
    strong = [s for s in modules if all(not(s&t and s&~t and t&~s) for t in modules)]
    children = [s for s in strong if s != full and not any(s != t and t != full and s&t == s for t in strong)]
    assert sum(s.bit_count() for s in children) == n
    reps = [(s & -s).bit_length()-1 for s in children]
    quotient = induced(rows,reps)
    assert len(quotient) >= 4
    return (quotient,)+tuple(q for s in children
                            for q in cores(induced(rows,[u for u in range(n) if s >> u & 1])))

def phi(rows):
    return max((deviation(q) for q in cores(rows)),default=Q())

def exact_F(rows):
    best = 0
    for s in range(1,1 << len(rows)):
        if s.bit_count() <= best: continue
        ds = [(r&s).bit_count() for u,r in enumerate(rows) if s >> u & 1]
        if min(ds) == max(ds): best = s.bit_count()
    return best

def component_phi(rows):
    return max((deviation(induced(rows,c)) for c in components(rows)),default=Q())

def main():
    witness = (14,13,11,7,32,16)
    failure = {"component_centered_G":str(component_phi(witness)),
               "component_centered_complement":str(component_phi(comp(witness))),
               "modular_G":str(phi(witness)),"modular_complement":str(phi(comp(witness)))}
    assert failure["component_centered_G"] == "0"
    assert failure["component_centered_complement"] != "0"
    graphs = checks = qchecks = 0
    positive = []
    for n in range(1,7):
        edges = [(u,v) for u in range(n) for v in range(u+1,n)]
        for code in range(1 << len(edges)):
            rows = [0]*n
            for j,(u,v) in enumerate(edges):
                if code >> j & 1:
                    rows[u] |= 1 << v
                    rows[v] |= 1 << u
            rows = tuple(rows)
            value = phi(rows)
            join = comp(union(comp(rows),comp(rows)))
            transforms = (union(rows,rows,rows),comp(rows),union(rows,comp(rows)),union(rows,join))
            for transformed in transforms:
                assert phi(transformed) == value
                checks += 1
            F = exact_F(rows)
            for quotient in cores(rows):
                assert exact_F(quotient) <= F
                qchecks += 1
            if value and len(positive)<3: positive.append({"rows":rows,"phi":str(value),"F":F})
            graphs += 1
        print(f"n={n} graphs={1 << len(edges)} four_operations_discrepancies=0",flush=True)
    out = Path("codigo/equipo_2026-10-07/C1_ronda2_resultados/filtro_modular.json")
    out.write_text(json.dumps({"graphs":graphs,"operation_checks":checks,"quotient_F_checks":qchecks,
                              "component_failure":failure,"positive_examples":positive},indent=2),encoding="utf-8")
    print(json.dumps(failure),flush=True)
    print(f"total_graphs={graphs} operation_checks={checks} quotient_F_checks={qchecks} discrepancies=0")

if __name__ == "__main__": main()
