"""Control numérico de K: LLT de una copia en K_y - E_I contra la probabilidad exacta. Biblioteca estándar, segundos."""
import itertools as it, math, random, sys
random.seed(8243)
def inv_det(M):
    n=len(M); A=[r[:]+[float(i==j) for j in range(n)] for i,r in enumerate(M)]; det=1.
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(A[r][c]))
        if p!=c: A[c],A[p]=A[p],A[c]; det=-det
        det*=A[c][c]; q=A[c][c]; A[c]=[x/q for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]:
                f=A[r][c]; A[r]=[x-f*z for x,z in zip(A[r],A[c])]
    return [r[n:] for r in A],det
def Q(y,P):
    M=[[0.]*y for _ in range(y)]
    for (u,v),p in P.items():
        w=p*(1-p); M[u][u]+=w; M[v][v]+=w; M[u][v]+=w; M[v][u]+=w
    return M
def inclinar(y,P,d):
    e=[0.]*y; T=lambda:{(u,v):1/(1+(1-p)/p*math.exp(e[u]+e[v])) for (u,v),p in P.items()}
    for _ in range(60):
        p=T(); g=[-x for x in d]
        for (u,v),q in p.items(): g[u]+=q; g[v]+=q
        if max(map(abs,g))<1e-13: break
        S,_d=inv_det(Q(y,p)); e=[a+sum(S[i][j]*g[j] for j in range(y)) for i,a in enumerate(e)]
    return p
def exacta(y,P,d):
    est={tuple(d):1.}
    for u in range(y):
        nb=[(v,P[u,v]) for v in range(u+1,y) if (u,v) in P]; nuevo={}
        for s,w in est.items():
            for c in it.combinations(range(len(nb)),s[0]):
                r=list(s[1:]); q=w
                for i,(v,p) in enumerate(nb):
                    if i in c: r[v-u-1]-=1; q*=p
                    else: q*=1-p
                if min(r,default=0)>=0: nuevo[tuple(r)]=nuevo.get(tuple(r),0)+q
        est=nuevo
    return est.get((),0.)
def Xi(y,P,S):
    E=list(P); c=lambda e,f:sum(S[a][b] for a in e for b in f); V={e:c(e,e) for e in E}
    v={e:P[e]*(1-P[e]) for e in E}
    q=sum(v[e]*(1-6*v[e])/24*3*V[e]**2 for e in E)
    k={e:v[e]*(1-2*P[e])/6 for e in E}
    return q-.5*sum(k[e]*k[f]*(9*V[e]*V[f]*c(e,f)+6*c(e,f)**3) for e in E for f in E)
fallas=0
for den in (.5,.35):
    filas=[]
    for y in (6,8,10,12):
        k=2 if y<10 else 3
        base={e:min(.9,max(.1,den+random.uniform(-.08,.08))) for e in it.combinations(range(y),2)}
        O={e:p for e,p in base.items() if e[1]>=k}
        t=round(den*(y-1)); t-=(t*y)%2
        d=[t-(1 if u<2 else 0) for u in range(y)]     # H = una arista dentro de I
        p=inclinar(y,O,d); S,det=inv_det(Q(y,p)); x=Xi(y,p,S)
        form=2*(2*math.pi)**(-y/2)*det**-.5*math.exp(x)
        pj=inclinar(y,base,[t]*y); Sj,_=inv_det(Q(y,pj)); dx=x-Xi(y,pj,Sj)
        r=exacta(y,p,d)/form; filas.append(abs(r-1))
        print(f'dens {den} y={y:2d} kappa={k} exacta/formula={r:.4f}  Xi={x:.4f}  |dXi|*y/kappa={abs(dx)*y/k:.4f}')
    ok=filas[-1]<filas[0] and filas[-1]<.1; fallas+=not ok
    print('OK' if ok else 'FALLA','el cociente se acerca a 1')
print('fallas',fallas); sys.exit(bool(fallas))
