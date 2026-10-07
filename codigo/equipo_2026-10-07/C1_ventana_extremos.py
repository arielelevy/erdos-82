"""Recupera extremos de RN de la nota de agosto y certifica F literalmente."""
import json
import math
from fractions import Fraction as Q
from pathlib import Path

def exact_F(rows):
    best = 0
    witness = 0
    for mask in range(1, 1 << len(rows)):
        size = mask.bit_count()
        if size <= best:
            continue
        degrees = [(r & mask).bit_count() for u,r in enumerate(rows) if mask >> u & 1]
        if min(degrees) == max(degrees):
            best, witness = size, mask
    return best, witness

def graph(k,pairs,mask):
    rows = [0]*k
    for j,(u,v) in enumerate(pairs):
        if mask >> j & 1:
            rows[u] |= 1 << v
            rows[v] |= 1 << u
    F,witness = exact_F(rows)
    d = [r.bit_count() for r in rows]
    f = [Q(x)-Q(sum(d),k) for x in d]
    t = [Q(2*i,k-1)-1 for i in range(k)]
    def ratio(v):
        norm = sum(x*x for x in v)
        W = sum((v[u]*v[w] for j,(u,w) in enumerate(pairs) if mask >> j & 1),Q())
        return {"sum_edges":str(W),"norm2":str(norm),"ratio":str(W/norm) if norm else None}
    return {"mask":mask,"rows":rows,"degrees":d,"F":F,"regular_witness":witness,
            "degree_centered":ratio(f),"kernel_profile":ratio(t)}

def run(k,L,q):
    pairs = [(u,v) for u in range(k) for v in range(u+1,k)]
    f = [L/math.sqrt(k)/2*(2*i/(k-1)-1) for i in range(k)]
    ps = [q+(f[u]+f[v])/2 for u,v in pairs]
    assert all(0 < p < 1 for p in ps)
    off = [math.log((1-p)/(1-q)) for p in ps]
    delta = [math.log(p/q)-x for p,x in zip(ps,off)]
    lr = sum(off)
    deg = [0]*k
    fibers = {}
    mask = 0
    for step in range(1 << len(pairs)):
        if step:
            newmask = step ^ (step >> 1)
            bit = (mask ^ newmask).bit_length()-1
            sign = 1 if newmask >> bit & 1 else -1
            u,v = pairs[bit]
            deg[u] += sign
            deg[v] += sign
            lr += sign*delta[bit]
            mask = newmask
        key = tuple(deg)
        rec = fibers.get(key)
        if rec is None:
            fibers[key] = [lr,lr,mask,mask]
        else:
            if lr < rec[0]: rec[0],rec[2] = lr,mask
            if lr > rec[1]: rec[1],rec[3] = lr,mask
    key,rec = max(fibers.items(),key=lambda item:item[1][1]-item[1][0])
    ends = [graph(k,pairs,m) for m in rec[2:]]
    assert all(tuple(x["degrees"]) == key for x in ends)
    # Direct likelihood recomputation checks Gray updates at the selected extremes.
    direct = [sum(math.log(ps[j]/q) if x["mask"] >> j & 1 else off[j]
                  for j in range(len(pairs))) for x in ends]
    assert abs((direct[1]-direct[0])-(rec[1]-rec[0])) < 1e-7
    return {"k":k,"L":L,"q":q,"graphs":1 << len(pairs),"fibers":len(fibers),
            "amplitude":direct[1]-direct[0],"extremes":ends}

def main():
    assert exact_F([14,13,11,7,32,16])[0] == 4
    assert exact_F([28,44,11,7,1,2])[0] == 4
    results = []
    for k in (5,6,7):
        for L in (.5,1,1.5):
            r = run(k,L,.5)
            results.append(r)
            print(k,L,r["amplitude"],"F",[x["F"] for x in r["extremes"]],flush=True)
    out = Path("codigo/equipo_2026-10-07/C1_ronda2_resultados/ventana_extremos.json")
    out.write_text(json.dumps(results,indent=2),encoding="utf-8")
    print("Exact F certified for 18 selected endpoints; no asymptotic restriction inferred.")

if __name__ == "__main__": main()
