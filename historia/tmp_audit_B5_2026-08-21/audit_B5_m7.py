from itertools import combinations
m=7
pairs=list(combinations(range(m),2)); P=len(pairs)
idx={p:i for i,p in enumerate(pairs)}
# subset-masks: for each y-subset, bitmask of the pair-indices inside it
def submasks(y):
    out=[]
    for S in combinations(range(m),y):
        msk=0
        for u,v in combinations(S,2): msk|=1<<idx[(u,v)]
        out.append(msk)
    return out
xor_masks=set()
for k in (0,1):
    for xm in range(1<<m):
        x=[(xm>>i)&1 for i in range(m)]
        msk=0
        for i,(u,v) in enumerate(pairs):
            if x[u]^x[v]^k: msk|=1<<i
        xor_masks.add(msk)
print(f"m={m}: |clase de switching de vacio U K_m| = {len(xor_masks)} (2^m={2**m})")
for y in (3,4,5):
    SM=submasks(y); first=SM[0]; rest=SM[1:]
    tot=0; inclass=0; outclass=0
    for g in range(1<<P):
        p=(g&first).bit_count()&1
        ok=True
        for s in rest:
            if ((g&s).bit_count()&1)!=p: ok=False; break
        if ok:
            tot+=1
            if g in xor_masks: inclass+=1
            else: outclass+=1
    print(f"  y={y} (m>=y+2: {m>=y+2}): #y-deg total={tot:6d} | en clase={inclass} | FUERA de clase={outclass}"
          f" | fraccion de la clase que es y-deg = {inclass}/{len(xor_masks)}")
