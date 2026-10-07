"""Contraste propio de fibras pesadas, sin importar instrumentos C3."""
import json
from fractions import Fraction as Q
from pathlib import Path

def inspect(rows):
    n = len(rows)
    d = [r.bit_count() for r in rows]
    mean = Q(sum(d), n)
    f = [Q(x) - mean for x in d]
    q = [sum((f[v] for v in range(n) if rows[u] >> v & 1), Q()) for u in range(n)]
    fibers = {}
    local = [{} for _ in rows]
    for u in range(n):
        for v in range(u + 1, n):
            if rows[u] >> v & 1:
                b = rows[u] ^ rows[v]
                rec = fibers.setdefault(b, [0, Q()])
                rec[0] += 1
                rec[1] += f[u] * f[v]
                local[u][b] = local[u].get(b, Q()) + f[v]
                local[v][b] = local[v].get(b, Q()) + f[u]
    assert all(sum(x.values(), Q()) == y for x, y in zip(local, q))
    weighted = sum((x[1] for x in fibers.values()), Q())
    assert 2 * weighted == sum((x*y for x, y in zip(f, q)), Q())
    M = [sum((rows[u] ^ rows[v]).bit_count() for v in range(n)) for u in range(n)]
    cov = sum((f[u]*M[u] for u in range(n)), Q())
    variance = sum((x*x for x in f), Q())
    assert cov == (n-2*mean)*variance - 4*weighted
    e = sum(d)//2
    bsize = 2
    newmean = Q(sum(d), n+bsize)  # injerto de dos aislados
    delta = newmean-mean
    shifted = sum(((f[u]-delta)*(f[v]-delta)
                   for u in range(n) for v in range(u+1,n)
                   if rows[u] >> v & 1), Q())
    assert shifted == weighted-delta*variance+delta*delta*e
    return {"weighted_edge_sum": str(weighted), "f_A_f": str(2*weighted),
            "covariance": str(cov), "q": list(map(str,q)),
            "fiber_energy": sum(x[0]**2 for x in fibers.values()),
            "weighted_after_two_isolates": str(shifted),
            "fibers": {str(b): [c,str(w)] for b,(c,w) in fibers.items()}}

def main():
    examples = [inspect(r) for r in ([14,13,11,7,32,16], [28,44,11,7,1,2])]
    assert [x["f_A_f"] for x in examples] == ["80/9", "8/9"]
    count = 0
    for n in range(1,7):
        pairs = [(u,v) for u in range(n) for v in range(u+1,n)]
        for code in range(1 << len(pairs)):
            rows = [0]*n
            for j,(u,v) in enumerate(pairs):
                if code >> j & 1:
                    rows[u] |= 1 << v
                    rows[v] |= 1 << u
            inspect(rows)
            count += 1
    out = Path("codigo/equipo_2026-10-07/C1_ronda2_resultados")
    out.mkdir(exist_ok=True)
    (out/"fibras_grados.json").write_text(json.dumps({"graphs":count,"examples":examples},indent=2), encoding="utf-8")
    print(f"graphs={count} weighted/local/covariance/graft identity discrepancies=0")
    for x in examples:
        print(json.dumps(x))

if __name__ == "__main__":
    main()
