# HG11 — VERIFICACION DE LA REPARACION DE E.2 (identidad E.2' + Lema D).
# 2026-08-16. Documento: E2_reparacion_2026-08-16.md. julia --threads=16 e2_reparacion_vm.jl
#
# QUE VERIFICA, en orden de importancia:
#
# R1 (la identidad E.2', EXACTA). sum_T lambda_T*corr_T  ==  Avg[omega*dev^2]/Avg[dev^2].
#    Es la identidad que hace innecesaria la expansion. CRITERIO: error rel <= 1e-12.
#    Si falla, la reparacion no existe y el documento se cae.
#
# R2 (el Lema D en host PRODUCTO: independencia EXACTA). En gnp (host producto), omega
#    (aristas INTERNAS de F0) y dev^2 (aristas EXTERNAS v->F0, v->a,b) son funciones de
#    coordenadas DISJUNTAS => E_rel := |Avg[w*d2]/(Avg[w]*Avg[d2]) - 1| deberia ser 0
#    salvo el efecto de tamano finito (las tuplas comparten vertices).
#    CRITERIO: E_rel decae con m como ~1/m (pendiente log-log en [-1.4,-0.6]).
#    Si decae, la reparacion es correcta y el error es de tamano finito, no estructural.
#
# R3 (no crece con k). E_rel(k1=4)/E_rel(k1=3) <= 1.5 en hosts sanos, a todas las escalas.
#    Es lo contrario de lo que hace la COTA (HG9: crece 8x) => separa objeto de cota.
#
# R4 (control twin). El twin debe dar E_rel >> sanos (>= 5x) en ambos k1: el estadistico
#    discrimina, o sea E_rel no es trivialmente cero.
#
# R5 (cuanto pierde BK-W.1'). Compara sum_T |lambda_T*corr_T| con los lambda REALES contra
#    la version con la cota rho^{|T|} (rho=1.092). Cuantifica el factor perdido.

using Random, Statistics, Printf, Base.Threads

function gnp_host(m, seed; bloques=false)
    rng = MersenneTwister(seed); A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        pv = 0.5
        if bloques
            pu_ = u <= m÷2 ? 0.50 : 0.544; pv_ = v <= m÷2 ? 0.50 : 0.544
            pv = (pu_+pv_)/2
        end
        e = rand(rng) < pv ? 1 : 0; A[u,v]=e; A[v,u]=e
    end; A
end
function twin_host(m, seed; t=4)
    rng = MersenneTwister(seed); nb_=cld(m,t)
    filas = [[rand(rng)<0.5 ? 1 : 0 for _ in 1:m] for _ in 1:nb_]
    A = zeros(Int,m,m)
    for u in 1:m; f=filas[cld(u,t)]; for v in 1:m; A[u,v]=f[v]; end; end
    for u in 1:m, v in (u+1):m; A[v,u]=A[u,v]; end
    for u in 1:m; A[u,u]=0; end; A
end

function corrida(A::Matrix{Int}, m::Int, k1::Int, wadm::Int; a=1, b=2)
    pares = [(i,j) for i in 1:k1 for j in (i+1):k1]
    nb = length(pares) + 2*k1; NT = 1 << nb
    wp = cld(k1,2); pb = 1
    dens = sum(A)/(m*(m-1)); qa_=sum(A[a,:])/m; qb_=sum(A[b,:])/m
    qs = vcat(fill(dens,length(pares)), fill(qa_,k1), fill(qb_,k1))
    sig = [sqrt(max(x*(1-x),1e-12)) for x in qs]
    cand = [v for v in 1:m if v!=a && v!=b]; nc = length(cand)
    accnum=[zeros(Float64,NT) for _ in 1:nc]; acclam=[zeros(Float64,NT) for _ in 1:nc]
    accden=zeros(Float64,nc); accw=zeros(Float64,nc); accwd=zeros(Float64,nc); accn=zeros(Float64,nc)
    @threads for i1 in 1:nc
        phis=zeros(Float64,nb); prodT=zeros(Float64,NT); tup=zeros(Int,k1)
        rest=[j for j in 1:nc if j!=i1]; combos=Vector{Vector{Int}}()
        if k1==3
            for i2 in rest, i3 in rest; i2==i3 && continue; push!(combos,[i1,i2,i3]); end
        else
            for i2 in rest, i3 in rest, i4 in rest
                (i2==i3||i2==i4||i3==i4) && continue; push!(combos,[i1,i2,i3,i4]); end
        end
        for cb in combos
            for t in 1:k1; tup[t]=cand[cb[t]]; end
            p=1; eint=0
            for (x,y) in pares
                eint += A[tup[x],tup[y]]
                phis[p]=(A[tup[x],tup[y]]-qs[p])/sig[p]; p+=1
            end
            for t in 1:k1; phis[p]=(A[a,tup[t]]-qs[p])/sig[p]; p+=1; end
            for t in 1:k1; phis[p]=(A[b,tup[t]]-qs[p])/sig[p]; p+=1; end
            om = (eint == wadm) ? 1.0 : 0.0
            na=0; nc2=0
            for v in cand
                inT=false; for t in 1:k1; if tup[t]==v; inT=true; break; end; end
                inT && continue; nc2+=1; na+=A[a,v]
            end
            qav = na/max(nc2,1); d=0.0
            for v in cand
                inT=false; for t in 1:k1; if tup[t]==v; inT=true; break; end; end
                inT && continue
                A[b,v]==pb || continue
                ok=true
                for ii in 1:k1
                    q_ = ii<=wp ? 1 : 0
                    if A[v,tup[ii]]!=q_; ok=false; break; end
                end
                ok || continue
                d += A[a,v]-qav
            end
            d2=d*d
            accn[i1]+=1.0; accden[i1]+=d2; accw[i1]+=om; accwd[i1]+=om*d2
            (d2==0.0 && om==0.0) && continue
            prodT[1]=1.0; len=1
            for i in 1:nb
                for t in 0:(len-1); prodT[len+t+1]=prodT[t+1]*phis[i]; end
                len<<=1
            end
            @inbounds for T in 1:NT
                accnum[i1][T]+=prodT[T]*d2; acclam[i1][T]+=prodT[T]*om
            end
        end
    end
    num=reduce(+,accnum); lam=reduce(+,acclam)
    den=sum(accden); W=sum(accw); WD=sum(accwd); N=sum(accn)
    nb,num,lam,den,W,WD,N
