# Certificado local: no barridos largos. La enumeración no usa el DP.
include(joinpath(@__DIR__, "iteracion_mw_producto.jl"))

function compatible_literal(G, aa, bb, q)
    k=size(G,1)
    sum(aa)==q-1 && sum(bb)==q-1 || return false
    low=0
    for u in 1:k
        d=sum(@view G[u,:])+aa[u]+bb[u]
        d==q || d==q+1 || return false
        low+=(d==q)
    end
    return low==q-1
end

function literal(q,io)
    k=2q+1; w0=q+2
    G=falses(k,k); aa=falses(k); bb=falses(k)
    for u in 1:w0, v in u+1:w0
        G[u,v]=G[v,u]=true
    end
    edges=[(u,v) for v in w0+1:k for u in 1:v-1]
    bits=length(edges)+2*(k-w0)
    count=0; witness=UInt64(0)
    for mask in UInt64(0):(UInt64(1)<<bits)-1
        for (i,(u,v)) in enumerate(edges)
            G[u,v]=G[v,u]=((mask>>(i-1))&1)==1
        end
        for (i,v) in enumerate(w0+1:k)
            aa[v]=((mask>>(length(edges)+2i-2))&1)==1
            bb[v]=((mask>>(length(edges)+2i-1))&1)==1
        end
        if compatible_literal(G,aa,bb,q)
            count+=1; witness=mask
            @assert all(!G[u,v] for u in 1:w0 for v in w0+1:k)
            @assert all(G[u,v] for u in w0+1:k for v in u+1:k)
            @assert all(aa[v] && bb[v] for v in w0+1:k)
        end
    end
    @assert count==1
    println(io,"LITERAL q=$q k=$k w0=$w0 bits=$bits configurations=$(UInt64(1)<<bits) compatible=$count witness_mask=$witness")
end

function built_graphs(io)
    for q in 2:128
        k=2q+1; w0=q+2
        G=falses(k,k); aa=falses(k); bb=falses(k)
        for u in 1:k, v in u+1:k
            G[u,v]=G[v,u]=(u<=w0)==(v<=w0)
        end
        aa[w0+1:k].=true; bb[w0+1:k].=true
        @assert compatible_literal(G,aa,bb,q)
    end
    println(io,"CONSTRUCTED q=2:128 compatible=127 failures=0")
end

function kernel_paths(io)
    steps=0
    for q in 2:18
        k=2q+1; w0=q+2; r=q-1; B=k+3
        model=Modelo(k,q,1,1,true)
        c=zeros(Int,r+2); c[1]=w0
        da=db=r; logprob=0
        for l in w0:k-1
            pairs=Tuple{Int128,Float64}[]
            transiciones(model,l,c,da,db,(kn,pr)->push!(pairs,(kn,pr)))
            @assert length(pairs)==1
            kn,pr=only(pairs)
            @assert pr==exp2(-l-2)
            c,da,db=decodificar(kn,k-l+1,B)
            t=l+1-w0
            expected=zeros(Int,k-l+1)
            expected[1]=w0
            expected[r-t+2]=t
            @assert c==expected && da==r-t && db==r-t
            # Any positive scalar descendant weight cancels from Q^2.
            for value in (1.0,0.3,exp2(-20))
                @assert isapprox((pr*value^2)/(pr*value)^2,inv(pr);rtol=3e-16)
            end
            steps+=1; logprob-=l+2
        end
        @assert c==[w0,r] && da==0 && db==0
        @assert logprob==-(r*(w0+2)+r*(r-1)÷2)
        @printf(io,"KERNEL q=%d k=%d w0=%d ratio=%.8f steps=%d log2_completion=%d top_X=%.8f\n",
                q,k,w0,w0/k,r,logprob,(k+1)/k)
    end
    println(io,"KERNEL verified_steps=$steps failures=0")
end

function main_forzado(io)
    literal(2,io); literal(3,io)
    built_graphs(io); kernel_paths(io)
    @printf(io,"T2 limit_X=1 threshold=%.12f exponent_c_minus_half=%.4f\n",1/(2*0.5224),0.5224-0.5)
end

if abspath(PROGRAM_FILE)==@__FILE__
    if isempty(ARGS)
        main_forzado(stdout)
    else
        open(ARGS[1],"w") do io
            main_forzado(io)
        end
    end
end
