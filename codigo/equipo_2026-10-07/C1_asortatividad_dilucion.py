"""Criterio prefijado: F(X)<=6F(H), R(X)>=n/12-1/4, también complemento."""
import json
import random
from fractions import Fraction as Q
from pathlib import Path

def complement(rows):
    full = (1 << len(rows))-1
    return [full ^ r ^ (1 << u) for u,r in enumerate(rows)]

def union(*blocks):
    out = []
    for rows in blocks:
        offset = len(out)
        out.extend(r << offset for r in rows)
    return out

def regular_pairs(rows):
    pairs = {(0,0)}
    for mask in range(1,1 << len(rows)):
        ds = [(r & mask).bit_count() for u,r in enumerate(rows) if mask >> u & 1]
        if min(ds) == max(ds): pairs.add((mask.bit_count(),ds[0]))
    return pairs

def three_copies(pairs):
    out = {(0,0)}
    for d in {d for s,d in pairs if s}:
        sizes = {0} | {s for s,dd in pairs if dd == d}
        out.update((x+y+z,d) for x in sizes for y in sizes for z in sizes if x+y+z)
    return out

def max_profile(pairs):
    out = {}
    for s,d in pairs:
        if s: out[d] = max(s,out.get(d,0))
    return out

def assort(rows):
    n = len(rows)
    d = [r.bit_count() for r in rows]
    a = Q(sum(d),n)
    f = [Q(x)-a for x in d]
    norm = sum(x*x for x in f)
    W = sum((f[u]*f[v] for u in range(n) for v in range(u+1,n) if rows[u] >> v & 1),Q())
    return W,norm,W/norm if norm else None

def check(H,literal=False):
    n = len(H)
    pairs = regular_pairs(H)
    FH = max(s for s,d in pairs)
    dpairs = three_copies(pairs)
    cpairs = {(s,s-1-d) for s,d in dpairs if s}
    pd,pc = max_profile(dpairs),max_profile(cpairs)
    FX = max(pd.get(d,0)+pc.get(d,0) for d in set(pd)|set(pc))
    D = union(H,H,H)
    X = union(D,complement(D))
    W,norm,R = assort(X)
    Wc,normc,Rc = assort(complement(X))
    t = [Q(r.bit_count())-Q(len(D)-1,2) for r in D]
    exact = (sum(t)**2-sum(x*x for x in t))/2
    assert W == exact and norm == 2*sum(x*x for x in t)
    assert R >= Q(n,12)-Q(1,4)
    assert Rc == -Q(1,2)-R and normc == norm
    assert FX <= 6*FH
    if literal:
        assert dpairs == regular_pairs(D)
        assert FX == max(s for s,d in regular_pairs(X))
        assert FX == max(s for s,d in regular_pairs(complement(X)))
    return {"base_rows":H,"n_base":n,"n_X":len(X),"F_base":FH,"F_X_exact":FX,
            "signed_R_X":str(R),"signed_R_complement":str(Rc),
            "literal_X_check":literal}

def main():
    cases = []
    for n in range(1,7):
        edges = [(u,v) for u in range(n) for v in range(u+1,n)]
        for code in range(1 << len(edges)):
            rows = [0]*n
            for j,(u,v) in enumerate(edges):
                if code >> j & 1:
                    rows[u] |= 1 << v
                    rows[v] |= 1 << u
            # Whole X verification for n<=2; exact compositional certificate beyond.
            result = check(rows,n<=2)
            if code in (0,(1 << len(edges))-1): cases.append(result)
        print(f"base_n={n} graphs={1 << len(edges)} discrepancies=0",flush=True)
    rng = random.Random(820710)
    for n in (8,12):
        for _ in range(8):
            rows = [0]*n
            for u in range(n):
                for v in range(u+1,n):
                    if rng.getrandbits(1):
                        rows[u] |= 1 << v
                        rows[v] |= 1 << u
            cases.append(check(rows))
    out = Path("codigo/equipo_2026-10-07/C1_ronda2_resultados/asortatividad_dilucion.json")
    out.write_text(json.dumps({"exhaustive_base_graphs":33867,"random_bases":16,"cases":cases},indent=2),encoding="utf-8")
    print("All fixed criteria satisfied; this is not a fixed-L asymptotic counterexample.")

if __name__ == "__main__": main()
