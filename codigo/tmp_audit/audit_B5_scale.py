from itertools import combinations
from math import comb
# For a XOR-form graph with part sizes p (x=1) and m-p (x=0) and constant k,
# a y-subset with a vertices from the x=1 part has
#   e(S) = a(y-a)            if k=0  (complete bipartite)
#   e(S) = C(y,2) - a(y-a)   if k=1  (two cliques)
# Degenerate at level y  <=>  a(y-a) mod 2 constant over all ACHIEVABLE a.
print("Chequeo directo sobre la clase de switching (todos los tamanos de parte):")
print(" m  y  #miembros_clase  #y-degenerados   (esperado y impar: todos; y par: 2)")
for m in range(6,15):
    for y in range(3,min(9,m-1)):
        tot=0; deg=0
        for k in (0,1):
            for p in range(m+1):
                # number of labeled graphs with this (p,k): C(m,p), but graphs coincide:
                # complete bipartite with p and m-p is same graph for p and m-p; also
                # p=0/p=m with k=0 gives empty graph, k=1 gives K_m. We count LABELED x-vectors
                # and dedupe by graph below instead. Here just test degeneracy per (p,k).
                As=[a for a in range(max(0,y-(m-p)), min(p,y)+1)]
                par=set()
                for a in As:
                    e = a*(y-a) if k==0 else comb(y,2)-a*(y-a)
                    par.add(e&1)
                nlab = comb(m,p)
                tot+=nlab
                if len(par)==1: deg+=nlab
        # dedupe: each graph counted twice (x and its complement-of-x) -> divide by 2
        print(f"{m:3d} {y:2d} {tot//2:8d}      {deg//2:8d}      {'y impar' if y%2 else 'y PAR'}")
