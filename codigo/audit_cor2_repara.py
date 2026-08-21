import itertools, random

def from_edges(m, edges):
    N = [set() for _ in range(m)]
    for a,b in edges:
        N[a].add(b); N[b].add(a)
    return N

def preceq(N, u, v):          # u <= v  :  N(u) subset N[v]  (condicion CORRECTA)
    return N[u] <= (N[v] | {v})

print("=== G) el orden CERRADO no es un orden parcial: transitividad ===")
falla = None; tot = 0; mal = 0
for m in (4,5):
    pares = list(itertools.combinations(range(m),2))
    for mask in range(1 << len(pares)):
        N = from_edges(m, [pares[i] for i in range(len(pares)) if mask>>i & 1])
        for u,v,w in itertools.permutations(range(m),3):
            if preceq(N,u,v) and preceq(N,v,w):
                tot += 1
                if not preceq(N,u,w):
                    mal += 1
                    if falla is None:
                        falla = (m, [pares[i] for i in range(len(pares)) if mask>>i & 1], u,v,w)
print(f"  ternas con u<=v<=w: {tot}   de esas, u<=w FALLA en {mal}")
print("  primer contraejemplo de transitividad (m, aristas, u,v,w):", falla)
print("  => la relacion CERRADA es transitiva (preorden): Mirsky SI aplica sobre ella;")
print("     lo que falla es el otro paso, 'cadena => independiente' (Lema 3)")

print()
print("=== H) tamano del defecto DENTRO de la clase (gnp) ===")
rng = random.Random(7)
for m in (64,128,256,512):
    N = [set() for _ in range(m)]
    for a,b in itertools.combinations(range(m),2):
        if rng.random() < 0.5:
            N[a].add(b); N[b].add(a)
    comp = sum(1 for u,v in itertools.combinations(range(m),2)
               if preceq(N,u,v) or preceq(N,v,u))
    print(f"  gnp m={m}: pares comparables en el orden CERRADO = {comp}"
          f"  (sobre {m*(m-1)//2})")

print()
print("=== I) el defecto es COMPATIBLE con la clase: cuantos gemelos cerrados caben ===")
# t gemelos cerrados adyacentes entre si = clique de tamano t -> sube omega a t.
# Con hom <= 2.5 log2 m se pueden plantar t <= 2.5 log2 m pares. Pero un solo par
# ya rompe Cor.3.2 para ESE par; la pregunta es si rompe la conclusion EXISTENCIAL.
for m in (128, 256, 1024):
    print(f"  m={m}: cap de clique en clase 2.5*log2 m = {2.5*(m.bit_length()-1):.1f}"
          f"  -> pares de gemelos cerrados plantables sin salir de clase: >= 1")
