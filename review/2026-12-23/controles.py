"""Controles exactos de G, H e I (ola 1, objetivo 2f665948). Biblioteca estándar; corre en segundos."""
import itertools as it, math, random, sys
from fractions import Fraction as Fr
random.seed(82); fallas=0
def ok(n,c):
    global fallas
    print(('OK    ' if c else 'FALLA ')+n); fallas+=not c
def grafos(E):
    for b in range(1<<len(E)): yield b
def grados(E,b,V):
    d=dict.fromkeys(V,0)
    for k,(u,v) in enumerate(E):
        if b>>k&1: d[u]+=1; d[v]+=1
    return d
# H: P(A_t) >= P_q(A_t) exp(-sum KL) y la forma con chi^2, exhaustivo y=4,5,6
def H():
    peor=9
    for y in (4,5,6):
        V=range(y); E=list(it.combinations(V,2)); reg={}
        for b in grafos(E):
            s=set(grados(E,b,V).values())
            if len(s)==1: reg.setdefault(s.pop(),[]).append(b)
        for _ in range(6):
            p=[random.uniform(.2,.8) for _ in E]
            for t in range(1,y-1):
                if t not in reg: continue
                q=t/(y-1)
                P=sum(math.prod(p[k] if b>>k&1 else 1-p[k] for k in range(len(E))) for b in reg[t])
                Pq=len(reg[t])*q**(y*t/2)*(1-q)**(len(E)-y*t/2)
                KL=sum(q*math.log(q/a)+(1-q)*math.log((1-q)/(1-a)) for a in p)
                chi=sum((q-a)**2/(a*(1-a)) for a in p)
                peor=min(peor,math.log(P/Pq)+KL, chi-KL)
    ok(f'H: Jensen y KL<=chi2, y=4..6, holgura minima {peor:.3e}', peor>=-1e-12)
# I: identidad por aristas comunes, para inclinaciones arbitrarias, exacta en racionales
def I():
    for y,k in ((4,2),(4,3),(5,3)):
        S=list(range(y)); S2=list(range(k))+list(range(y,2*y-k)); I_=set(range(k))
        EI=list(it.combinations(range(k),2))
        O1=[e for e in it.combinations(S,2) if not set(e)<=I_]; O2=[e for e in it.combinations(S2,2) if not set(e)<=I_]
        p={e:Fr(random.randint(3,7),10) for e in EI+O1+O2}
        def inc(St):  # pesos z_u=exp(-eta_u) racionales
            z={u:Fr(random.randint(7,13),10) for u in St}
            return z
        z1,z2=inc(S),inc(S2)
        def til(z,e):
            a=p[e]*z[e[0]]*z[e[1]]; return a/(1-p[e]+a)
        def norm(z,E): return math.prod((1-p[e]+p[e]*z[e[0]]*z[e[1]] for e in E),start=Fr(1))
        def pr(E,b,w): return math.prod((w[e] if b>>i&1 else 1-w[e] for i,e in enumerate(E)),start=Fr(1))
        def tabla(O,St,w):
            T={}
            for b in grafos(O):
                d=grados(O,b,St); key=tuple(d[u] for u in St); T[key]=T.get(key,0)+pr(O,b,w)
            return T
        w1={e:til(z1,e) for e in EI+O1}; w2={e:til(z2,e) for e in EI+O2}
        F1,F2=tabla(O1,S,p),tabla(O2,S2,p); G1,G2=tabla(O1,S,w1),tabla(O2,S2,w2)
        buen=True
        for t1 in range(y):
            for t2 in range(y):
                if y*t1%2 or y*t2%2: continue
                L=R=Fr(0)
                for b in grafos(EI):
                    h=grados(EI,b,range(k))
                    c1=tuple(t1-h.get(u,0) for u in S); c2=tuple(t2-h.get(u,0) for u in S2)
                    L+=pr(EI,b,p)*F1.get(c1,0)*F2.get(c2,0)
                    R+=pr(EI,b,w1)*pr(EI,b,w2)/pr(EI,b,p)*G1.get(c1,0)*G2.get(c2,0)
                l1=norm(z1,EI+O1)/math.prod(z1.values())**t1; l2=norm(z2,EI+O2)/math.prod(z2.values())**t2
                buen&=(L==l1*l2*R)
        chi=sum(pr(EI,b,w1)*pr(EI,b,w2)/pr(EI,b,p) for b in grafos(EI))
        buen&= chi==math.prod((1+(w1[e]-p[e])*(w2[e]-p[e])/(p[e]*(1-p[e])) for e in EI),start=Fr(1))
        ok(f'I: identidad por aristas comunes y producto chi, y={y} kappa={k} (racionales)',buen)
    # piso espectral de K_y menos K_I y cota de determinante homogénea: autovalores exactos
    m=0; mn=9
    for y in range(20,400,7):
        for k in range(2,int(y/4)):
            a=y-k
            # forma sum_{e fuera de I}(x_u+x_v)^2: suma cero en I: a ; suma cero en J: y-2 ; bloque 2x2
            A,B,C=a,(k+2*a-2),math.sqrt(k*a)
            tr,det=A+B,A*B-C*C
            lo=(tr-math.sqrt(tr*tr-4*det))/2
            mn=min(mn,min(a,y-2,lo)/(y-2*k))
            ld=(y-1)*math.log(y-2)+math.log(2*y-2)-((k-1)*math.log(a)+(a-1)*math.log(y-2)+math.log(det))
            m=max(m,ld/(k*k/y))
    ok(f'I: piso (y-2k), cociente minimo {mn:.4f}',mn>=1-1e-9)
    ok(f'I: log det K_y - log det(K_y-K_I) <= C k^2/y, C medido {m:.3f}',m<3)
