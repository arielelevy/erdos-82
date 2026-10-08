"""PRIMO-RED: hom/ancho modular, perfiles compatibles y F literal."""
import itertools
import json
import math
import random
from pathlib import Path
from C1_filtro_modular import cores, exact_F

def parameters(rows):
    alpha = omega = 0
    for mask in range(1,1 << len(rows)):
        s = mask.bit_count()
        ds = [(r&mask).bit_count() for u,r in enumerate(rows) if mask >> u & 1]
        if max(ds) == 0: alpha = max(alpha,s)
        if min(ds) == s-1: omega = max(omega,s)
    return alpha,omega

def pairs(rows):
    out = {(0,0)}
    for mask in range(1,1 << len(rows)):
        ds = [(r&mask).bit_count() for u,r in enumerate(rows) if mask >> u & 1]
        if min(ds) == max(ds): out.add((mask.bit_count(),ds[0]))
    return out

def substitute(Q,blocks):
    offsets = [0]
    for b in blocks: offsets.append(offsets[-1]+len(b))
    out = [0]*offsets[-1]
    for i,b in enumerate(blocks):
        cross = sum(((1 << len(blocks[j]))-1) << offsets[j]
                    for j in range(len(blocks)) if Q[i] >> j & 1)
        for u,r in enumerate(b): out[offsets[i]+u] = (r << offsets[i]) | cross
    return tuple(out)

def compatible_F(Q,blocks):
    best = 0
    for choice in itertools.product(*(pairs(b) for b in blocks)):
        degrees = [d+sum(choice[j][0] for j in range(len(blocks)) if Q[i] >> j & 1)
                   for i,(s,d) in enumerate(choice) if s]
        if degrees and min(degrees) == max(degrees):
            best = max(best,sum(s for s,d in choice))
    return best

def check(rows):
    n = len(rows)
    qs = cores(tuple(rows))
    width = max(map(len,qs),default=2)
    a,w = parameters(rows)
    F = exact_F(rows)
    exponent = max(1,math.log2(width))
    assert math.log(n) <= exponent*math.log(a*w)+1e-12
    assert n <= (a*w)**max(1,(width-1).bit_length())
    maxq = max(qs,key=len,default=None)
    Fq = exact_F(maxq) if maxq else None
    return {"rows":rows,"n":n,"width":width,"alpha":a,"omega":w,"F":F,"F_Qmax":Fq,
            "ratio":F/Fq if Fq else None,"proper_Q":bool(maxq and len(maxq)<n)}

def main():
    worst = worst_proper = None
    total = 0
    examples = []
    for n in range(1,7):
        es = [(u,v) for u in range(n) for v in range(u+1,n)]
        for code in range(1 << len(es)):
            rows = [0]*n
            for j,(u,v) in enumerate(es):
                if code >> j & 1:
                    rows[u] |= 1 << v
                    rows[v] |= 1 << u
            r = check(tuple(rows))
            if r["ratio"] is not None:
                if worst is None or r["ratio"] < worst["ratio"]: worst = r
                if r["proper_Q"] and (worst_proper is None or r["ratio"] < worst_proper["ratio"]): worst_proper = r
            total += 1
        print(f"exhaustive_n={n} graphs={1 << len(es)} width_hom_discrepancies=0",flush=True)
    rng = random.Random(822500)
    for n in (7,8,9):
        for _ in range(1024):
            rows = [0]*n
            for u in range(n):
                for v in range(u+1,n):
                    if rng.getrandbits(1): rows[u] |= 1 << v; rows[v] |= 1 << u
            r = check(tuple(rows))
            if len(examples)<3: examples.append(r)
            total += 1
        print(f"sampled_n={n} graphs=1024 width_hom_discrepancies=0",flush=True)
    count = 0
    blocks_available = ((0,),(0,0),(2,1))
    for k in (2,3,4):
        es = [(u,v) for u in range(k) for v in range(u+1,k)]
        for code in range(1 << len(es)):
            Q = [0]*k
            for j,(u,v) in enumerate(es):
                if code >> j & 1: Q[u] |= 1 << v; Q[v] |= 1 << u
            for blocks in itertools.product(blocks_available,repeat=k):
                assert compatible_F(Q,blocks) == exact_F(substitute(Q,blocks))
                count += 1
    mixed = substitute((2,1),((0,0),(2,1)))
    assert exact_F(mixed) == 3  # F(Q)*min F(M_i)=4 would be false.
    output = {"graphs":total,"substitution_checks":count,"worst_ratio":worst,
              "worst_proper_ratio":worst_proper,"product_bound_counterexample":{"rows":mixed,"F":3},
              "sample_examples":examples}
    Path("codigo/equipo_2026-10-07/C1_ronda2_resultados/PRIMO_RED.json").write_text(json.dumps(output,indent=2),encoding="utf-8")
    print(json.dumps({"graphs":total,"substitutions":count,"worst_ratio":worst["ratio"],
                      "worst_proper_ratio":worst_proper["ratio"],"discrepancies":0}))

if __name__ == "__main__": main()
