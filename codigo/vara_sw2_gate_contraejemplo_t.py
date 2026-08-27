# Contraejemplo al Teorema (SW-2 tipico) TAL COMO ESTA ENUNCIADO en §2 de
# vara_sw2_probado_2026-08-27.md (sin hipotesis sobre t = |S0|).
#
# Construccion: r = 18, anclas v1,v2; D = clique de d=6, ambos anclas ~ D y v1~v2;
# X = 10 vertices con grafo 7-regular (complemento de un 2-regular), sin aristas D-X.
# S0 = {v1,v2} u D  (t = d+2 = 8 ~ q_bar), H = G[S0] completo.
# Ventanas: gamma_u = 7 para todo u (banda angosta EXACTA: eps=0, W vacio),
# q_bar = 7, eps0 = 1/3: eps0*r = 6 <= 7 <= (1-eps0)*r = 12. OK.
# Conteo global de altos: 0 (todos deg = gamma_u = 7), fijo.
#
# En la sub-fibra: filas de v1,v2 fijas => N1 = N2 = D; G[S0] = H fija TODAS las
# aristas internas de D => sigma = 2 e(D,D) = d(d-1) = sigma_max PARA TODO G en V.
# La parte X es LIBRE (cualquier 7-regular en 10 vertices, mas variantes con
# aristas D-X estan excluidas por ventana? no: e(x,X) subiria deg(x) a 8 = gamma+1,
# permitido pero cambia el conteo de altos => tomamos la sub-clase sin D-X; alcanza
# mostrar |V| >= 2 con sigma = sigma_max en ambos).
#
# => #{G : sigma >= (1-delta) sigma_max} = |V| > e^{-c delta q^2} |V|. FALSO el teorema.

import itertools

def build(x_edges_2reg):
    # vertices: 0,1 anclas; 2..7 = D; 8..17 = X
    V = list(range(18))
    D = list(range(2, 8))
    X = list(range(8, 18))
    E = set()
    E.add((0, 1))
    for x in D:
        E.add((0, x)); E.add((1, x))
    for a, b in itertools.combinations(D, 2):
        E.add((a, b))
    # X: complemento del 2-regular dado
    tworeg = set(x_edges_2reg)
    for a, b in itertools.combinations(X, 2):
        if (a, b) not in tworeg and (b, a) not in tworeg:
            E.add((a, b))
    return V, D, X, E

def deg(E, v):
    return sum(1 for e in E if v in e)

# dos 2-regulares distintos en X: C10, y dos C5
C10 = [(8+i, 8+(i+1) % 10) for i in range(10)]
C5a = [(8+i, 8+(i+1) % 5) for i in range(5)]
C5b = [(13+i, 13+(i+1) % 5) for i in range(5)]
G1 = build(C10)
G2 = build(C5a + C5b)

for name, (V, D, X, E) in (("G1", G1), ("G2", G2)):
    degs = {v: deg(E, v) for v in V}
    assert all(d == 7 for d in degs.values()), degs  # todos deg = gamma_u = 7, ventana {7,8}, altos = 0
    N1 = sorted(v for v in V if v != 1 and ((0, v) in E or (v, 0) in E))
    N2 = sorted(v for v in V if v != 0 and ((1, v) in E or (v, 1) in E))
    assert N1 == N2 == D
    # sigma: pares ORDENADOS (x,y) en N1 x N2, x != y, adyacentes
    sigma = sum(1 for x in N1 for y in N2 if x != y and ((x, y) in E or (y, x) in E))
    sigma_max = len(N1) * len(N2) - len(set(N1) & set(N2))
    print(name, "degs OK; sigma =", sigma, "sigma_max =", sigma_max, "=> en el tope:", sigma == sigma_max)

# misma sub-fibra: filas de v1,v2 identicas, G[S0] identico (S0 = {0,1} u D), ventanas y
# conteo de altos identicos, y G1 != G2  => |V| >= 2 y TODA la sub-fibra esta en sigma_max.
S0 = list(range(0, 8))
E1 = {tuple(sorted(e)) for e in G1[3] if e[0] in S0 and e[1] in S0}
E2 = {tuple(sorted(e)) for e in G2[3] if e[0] in S0 and e[1] in S0}
assert E1 == E2
assert {tuple(sorted(e)) for e in G1[3]} != {tuple(sorted(e)) for e in G2[3]}
print("Sub-fibra comun verificada; G1 != G2; LHS/|V| = 1 (no hay decaimiento e^{-c delta q^2}).")