end

function main()
    println("HG11 — verificacion de la REPARACION de E.2. threads=", nthreads())
    println(" R1 identidad E.2' | R2 Lema D (decae en m) | R3 no crece en k | R4 twin | R5 BK-W.1'\n")
    println(" host      m  k1  nb   R1(err rel)   E_rel      S|.|(lam real)  S|.|(rho^T)   factor")
    E = Dict{Tuple{String,Int,Int},Float64}()
    for (nom,mk) in [("gnp",(m,s)->gnp_host(m,s)), ("bloques",(m,s)->gnp_host(m,s;bloques=true)),
                     ("twin",(m,s)->twin_host(m,s))]
        for m in [24, 30, 36, 42]
            for k1 in [3,4]
                (k1==4 && m>36) && continue
                A = mk(m,13); wadm = max(1, div(binomial(k1,2),2))
                nb,num,lam,den,W,WD,N = corrida(A,m,k1,wadm)
                W==0 && continue
                lam0 = lam[1]
                # R1: sum_T lambda_T*corr_T  ==  Avg[w d2]/Avg[d2]
                sT = 0.0
                @inbounds for T in 1:(1<<nb); sT += (lam[T]/N)*(num[T]/den); end
                lhs = sT; rhs = (WD/N)/(den/N)
                r1 = abs(lhs-rhs)/max(abs(rhs),1e-300)
                E_rel = abs((WD/W)/(den/N) - 1)
                sabs=0.0; srho=0.0
                @inbounds for T in 2:(1<<nb)
                    c = num[T]/den; l = lam[T]/lam0
                    sabs += abs(l*c); srho += (1.092^count_ones(T-1))*abs(c)
                end
                E[(nom,m,k1)] = E_rel
                @printf(" %-8s %2d  %d  %2d   %.3e     %.5f     %8.3f       %10.3f   %6.1fx\n",
                        nom,m,k1,nb,r1,E_rel,sabs,srho, srho/max(sabs,1e-12))
                flush(stdout)
            end
        end
    end
    println("\n == VEREDICTOS ==")
    pend(xs,ys)=begin
        lx=log.(Float64.(xs)); ly=log.(abs.(ys).+1e-300); n=length(xs)
        (n*sum(lx.*ly)-sum(lx)*sum(ly))/(n*sum(lx.^2)-sum(lx)^2)
    end
    for nom in ["gnp","bloques","twin"]
        ms=[m for m in [24,30,36,42] if haskey(E,(nom,m,3))]
        ys=[E[(nom,m,3)] for m in ms]
        p = length(ms)>=3 ? pend(ms,ys) : NaN
        @printf(" R2 %-8s k1=3: E_rel %s  pendiente en m = %+.3f  => %s\n", nom,
                join([@sprintf("%.4f",y) for y in ys]," "), p,
                (-1.4<=p<=-0.6) ? "DECAE ~1/m (Lema D OK)" : "no decae como 1/m")
        if haskey(E,(nom,30,3)) && haskey(E,(nom,30,4))
            r = E[(nom,30,4)]/E[(nom,30,3)]
            @printf(" R3 %-8s m=30: E_rel(k1=4)/E_rel(k1=3) = %.3f => %s\n", nom, r,
                    r<=1.5 ? "NO crece en k (objeto != cota)" : "crece en k")
        end
    end
end
main()
