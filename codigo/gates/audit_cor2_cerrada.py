import itertools, random

def classes_w2(N, m, v1, v2):
    """C_c segun Lema 1: u en V sin {v1,v2}, c = (1[u~v1], 1[u~v2])."""
    C = {(0,0):[], (0,1):[], (1,0):[], (1,1):[]}
    for u in range(m):
        if u in (v1, v2): continue
        C[(1 if u in N[v1] else 0, 1 if u in N[v2] else 0)].append(u)
    return C

def from_edges(m, edges):
    N = [set() for _ in range(m)]
    for a,b in edges:
        N[a].add(b); N[b].add(a)
    return N

print("=== A) CONTRAEJEMPLO DEL REFEREE: m=5, aristas {01,02,12} ===")
m = 5; N = from_edges(m, [(0,1),(0,2),(1,2)])
v1, v2 = 0, 1
C = classes_w2(N, m, v1, v2)
print("N(0) =", sorted(N[0]), " N(1) =", sorted(N[1]))
print("C_(1,0) =", C[(1,0)], "   C_(0,1) =", C[(0,1)])
print("N(0) subset N(1)?", N[0] <= N[1], "   N(1) subset N(0)?", N[1] <= N[0])
print("=> orden ABIERTO: incomparables =", (not N[0] <= N[1]) and (not N[1] <= N[0]))
print("=> singuletes vacios (degeneracion total) =", C[(1,0)]==[] and C[(0,1)]==[])
Nc0 = N[0] | {0}; Nc1 = N[1] | {1}
print("N(0) subset N[1]?", N[0] <= Nc1, "   N(1) subset N[0]?", N[1] <= Nc0)

print()
print("=== B) EXHAUSTIVO: cual es la condicion CORRECTA para C_singulete = vacio? ===")
# hipotesis A (Cor.2 tal como esta escrito): C_{e1}=vacio  <=>  N(v1) subset N(v2)   [abierta]
# hipotesis B (referee):                     C_{e1}=vacio  <=>  N(v1) subset N[v2]   [cerrada]
falla_A = 0; falla_B = 0; total = 0; ejemplos = []
for m in (4,5,6):
    pares_idx = list(itertools.combinations(range(m),2))
    for mask in range(1 << len(pares_idx)):
        edges = [pares_idx[i] for i in range(len(pares_idx)) if mask >> i & 1]
        N = from_edges(m, edges)
        for v1, v2 in itertools.permutations(range(m), 2):
            C = classes_w2(N, m, v1, v2)
            vacio = (len(C[(1,0)]) == 0)
            A = N[v1] <= N[v2]
            B = N[v1] <= (N[v2] | {v2})
            total += 1
            if vacio != A:
                falla_A += 1
                if len(ejemplos) < 3: ejemplos.append((m, sorted(edges), v1, v2))
            if vacio != B: falla_B += 1
print("configuraciones (m=4,5,6 x todos los grafos x pares ordenados):", total)
print("fallas de la condicion ABIERTA  (Cor.2 como esta escrito):", falla_A)
print("fallas de la condicion CERRADA  (referee):                 ", falla_B)
print("primeros contraejemplos de la abierta:", ejemplos)

print()
print("=== C) LA ANTICADENA DE COR.3.2 PUEDE FALLAR COR.2: exhaustivo ===")
# Mirsky sobre el orden ABIERTO de contencion de vecindades -> anticadena W.
# Pregunta: existe W anticadena (orden abierto) con un par cuyo singulete es vacio?
def es_anticadena_abierta(N, W):
    for u,v in itertools.combinations(W,2):
        if N[u] <= N[v] or N[v] <= N[u]: return False
    return True

peor = None
for m in (4,5,6):
    pares_idx = list(itertools.combinations(range(m),2))
    for mask in range(1 << len(pares_idx)):
        edges = [pares_idx[i] for i in range(len(pares_idx)) if mask >> i & 1]
        N = from_edges(m, edges)
        # anticadena maxima segun el orden abierto
        best = []
        for k in range(m, 1, -1):
            found = None
            for W in itertools.combinations(range(m), k):
                if es_anticadena_abierta(N, W): found = list(W); break
            if found: best = found; break
        if len(best) < 2: continue
        malos = 0
        for u,v in itertools.combinations(best,2):
            C = classes_w2(N, m, u, v)
            if len(C[(1,0)])==0 or len(C[(0,1)])==0: malos += 1
        tot = len(best)*(len(best)-1)//2
        if malos == tot and tot >= 3:
            if peor is None or len(best) > len(peor[3]):
                peor = (m, sorted(edges), tot, best)
