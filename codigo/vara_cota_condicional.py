"""La cota por condicionamiento: |E[chi]| <= E_{a,b,q}[ |E[chi1 | a,b,q]| ].
RIGUROSA (chi2 es determinista dado (a,b,q)), y hay que medir cuanto pierde:
si la cota da ~1 es vacua.
Criterio prefijado (C-1): la cota debe ser >= |E[chi]| en TODA celda (si no, hay bug)
                   (C-2): y debe quedar << 1 para ser util. Umbral: <= 0,5.
"""
import itertools
def run(k, w):
    pares = list(itertools.combinations(range(k), 2))
    tot_num = 0.0; tot_den = 0.0
    grupos = {}   # (am,bm,q) -> [suma de g*chi1, suma |g|]
    for E in range(1 << len(pares)):
        deg = [0]*k
        for b,(i,j) in enumerate(pares):
            if E>>b & 1: deg[i]+=1; deg[j]+=1
        sdeg = sum(deg[i] for i in range(w))
        sg = -1.0 if (sdeg & 1) else 1.0
        for am in range(1 << k):
            alpha = bin(am).count("1")
            for bm in range(1 << k):
                beta = bin(bm).count("1")
                for pa in (0,1):
                    for pb in (0,1):
                        q = alpha+pa
                        if beta+pb != q: continue
                        ts=[]; ok=True
                        for i in range(k):
                            ti = q+1-(deg[i]+((am>>i)&1)+((bm>>i)&1))
                            if ti not in (0,1): ok=False; break
                            ts.append(ti)
                        if not ok or sum(ts)+pa+pb != q+1: continue
                        S=[i for i in range(k) if deg[i]+((am>>i)&1)+((bm>>i)&1)==q+1]
                        chi1 = (-1.0)**(len([i for i in S if i<w]) % 2)
                        tot_num += sg; tot_den += 1.0
                        g = grupos.setdefault((am,bm,q), [0.0,0.0])
                        g[0] += chi1; g[1] += 1.0
    real = abs(tot_num)/tot_den
    cota = sum(abs(v[0]) for v in grupos.values())/tot_den
    return real, cota
print(f"{'k':>3} {'w':>3} {'|E[chi]| real':>14} {'cota condicional':>17} {'perdida':>9} {'ok':>4}")
ok_all=True; util=True
for k,w in ((4,2),(5,2),(5,4),(6,2)):
    if w>=k: continue
    r,c = run(k,w)
    ok = c >= r - 1e-12; ok_all &= ok; util &= (c <= 0.5)
    print(f"{k:>3} {w:>3} {r:>14.6f} {c:>17.6f} {c/r if r>0 else float('inf'):>9.1f}x {'OK' if ok else 'BUG':>4}")
print()
print("(C-1) la cota domina en todas:", ok_all)
print("(C-2) la cota queda <= 0,5 en todas:", util, "  <- si es False, la cota es demasiado floja")
