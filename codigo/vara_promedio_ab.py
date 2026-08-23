"""EL OBJETO CORRECTO: promedio sobre (a,b) de E_p[|kappa|], no el peor m.
En el problema real J0 esta FIJO y (a,b) VARIAN; la cota por condicionamiento es
   |E[chi]| <= E_{a,b,q}[ |E[chi_1 | a,b,q]| ]
asi que hay que PROMEDIAR sobre (a,b), no tomar el peor caso.
Las clases son M_j = #{i : a_i+b_i = j} y m_j = #{i in J0 : a_i+b_i = j}.

CRITERIOS PREFIJADOS
 (A-1) se reporta el promedio y su tasa, contra la vara 0,94143.
 (A-2) y P(J0 es union de clases) -- el evento malo de 8c -- que debe ser exp. chico.
 (A-3) control: se reporta tambien el PEOR (a,b) muestreado, para no esconderlo.
"""
import numpy as np
from math import comb
def kraw(M,n,m): return sum((-1)**j*comb(m,j)*comb(M-m,n-j) for j in range(n+1))
def E_kappa(M,m,s):
    num=den=0.0
    R=[range(min(s,M[0])+1)]
    for n0 in R[0]:
        for n1 in range(min(s-n0,M[1])+1):
            n2=s-n0-n1
            if n2<0 or n2>M[2]: continue
            P=Q=1.0
            for Mj,nj,mj in zip(M,[n0,n1,n2],m):
                P*=abs(kraw(Mj,nj,mj)); Q*=comb(Mj,nj)
            num+=P; den+=Q
    return num/den if den else None
VARA=0.94143
rng=np.random.default_rng(82)
print(f"{'k':>5} {'w':>4} {'s':>4} {'muestras':>9} {'E_(a,b)[E_p|k|]':>16} {'tasa':>8} "
      f"{'peor tasa':>10} {'P(J0=union)':>12} {'vs 0,941':>9}")
for k in (12, 16, 24, 32, 48):
    w=k//2; s=k//2; T=400
    vals=[]; peor=0.0; malos=0
    for _ in range(T):
        ab=(rng.integers(0,2,k)+rng.integers(0,2,k))
        M=[int((ab==j).sum()) for j in range(3)]
        if min(M)==0: 
            # clase vacia: se colapsa a dos clases, sigue siendo valido
            pass
        m=[int((ab[:w]==j).sum()) for j in range(3)]
        # evento malo de 8c: J0 es union de clases enteras
        if all(m[j]==0 or m[j]==M[j] for j in range(3)): malos+=1
        Mp=[max(Mj,0) for Mj in M]
        if sum(Mp)!=k: continue
        try: E=E_kappa(Mp,m,s)
        except Exception: continue
        if E is None or E<=0: continue
        t=E**(1.0/(k-w)); vals.append(E); peor=max(peor,t)
    if not vals: continue
    Em=float(np.mean(vals)); tm=Em**(1.0/(k-w))
    print(f"{k:>5} {w:>4} {s:>4} {len(vals):>9} {Em:>16.4e} {tm:>8.4f} {peor:>10.4f} "
          f"{malos/T:>12.4f} {'CUMPLE' if tm<=VARA else '!! EXCEDE':>9}")
