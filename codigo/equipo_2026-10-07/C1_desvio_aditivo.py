"""DESVIO: simetría y varianza externa exactas; grados realizados por muestras."""
import json
import random
from fractions import Fraction as Q
from pathlib import Path

def stats(n,edges):
    d = [0]*n
    v = [2*i-(n-1) for i in range(n)]
    Wv = 0
    for u,w in edges:
        d[u] += 1
        d[w] += 1
        Wv += v[u]*v[w]
    z = [n*x-sum(d) for x in d]
    normz = sum(x*x for x in z)
    Wz = sum(z[u]*z[w] for u,w in edges)
    external = Q(2*Wv,sum(x*x for x in v))+Q(1,2)
    actual = Q(2*Wz,normz)+Q(1,2) if normz else None
    return external,actual

def variance(n):
    v = [2*i-(n-1) for i in range(n)]
    num = sum(v[u]**2*v[w]**2*((4*n)**2-(v[u]+v[w])**2)
              for u in range(n) for w in range(u+1,n))
    return Q(num,16*n*n*sum(x*x for x in v)**2)

def controls():
    n = 4
    pairs = [(u,w) for u in range(n) for w in range(u+1,n)]
    v = [2*i-(n-1) for i in range(n)]
    ps = [Q(4*n+v[u]+v[w],8*n) for u,w in pairs]
    mass = Q()
    mean = Q()
    second = Q()
    actual_mean = Q()
    for mask in range(1 << len(pairs)):
        edges = {p for j,p in enumerate(pairs) if mask >> j & 1}
        prob = Q(1)
        for j,p in enumerate(ps): prob *= p if mask >> j & 1 else 1-p
        x,y = stats(n,edges)
        reflected_complement = {(n-1-w,n-1-u) for u,w in set(pairs)-edges}
        xx,yy = stats(n,reflected_complement)
        assert xx == -x and (y is None and yy is None or y is not None and yy == -y)
        mass += prob
        mean += prob*x
        second += prob*x*x
        actual_mean += prob*(y if y is not None else 0)
    assert mass == 1 and mean == actual_mean == 0 and second == variance(n)
    return {"graphs":64,"external_mean":str(mean),"external_variance":str(second),
            "actual_mean_regular_defined_zero":str(actual_mean)}

def main():
    control = controls()
    rng = random.Random(8223001)
    summaries = []
    for n in (32,64,128,256):
        external = []
        actual = []
        for _ in range(128):
            v = [2*i-(n-1) for i in range(n)]
            edges = {(u,w) for u in range(n) for w in range(u+1,n)
                     if rng.randrange(8*n) < 4*n+v[u]+v[w]}
            x,y = stats(n,edges)
            assert y is not None
            external.append(float(x))
            actual.append(float(y))
        def summary(xs):
            mean = sum(xs)/len(xs)
            return {"mean":mean,"variance":sum((x-mean)**2 for x in xs)/len(xs),
                    "abs_ge_half":sum(abs(x)>=.5 for x in xs),"samples":len(xs)}
        record = {"n":n,"external_variance_exact":str(variance(n)),
                  "external":summary(external),"actual_degrees":summary(actual)}
        summaries.append(record)
        print(json.dumps(record),flush=True)
    out = Path("codigo/equipo_2026-10-07/C1_ronda2_resultados/desvio_aditivo.json")
    out.write_text(json.dumps({"control":control,"seed":8223001,
                              "variance_limit":"37/80","samples":summaries},indent=2),encoding="utf-8")
    print("controls=64 exact probability/moments/symmetry discrepancies=0; F not measured.")

if __name__ == "__main__": main()
