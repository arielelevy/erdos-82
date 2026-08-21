from itertools import combinations
for m in (6,7):
    pairs=list(combinations(range(m),2)); P=len(pairs); idx={p:i for i,p in enumerate(pairs)}
    for y in (4,6):
        if m<y+2: continue
        SM=[]
        for S in combinations(range(m),y):
            msk=0
            for u,v in combinations(S,2): msk|=1<<idx[(u,v)]
            SM.append(msk)
        first,rest=SM[0],SM[1:]
        found=[]
        for g in range(1<<P):
            p=(g&first).bit_count()&1
            if all(((g&s).bit_count()&1)==p for s in rest): found.append(g)
        names=[]
        for g in found:
            if g==0: names.append("VACIO")
            elif g==(1<<P)-1: names.append(f"COMPLETO K_{m}")
            else: names.append(f"otro(mask={g}, {bin(g).count('1')} aristas)")
        print(f"m={m}, y={y}: {len(found)} degenerados -> {names}")
