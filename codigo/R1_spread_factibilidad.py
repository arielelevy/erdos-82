"""El costo de la FACTIBILIDAD del ultimo paso del switching: P(spread(S) <= s).

Por el lema de sumas de columna (R1_kswap_columnas §1), un k-swap puede aterrizar en un
conjunto regular solo si spread(S\\V) <= k. Este script mide el exponente por vertice
    f_s(y)  =  log(1/P(spread(S) <= s)) / y
sobre y-conjuntos al azar de un gnp, para s = 1..4 y m = 64..4096.

CRITERIO, FIJADO ANTES DE CORRER: la ruta se paga si f_s NO depende de m (el presupuesto
por vertice es ln(m/y), que SI crece con m). Si f_s creciera con m, no se paga.
Prediccion: f_s ~= (1/2)ln y - ln(s+1) + O(1) — el ancho de la ventana contra el desvio
sigma = sqrt(y-1)/2 de Bin(y-1,1/2); valida solo en el regimen s << sigma.
"""
import math, random
def gnp(m, rng):
    a=[0]*m
    for i in range(m):
        for j in range(i+1,m):
            if rng.random()<0.5: a[i]|=1<<j; a[j]|=1<<i
    return a
rng=random.Random(11)
print(f"{'m':>5} {'y':>3} | " + " | ".join(f"s={s}: exp/y" for s in (1,2,3,4)))
for m in (64,256,1024,4096):
    A=gnp(m,random.Random(82))
    for y in (8,12,16,20):
        n=400000; c={1:0,2:0,3:0,4:0}
        for _ in range(n):
            S=rng.sample(range(m),y); mk=0
            for u in S: mk|=1<<u
            ds=[(A[u]&mk).bit_count() for u in S]; sp=max(ds)-min(ds)
            for s in c:
                if sp<=s: c[s]+=1
        ex=[]
        for s in (1,2,3,4):
            P=c[s]/n
            ex.append(f"{math.log(1/P)/y:.4f}" if P>0 else "  inf ")
        print(f"{m:>5} {y:>3} | " + " | ".join(f"{e:>11}" for e in ex) + f"   ln2={math.log(2):.4f}")
