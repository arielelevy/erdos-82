import sys, numpy as np, time
sys.path.insert(0,'.')
exec(open('_bnull_tmp.py').read().split('N=int(sys.argv')[0])
def aks_seed(m,seed):
    r=np.random.default_rng(seed); p=0.25+np.arange(m)/(2.0*m)
    A=r.random((m,m))<(p[:,None]+p[None,:])/2.0; A=np.triu(A,1); return A|A.T
N=20000000
for nm,A in [("gnp s82",B.gnp(128,82)),("aks s82",B.aks(128,82)),("aks s7",aks_seed(128,7)),
             ("B_adv128",B.leer("B_adv_m128_clase.txt"))]:
    t0=time.time(); na,nv,da,dv,gen=medir2(A,128,15,N,4242)
    print(f"{nm:9s} ternas={na:6d} validas={nv:6d} ({100.0*nv/max(na,1):.0f}%)  dmin_all={da:.4f} (delta {da-gen:+.4f})  dmin_valid={dv:.4f} (delta {dv-gen:+.4f})  gen={gen:.4f}  {time.time()-t0:.0f}s",flush=True)