# G: cuentas del parche db5beb6
def G():
    c1=math.sqrt(2/math.pi)
    f=lambda y,v:(y-1)*math.log(2)+math.log(c1)-.5*math.log(y)-(1/(12*v)+1/6+.1)
    y0=lambda p:math.ceil(3+2/(3*p*(2-p)))
    ok('G: y0(p0) alcanza, p0 en (0,1/2)',all(f(y,p*(2-p)/4)>=0 for i in range(1,500) for p in [i/1000] for y in range(y0(p),y0(p)+60)) and min(y0(i/1000) for i in range(1,500))>=4)
    nit=lambda p:next(y for y in range(4,999) if all(f(z,p*(2-p)/4)>=0 for z in range(y,y+50)))
    ok(f'G: umbrales nitidos {[nit(p) for p in (.01,.1,.15,.25)]} = [29, 6, 5, 4]',[nit(p) for p in (.01,.1,.15,.25)]==[29,6,5,4])
    ok('G: (1/4)/(1-1/64)=16/63<1/3',Fr(1,4)/(1-Fr(1,64))==Fr(16,63)<Fr(1,3))
    def coc(v,h,d):  # cociente de sumas theta, normalizado por el termino (1,1) para no desbordar
        l=4*math.pi**2*v/h**2
        s=lambda e:sum(m*n*math.exp(-l*(15/16-e)*(m*m+n*n-2)) for m in range(1,40) for n in range(1,40))
        return math.exp(2*l*d)*s(d)/s(0)
    r=[coc(v,2,1/160) for v in (.05,.25,1/3,5,50)]
    ok('G: el cociente theta con delta=1/160 explota sin techo de v: '+' '.join(f'{x:.3g}' for x in r),r[2]<1.2<100<r[4])
    # piso 2/5 en bloques 2x2 con varianzas arbitrarias, A_12 = suma de aristas de dos copias
    def cota(y,k):
        vm,vM=.05,.25; n=2*y; I_=range(k); A=[[0.]*n for _ in range(n)]
        def suma(z,v):
            for i in z:
                for j in z: A[i][j]+=v
        ed=lambda u,v:v if False else random.choice((vm,vM))
        for u,v in it.combinations(range(y),2):
            if u<k and v<k: suma((u,v,y+u,y+v),ed(u,v))
            else: suma((u,v),ed(u,v)); suma((y+u,y+v),ed(u,v))
        # Cholesky de A - (2/5)(vm/vM) D2 debe existir
        g=.4*vm/vM; M=[r[:] for r in A]
        for i in range(n): M[i][i]-=g*A[i][i]
        for u in I_: M[u][y+u]-=g*A[u][y+u]; M[y+u][u]-=g*A[y+u][u]
        for i in range(n):
            for j in range(i+1):
                s=M[i][j]-sum(M[i][l]*M[j][l] for l in range(j))
                if i==j:
                    if s<=0: return False
                    M[i][i]=math.sqrt(s)
                else: M[i][j]=s/M[j][j]
        return True
    ok('G: lambda_min(M) >= (2/5) vmin/vmax en dos copias, y=8..32',all(cota(y,k) for y in (8,16,24,32) for k in {2,y//8 or 2,y//4} if k>=2))
H();I();G(); print('fallas',fallas); sys.exit(bool(fallas))
