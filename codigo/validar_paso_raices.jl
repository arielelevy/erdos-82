# Verificador independiente: grafos etiquetados, subconjuntos y todos los patrones.
# No importa el DP. Verifica la identidad con signo y la cota antes de la segunda CS.
using Random, Printf

function subsets(values,k)
    out=Vector{Vector{Int}}()
    current=Int[]
    function rec(start,left)
        left==0 && (push!(out,copy(current)); return)
        for i in start:length(values)-left+1
            push!(current,values[i]); rec(i+1,left-1); pop!(current)
        end
    end
    rec(1,k)
    return out
end

function value(A,T)
    ds=[sum(A[u,v] for v in T)+A[1,u]+A[2,u] for u in T]
    env=1+sum(d*d for d in ds)
    sign=iseven(sum(A[1,u] for u in T)) ? 1 : -1
    return sign*env,env,ds
end

function checkhost(A,j0,l)
    m=size(A,1); free=[v for v in 3:m if !(v in j0)]
    ts=[vcat(j0,S) for S in subsets(free,l-length(j0))]
    rs=[vcat(j0,S) for S in subsets(free,l+1-length(j0))]
    multiplicity=l+1-length(j0)
    lhs=multiplicity*sum(value(A,R)[1] for R in rs)
    rhs=0; main=0.0; sharp=0.0; cb=0.0; emax=0.0; bsum=0.0
    pool=length(free)-(l-length(j0))
    s=l+2; npat=1<<s
    for T in ts
        actual,_,ds=value(A,T)
        counts=zeros(Int,npat)
        for x in free
            x in T && continue
            mask=0
            for (i,u) in enumerate(vcat(T,[1,2]))
                mask |= Int(A[u,x])<<(i-1)
            end
            counts[mask+1]+=1
        end
        @assert sum(counts)==pool
        aa=0.0; bb=0.0
        oldsign=iseven(sum(A[1,u] for u in T)) ? 1 : -1
        for mask in 0:npat-1
            bits=[(mask>>(i-1))&1 for i in 1:s]
            dv=sum(bits)
            envelope=1+dv^2+sum((ds[i]+bits[i])^2 for i in 1:l)
            signed=oldsign*(bits[l+1]==0 ? 1 : -1)*envelope
            rhs+=counts[mask+1]*signed
            aa+=signed/npat; bb+=envelope^2/npat
        end
        energy=npat*sum(c*c for c in counts)/pool^2-1
        energy=max(energy,0.0)
        main+=aa
        sharp+=sqrt(energy*bb)
        cb+=sqrt(bb)
        bsum+=bb; emax=max(emax,energy)
    end
    @assert lhs==rhs
    error=abs(lhs/pool-main)
    uniform=sqrt(emax)*cb
    globalcs=sqrt(emax*length(ts)*bsum)
    @assert error<=sharp+1e-9
    @assert sharp<=uniform+1e-9
    @assert uniform<=globalcs+1e-9
    return (nt=length(ts),ratio=error/max(sharp,eps()),gain=uniform/max(globalcs,eps()))
end

function main(io)
    tests=0; totaltypes=0; maxratio=0.0; maxgain=0.0; mingain=1.0
    for m in (10,12), seed in 1:3
        rng=MersenneTwister(seed)
        A=falses(m,m)
        for u in 1:m,v in u+1:m
            A[u,v]=rand(rng,Bool); A[v,u]=A[u,v]
        end
        for j0 in (Int[],[3]), l in 1:4
            result=checkhost(A,j0,l)
            tests+=1; totaltypes+=result.nt
            maxratio=max(maxratio,result.ratio)
            maxgain=max(maxgain,result.gain); mingain=min(mingain,result.gain)
        end
    end
    @printf(io,"LITERAL_HOST signed_identities=%d failures=0 prefix_types=%d\n",tests,totaltypes)
    @printf(io,"LITERAL_HOST error/first_CS<=%.12f roots/global_CS range=[%.12f,%.12f]\n",maxratio,mingain,maxgain)
    # Los kernels pueden ser substocasticos: las raices telescopan igual.
    rng=MersenneTwister(47); identities=0; delta=0.0
    for _ in 1:100
        K1=rand(rng,3,4); K1 ./= 2sum(K1,dims=2)
        K2=rand(rng,4,5); K2 ./= 2sum(K2,dims=2)
        w=rand(rng,5)
        left=sqrt.(K1*(sqrt.(K2*(w.^2)).^2))
        right=sqrt.(K1*K2*(w.^2))
        err=maximum(abs.(left-right)); delta=max(delta,err)
        @assert err<1e-14
        identities+=1
    end
    @printf(io,"ROOTS_TELESCOPE substochastic_kernels=%d failures=0 max_error=%.3e\n",identities,delta)
end

if length(ARGS)==1
    open(ARGS[1],"w") do io
        main(io)
    end
else
    main(stdout)
end
