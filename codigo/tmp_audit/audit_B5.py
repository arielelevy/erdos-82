import itertools, sys
from itertools import combinations

def enum(m):
    pairs = list(combinations(range(m),2))
    P = len(pairs)
    for mask in range(1<<P):
        adj = [[0]*m for _ in range(m)]
        for i,(u,v) in enumerate(pairs):
            if (mask>>i)&1:
                adj[u][v]=adj[v][u]=1
        yield mask, adj

def edges(adj,S):
    return sum(adj[u][v] for u,v in combinations(S,2))

def degen(adj,m,y):
    it = combinations(range(m),y)
    S0 = next(it)
    p = edges(adj,S0)&1
    for S in it:
        if (edges(adj,S)&1)!=p: return False
    return True

def xor_form(adj,m):
    # is A_uv = x_u ^ x_v ^ k ?
    for k in (0,1):
        for xm in range(1<<m):
            x=[(xm>>i)&1 for i in range(m)]
            ok=True
            for u,v in combinations(range(m),2):
                if adj[u][v]!=(x[u]^x[v]^k): ok=False;break
            if ok: return True,k,tuple(x)
    return False,None,None

for m in (6,7):
    # collect all XOR-form graphs (switching class of empty union switching class of K_m)
    xor_masks=set()
    pairs=list(combinations(range(m),2))
    for k in (0,1):
        for xm in range(1<<m):
            x=[(xm>>i)&1 for i in range(m)]
            msk=0
            for i,(u,v) in enumerate(pairs):
                if x[u]^x[v]^k: msk|=1<<i
            xor_masks.add((msk,k))
    masks_only=set(mk for mk,_ in xor_masks)
    print(f"m={m}: |switching class(empty) U switching class(K_m)| = {len(masks_only)}  (2^m={2**m})")
    for y in range(3, m+1):
        tot=0; xor_and_degen=0; degen_not_xor=0
        # count degenerate among ALL graphs
        for mask,adj in enum(m):
            if degen(adj,m,y):
                tot+=1
                if mask in masks_only: xor_and_degen+=1
                else: degen_not_xor+=1
        print(f"  y={y}: #y-degenerados(total) = {tot:6d} | de la clase de switching = {xor_and_degen:6d}"
              f" | degenerados FUERA de la clase = {degen_not_xor} | fraccion clase que es y-deg = {xor_and_degen}/{len(masks_only)}")
    sys.stdout.flush()
