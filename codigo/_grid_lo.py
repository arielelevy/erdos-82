import numpy as np
def grid(cap_lo, cap_hi, npts=41):
    best=(0.0,None)
    for beta in np.linspace(0.05,0.5,10):
        for p1 in np.linspace(cap_lo,cap_hi,npts):
            for p2 in np.linspace(cap_lo,cap_hi,npts):
                for pc in np.linspace(cap_lo,cap_hi,npts):
                    d1=beta*p1+(1-beta)*pc; d2=beta*pc+(1-beta)*p2
                    S=beta*d1+(1-beta)*d2
                    b11=p1-d1*d1/S; b12=pc-d1*d2/S; b22=p2-d2*d2/S
                    Q=np.array([[beta*b11,np.sqrt(beta*(1-beta))*b12],[np.sqrt(beta*(1-beta))*b12,(1-beta)*b22]])
                    k=float(np.abs(np.linalg.eigvalsh(Q)).max())
                    if k>best[0]: best=(k,(round(beta,3),round(p1,4),round(p2,4),round(pc,4)))
    return best
for C in (2.1,2.2,2.3,2.4):
    hi=2.0**(-2.0/C); lo=1-hi
    k,arg=grid(lo,hi)
    print(f"C={C:.1f} ventana [{lo:.4f},{hi:.4f}] kappa_max={k:.4f} margen vs 0.237 = {0.237/k if k>0 else float('inf'):.2f}x arg={arg}")
