import sys, numpy as np, math, time
sys.path.insert(0,'.')
import R1_B_adversario2 as B

def aks_seed(m,seed):
    r=np.random.default_rng(seed); p=0.25+np.arange(m)/(2.0*m)
    A=r.random((m,m))<(p[:,None]+p[None,:])/2.0; A=np.triu(A,1); return A|A.T

# medir variante: separa ternas con wt(req)==r (las UNICAS que pueden dar conjunto regular)
def medir2(A,m,y,N,seed,lote=100000,spread_pre=3):
    rng=np.random.default_rng(seed); Ai=A.astype(np.int8)
    dm_all=[]; dm_val=[]; hecho=0
    ar=np.arange(m,dtype=np.int16); perm=np.empty((lote,m),dtype=np.int16); fil=np.arange(lote)
    while hecho<N:
        b=min(lote,N-hecho); perm[:b]=ar
        for i in range(y):
            j=rng.integers(i,m,size=b); t=perm[fil[:b],i].copy()
            perm[fil[:b],i]=perm[fil[:b],j]; perm[fil[:b],j]=t
        idx=perm[:b,:y].astype(np.intp)
        deg=Ai[idx[:,:,None],idx[:,None,:]].sum(axis=2)
        sp=deg.max(axis=1)-deg.min(axis=1)
        for q in np.nonzero(sp<=spread_pre)[0]:
            S=idx[q]; dS=deg[q]; dentro=np.zeros(m,dtype=bool); dentro[S]=True
            for iv in range(y):
                v=S[iv]; dp=dS-Ai[S,v]
                otros=np.array([i for i in range(y) if i!=iv])
                if dp[otros].max()-dp[otros].min()>1: continue
                for r in range(int(dp[otros].max()),int(dp[otros].min())+2):
                    if (y*r)%2: continue
                    bb=r-dp[otros]
                    if bb.min()<0 or bb.max()>1: continue
                    Ridx=S[otros]; reqv=bb.astype(bool)
                    cand=~dentro
                    dist=(A[np.ix_(cand,Ridx)]!=reqv).sum(axis=1)
                    d=int(dist.min()); dm_all.append(d)
                    if int(reqv.sum())==r: dm_val.append(d)
        hecho+=b
    gen,_=B.generico_dmin(m,y)
    return len(dm_all),len(dm_val),float(np.mean(dm_all)),float(np.mean(dm_val)) if dm_val else float('nan'),gen

N=int(sys.argv[1]) if len(sys.argv)>1 else 300000
for nm,A in [("gnp s82",B.gnp(128,82)),("gnp s7",B.gnp(128,7)),
             ("aks s82",B.aks(128,82)),("aks s7",aks_seed(128,7)),("aks s99",aks_seed(128,99))]:
    t0=time.time(); na,nv,da,dv,gen=medir2(A,128,15,N,4242)
    print(f"{nm:9s} ternas={na:6d} validas={nv:6d}  dmin_all={da:.4f} (delta {da-gen:+.4f})  dmin_valid={dv:.4f} (delta {dv-gen:+.4f})  gen={gen:.4f}  {time.time()-t0:.0f}s",flush=True)
