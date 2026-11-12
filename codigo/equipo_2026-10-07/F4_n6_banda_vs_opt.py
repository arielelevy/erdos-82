"""F4: a n=6, hosts con spread>1 y F minimo (3): compara rho_band (ventanas de grado) con el optimo entero
B(floor(s/2)) por fuerza bruta y con el LP libre. Pregunta: ¿la familia de ventanas pierde contra el optimo?"""
import itertools, sys
sys.path.insert(0, ".")
from F4_selector_primo import lp_free, band
n=6; edges=list(itertools.combinations(range(n),2))
def F(rows):
    best=1
    for sub in range(1,1<<n):
        k=bin(sub).count("1")
        if k<=best: continue
        degs={bin(rows[u]&sub).count("1") for u in range(n) if sub>>u&1}
        if len(degs)==1: best=k
    return best
def Bopt(rows,half):
    best=0
    for sub in range(1,1<<n):
        ds=[bin(rows[u]&sub).count("1") for u in range(n) if sub>>u&1]
        if max(ds)-min(ds)<=half: best=max(best,len(ds))
    return best
from collections import Counter
cnt=Counter(); ex={}
for mask in range(1<<len(edges)):
    rows=[0]*n
    for i,(u,v) in enumerate(edges):
        if mask>>i&1: rows[u]|=1<<v; rows[v]|=1<<u
    d=[bin(r).count("1") for r in rows]; s=max(d)-min(d)
    if s<=1: continue
    f=F(rows)
    if f!=3: continue
    b,_=band(rows,s//2); o=Bopt(rows,s//2)
    key=(float(b),o/n)
    cnt[key]+=1
    if key not in ex: ex[key]=(mask,rows,d)
print("hosts n=6, spread>1, F=3: (rho_band, rho_opt) -> conteo")
for k in sorted(cnt): print("  ",k,cnt[k])
worst=min(ex, key=lambda k:k[1])
m,rows,d=ex[worst]; print("peor rho_opt:",worst,"filas",rows,"grados",d,"rho_LP",lp_free(rows,max(d)-min(d),(max(d)-min(d))/2))
bw=[k for k in ex if k[0]==0.5]
for k in bw[:3]:
    m,rows,d=ex[k]; print("banda=1/2:",k,"filas",rows,"grados",d,"rho_LP",round(lp_free(rows,max(d)-min(d),(max(d)-min(d))/2),3))