print("caso donde TODOS los pares de la anticadena maxima violan Cor.2:")
print("  m, aristas, #pares, W =", peor)

print()
print("=== D) K_m: la anticadena es TODO el grafo y ningun par cumple Cor.2 ===")
for m in (6, 8):
    N = from_edges(m, list(itertools.combinations(range(m),2)))
    W = list(range(m))
    print(f"  m={m}: anticadena abierta completa? {es_anticadena_abierta(N,W)}",
          " pares con singulete vacio:",
          sum(1 for u,v in itertools.combinations(W,2)
              if len(classes_w2(N,m,u,v)[(1,0)])==0),
          "/", m*(m-1)//2)

print()
print("=== E) OCURRE DENTRO DE LA CLASE? hosts C-Ramsey aleatorios ===")
rng = random.Random(20260821)
for m in (64, 128, 256):
    N = [set() for _ in range(m)]
    for a,b in itertools.combinations(range(m),2):
        if rng.random() < 0.5:
            N[a].add(b); N[b].add(a)
    inc_abierta_pero_vacio = 0
    cadenas = 0
    for u,v in itertools.combinations(range(m),2):
        C = classes_w2(N, m, u, v)
        vac = (len(C[(1,0)])==0 or len(C[(0,1)])==0)
        nest = (N[u] <= N[v]) or (N[v] <= N[u])
        if nest: cadenas += 1
        if vac and not nest: inc_abierta_pero_vacio += 1
    print(f"  gnp m={m}: pares anidados(abierto)={cadenas}"
          f"  pares incomparables CON singulete vacio={inc_abierta_pero_vacio}")

print()
print("=== F) UN C-RAMSEY CON EL DEFECTO PLANTADO (gemelo CERRADO adyacente) ===")
m = 128
N = [set() for _ in range(m)]
for a,b in itertools.combinations(range(m-1),2):
    if rng.random() < 0.5:
        N[a].add(b); N[b].add(a)
# vertice m-1 = gemelo CERRADO adyacente de 0: N[m-1] = N[0] u {0} menos si mismo
for w in list(N[0]):
    N[m-1].add(w); N[w].add(m-1)
N[m-1].add(0); N[0].add(m-1)
u, v = 0, m-1
C = classes_w2(N, m, u, v)
print("  |C_(1,0)| =", len(C[(1,0)]), " |C_(0,1)| =", len(C[(0,1)]),
      " |C_(1,1)| =", len(C[(1,1)]), " |C_(0,0)| =", len(C[(0,0)]))
print("  N(u) subset N(v)?", N[u] <= N[v], " N(v) subset N(u)?", N[v] <= N[u],
      " => incomparables en el orden ABIERTO:", not (N[u]<=N[v] or N[v]<=N[u]))
print("  u ~ v?", v in N[u], "  clique de gemelos cerrados = tamano 2 (no sube hom)")
# greedy hom rapido para constatar que sigue en clase (indicativo, no certificado)
def greedy_clique(N, m, reps, rng):
    best = 0
    for _ in range(reps):
        order = list(range(m)); rng.shuffle(order)
        S = []
        for x in order:
            if all(y in N[x] for y in S): S.append(x)
        best = max(best, len(S))
    return best
def greedy_ind(N, m, reps, rng):
    best = 0
    for _ in range(reps):
        order = list(range(m)); rng.shuffle(order)
        S = []
        for x in order:
            if all(y not in N[x] for y in S): S.append(x)
        best = max(best, len(S))
    return best
w_ = greedy_clique(N, m, 400, rng); a_ = greedy_ind(N, m, 400, rng)
print(f"  hom_greedy = max({w_},{a_}) = {max(w_,a_)}   (2*log2(128) = 14; greedy SUBESTIMA)")
