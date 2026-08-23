"""EL TEST ADVERSARIAL DE VERDAD: max sobre TODAS las asignaciones (m_0,m_1,m_2) con
sum m_j = w, de la tasa E_p[|kappa|]^{1/(k-w)}. Si el MAXIMO cumple la vara, la cadena
cumple sin condiciones sobre como J0 corta las clases.
Y se barre tambien el tamaño de las clases y s, no solo el caso simetrico.
"""
import sys
from math import comb
sys.setrecursionlimit(10000)
def kraw(M,n,m): return sum((-1)**j*comb(m,j)*comb(M-m,n-j) for j in range(n+1))
def E_kappa(M,m,s):
    num=den=0.0
    for n0 in range(min(s,M[0])+1):
        for n1 in range(min(s-n0,M[1])+1):
            n2=s-n0-n1
            if n2<0 or n2>M[2]: continue
            P=Q=1.0
            for Mj,nj,mj in zip(M,[n0,n1,n2],m):
                P*=abs(kraw(Mj,nj,mj)); Q*=comb(Mj,nj)
            num+=P; den+=Q
    return num/den if den else float('nan')
VARA=0.94143
print(f"{'k':>5} {'clases':>18} {'w':>4} {'s':>4} {'peor m_j':>14} {'peor tasa':>10} {'vs 0,941':>9}")
peor_global=0.0
for k in (12,24,48,96):
    for M in ([k//3,k//3,k-2*(k//3)], [2,(k-2)//2,k-2-(k-2)//2], [k//6,k//3,k-k//6-k//3]):
        if min(M)<1 or sum(M)!=k: continue
        for w in (k//4, k//2, 3*k//4):
            for s in (k//3, k//2):
                if not (0<w<k and 0<s<k): continue
                peor=(0.0,None)
                for m0 in range(min(w,M[0])+1):
                    for m1 in range(min(w-m0,M[1])+1):
                        m2=w-m0-m1
                        if m2<0 or m2>M[2]: continue
                        E=E_kappa(M,[m0,m1,m2],s)
                        t=E**(1.0/(k-w)) if E>0 else 0.0
                        if t>peor[0]: peor=(t,[m0,m1,m2])
                peor_global=max(peor_global,peor[0])
                if w==k//2 and s==k//2:
                    print(f"{k:>5} {str(M):>18} {w:>4} {s:>4} {str(peor[1]):>14} "
                          f"{peor[0]:>10.4f} {'CUMPLE' if peor[0]<=VARA else '!! EXCEDE':>9}")
print(f"\nPEOR TASA sobre TODAS las configuraciones barridas: {peor_global:.4f}")
print(f"vara de T2 = {VARA}   ->  {'CUMPLE SIEMPRE' if peor_global<=VARA else 'HAY CASOS QUE EXCEDEN'}")
