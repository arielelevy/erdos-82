# Tamaños de las fórmulas cerradas de DenC.lean (sólo control de orden, no prueba). Todo en logaritmos.
from math import log,exp,sqrt,log1p,expm1
def lY(a,b,ic,al): return log(1+4*a*ic/al+2*(a*log(3)+b)*ic)
def al(C): return -log1p(-1/(1e4*(C+1)))/log(2)
E=lambda q:64.*q**3
def D(C):
    K=1+128*C*log(1+128*C); s=1/(8*K); r=-expm1(-s/(64*(C+2)))/4; A=4*(2*C+1); s4=s/4
    b=r/10
    lS=max(4*lY(2*(A+4),31,200/b,.5),2*lY(2*(A+4),31,1e4/b/b,1),4*lY(A,2,64,.5))
    Q=2*(2*((A+4)*(log(2)+lS)+11)+8)+1
    M=100*(E(Q)+1); a=al(E(Q))
    lp=(4/a)*lY(10*M*(A+4),120*M,128*2**a,a/2)
    lD=max(lp,(2/a)*log(1/s4),lS)
    M2=100*(E(2)+1)
    Kx=10*M2/log(2)*((A+4)*(log(2)+lD)+12+(A+4)*2/al(E(2)))+3
    return Kx*(1+log(2048/s)),1/s,1/r
for e in (2,10,20,30):
    C=10.**e; d,si,ri=D(C); d2,s2,_=D(C*10)
    print(f"C=1e{e} D={d:.3g} 1/sigma={si:.3g} 1/rho={ri:.3g} pend(D/sigma)={log(d2*s2/(d*si))/log(10):.3f} (D/s)/(C^5 log^6 C)={d*si/C**5/log(C)**6:.3g}")
