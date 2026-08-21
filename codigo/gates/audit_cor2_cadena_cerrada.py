import itertools, random

def from_edges(m, edges):
    N = [set() for _ in range(m)]
    for a,b in edges:
        N[a].add(b); N[b].add(a)
    return N

def preceq(N,u,v): return N[u] <= (N[v] | {v})

def hom_exacto(N, m):
    w = 0; a = 0
    for k in range(m,0,-1):
        if w == 0:
            for S in itertools.combinations(range(m),k):
                if all(y in N[x] for x,y in itertools.combinations(S,2)): w = k; break
        if a == 0:
            for S in itertools.combinations(range(m),k):
                if all(y not in N[x] for x,y in itertools.combinations(S,2)): a = k; break
        if w and a: break
    return w, a

def max_cadena_cerrada(N, m):
    """cadena = subconjunto totalmente comparable en el preorden cerrado"""
    best = 1
    for k in range(m,1,-1):
        if k <= best: break
        for S in itertools.combinations(range(m),k):
            if all(preceq(N,u,v) or preceq(N,v,u) for u,v in itertools.combinations(S,2)):
                best = k; break
        if best == k: break
    return best

print("=== J) LAS CADENAS DEL ORDEN CERRADO: son homogeneas? (exhaustivo m=5,6) ===")
peor_ratio = None
for m in (5,6):
    pares = list(itertools.combinations(range(m),2))
    peor = (0,None)
    for mask in range(1 << len(pares)):
        edges = [pares[i] for i in range(len(pares)) if mask>>i & 1]
        N = from_edges(m, edges)
        c = max_cadena_cerrada(N, m)
        w,a = hom_exacto(N,m)
        s = max(w,a)
        if c - s > peor[0]:
            peor = (c-s, (m, edges, c, w, a))
    print(f"  m={m}: max(cadena_cerrada - hom) = {peor[0]}   caso: {peor[1]}")

print()
print("=== K) cadena cerrada vs hom, y el caso PARTIDO (clique + independiente) ===")
# construccion: t gemelos cerrados adyacentes (clique) encadenados con t' anidados no
# adyacentes (independiente). Prediccion: cadena = clique-part + indep-part <= w + a <= 2 hom
rng = random.Random(11)
for m in (7,8):
    peor = (0,None)
    for _ in range(4000):
        edges = [e for e in itertools.combinations(range(m),2) if rng.random()<0.5]
        N = from_edges(m, edges)
        c = max_cadena_cerrada(N,m); w,a = hom_exacto(N,m); s=max(w,a)
        if c - s > peor[0]: peor = (c-s,(m,c,w,a,s))
    print(f"  m={m} (4000 sorteos): max(cadena - hom) = {peor[0]}  caso (m,cadena,w,a,hom)={peor[1]}")

print()
print("=== L) test del enunciado REPARADO: cadena_cerrada <= w + a ? ===")
viol = 0; tot = 0
for m in (5,6):
    pares = list(itertools.combinations(range(m),2))
    for mask in range(1 << len(pares)):
        edges = [pares[i] for i in range(len(pares)) if mask>>i & 1]
        N = from_edges(m, edges)
        c = max_cadena_cerrada(N,m); w,a = hom_exacto(N,m)
        tot += 1
        if c > w + a: viol += 1
print(f"  grafos testeados: {tot}   violaciones de 'cadena <= w + a': {viol}")
