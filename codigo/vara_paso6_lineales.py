"""SEGUNDA CANCELACION, v2: una sola pasada tabulando N por secuencia de grados.
Criterio prefijado: dispersion relativa max DENTRO de grupo, agrupando por (L1), (L1,L2),
(L1,L2,L3), y -- control imprescindible -- el TAMANO MEDIO de grupo. Un grupo de tamaño 1
tiene dispersion 0 por trivialidad y NO cuenta como evidencia.
"""
import itertools
from collections import defaultdict

def tabla_N(k):
    pares = list(itertools.combinations(range(k), 2))
    T = defaultdict(int)
    for E in range(1 << len(pares)):
        deg = [0]*k
        for b,(i,j) in enumerate(pares):
            if E>>b & 1: deg[i]+=1; deg[j]+=1
        T[tuple(deg)] += 1
    return T

def analizar(k, c, s, T):
    filas = []
    for S in itertools.combinations(range(k), s):
        d = tuple(c[i] + (1 if i in S else 0) for i in range(k))
        N = T.get(d, 0)
        if N == 0: continue
        filas.append((S, N))
    out = {}
    for claves in ((1,), (1,2), (1,2,3)):
        g = defaultdict(list)
        for S, N in filas:
            g[tuple(sum(c[i]**p for i in S) for p in claves)].append(N)
        peor = 0.0; multi = [v for v in g.values() if len(v) > 1]
        for v in multi:
            peor = max(peor, (max(v)-min(v))/max(v))
        tam = (sum(len(v) for v in multi)/len(multi)) if multi else 0.0
        out[claves] = (peor, len(g), tam, len(multi))
    return out, len(filas)

print(f"{'k':>3} {'c':>20} {'s':>3} {'#S':>4} | "
      f"{'L1: disp / #gr / tam':>22} | {'L1,L2':>22} | {'L1,L2,L3':>22}")
for k in (6, 7):
    T = tabla_N(k)
    casos = {6: [((1,2,2,3,3,3),2), ((1,1,2,2,3,3),2), ((0,1,2,3,4,4),3)],
             7: [((2,2,3,3,3,4,4),3), ((1,2,2,3,3,4,4),3), ((1,1,2,3,3,4,4),3),
                 ((0,1,2,3,4,5,5),3)]}[k]
    for c, s in casos:
        out, nS = analizar(k, c, s, T)
        cel = []
        for claves in ((1,), (1,2), (1,2,3)):
            p, ng, tam, nm = out[claves]
            cel.append(f"{p*100:>6.2f}% /{ng:>3} /{tam:>4.1f}")
        print(f"{k:>3} {str(c):>20} {s:>3} {nS:>4} | {cel[0]:>22} | {cel[1]:>22} | {cel[2]:>22}")
print()
print("lectura: 'disp / #grupos / tamaño medio de los grupos con mas de un S'")
print("⚠ tamaño medio ~1 ⟹ la dispersion 0 es TRIVIAL y la celda no es evidencia.")
