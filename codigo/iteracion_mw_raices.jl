# Chequeo de segundos: familia a/c con c(w)=sqrt(K*w^2).
# Reutiliza el kernel validado, sin editar el instrumento con corridas vivas.
include(joinpath(@__DIR__, "iteracion_mw_producto.jl"))

const ROOTS_IO = Ref{IO}(stdout)

function raices_modelo(M::Modelo)
    k = M.k; B = k + 3
    P = Vector{Dict{Int128,Float64}}(undef, k+1)
    c0 = zeros(Int,k+2)
    P[1] = Dict(clave(c0,M.q-M.pa,M.q-M.pb,B)=>1.0)
    for l in 0:k-1
        nxt = Dict{Int128,Float64}()
        for (key,p) in P[l+1]
            c,da,db = decodificar(key,k-l+2,B)
            transiciones(M,l,c,da,db,(kn,w)->(nxt[kn]=get(nxt,kn,0.0)+p*w))
        end
        P[l+2]=nxt
    end
    nlow=M.q+1-M.pa-M.pb
    final=Dict{Int128,Float64}()
    for key in keys(P[k+1])
        c,da,db=decodificar(key,2,B)
        final[key]=(da==0 && db==0 && c[2]==nlow) ? 1.0 : 0.0
    end
    function pushweight(w,l)
        a=Dict{Int128,Float64}(); b=Dict{Int128,Float64}()
        for key in keys(P[l+1])
            cc,da,db=decodificar(key,k-l+2,B)
            s1=0.0; s2=0.0
            transiciones(M,l,cc,da,db,function(kn,pr)
                v=get(w,kn,0.0); s1+=pr*v; s2+=pr*v*v
            end)
            a[key]=s1; b[key]=s2
        end
        return a,b
    end
    admissible=Vector{Dict{Int128,Float64}}(undef,k+1)
    admissible[k+1]=final
    for l in k-1:-1:0
        a,_=pushweight(admissible[l+2],l)
        admissible[l+1]=Dict(key=>(v>0 ? 1.0 : 0.0) for (key,v) in a)
    end
    best=Dict{Int,Any}(); nodes=Ref(0); violations=Ref(0)
    records=Dict{Int,Vector{Any}}()
    function visit(w,level,path,seed)
        level==0 && return
        l=level-1
        a,b=pushweight(w,l)
        sa=sum(p*a[key] for (key,p) in P[l+1])
        sa>0 || return
        sc=sum(p*sqrt(b[key]) for (key,p) in P[l+1])
        sb=sum(p*b[key] for (key,p) in P[l+1])
        adm=sum(p for (key,p) in P[l+1] if admissible[l+1][key]>0)
        rsharp=(sc/sa)^2
        rglobal=adm*sb/sa^2
        rsharp<=rglobal*(1+1e-10) || (violations[]+=1)
        x=(l+2+log2(rsharp))/(2*k)
        nodes[]+=1
        if seed==k
            push!(get!(records,l,Any[]),(a=a,b=b,path=path))
        end
        if !haskey(best,l) || x>best[l].x
            best[l]=(x=x,rg=rglobal,rs=rsharp,seed=seed,path=path)
        end
        ma=maximum(values(a)); mc=sqrt(maximum(values(b)))
        visit(Dict(key=>v/ma for (key,v) in a),l,path*"a",seed)
        visit(Dict(key=>sqrt(v)/mc for (key,v) in b),l,path*"c",seed)
    end
    for seed in 1:k
        visit(admissible[seed+1],seed,"",seed)
    end
    println(ROOTS_IO[],"k=$k q=$(M.q) pa=$(M.pa) pb=$(M.pb); all intermediate seeds; nodes=$(nodes[]); CS_violations=$(violations[])")
    for l in sort(collect(keys(best));rev=true)
        b=best[l]
        @printf(ROOTS_IO[]," l=%2d sharp_x/k=%.8f  Rsharp/Rglobal=%.8f seed=%d path=%s\n",l,b.x,b.rs/b.rg,b.seed,b.path)
    end
    flush(ROOTS_IO[])
    @assert violations[]==0
    if k==8
        # Forward condicional para cada J0 REALIZABLE (P>0), sin cambiar el kernel.
        comparisons=0; worse=0; largest=1.0; witness=nothing; initialstates=0
        transitions=Dict{Tuple{Int,Int128},Vector{Tuple{Int128,Float64}}}()
        for l in 3:k-1, key in keys(P[l+1])
            cc,da,db=decodificar(key,k-l+2,B)
            pairs=Tuple{Int128,Float64}[]
            transiciones(M,l,cc,da,db,(kn,pr)->push!(pairs,(kn,pr)))
            transitions[(l,key)]=pairs
        end
        for w0 in (3,4,5), key0 in keys(P[w0+1])
            admissible[w0+1][key0]>0 || continue
            initialstates+=1
            law=Dict(key0=>1.0)
            for l in w0:k-1
                largesthere=0.0; pure=0.0; winning=""
                for rec in records[l]
                    sa=sum(pr*get(rec.a,key,0.0) for (key,pr) in law)
                    sa>0 || continue
                    sc=sum(pr*sqrt(get(rec.b,key,0.0)) for (key,pr) in law)
                    ratio=sc/sa
                    if ratio>largesthere
                        largesthere=ratio; winning=rec.path
                    end
                    all(ch=='a' for ch in rec.path) && (pure=ratio)
                end
                if pure>0
                    comparisons+=1
                    excess=largesthere/pure
                    if excess>1+1e-9
                        worse+=1
                        if excess>largest
                            largest=excess
                            cc,da,db=decodificar(key0,k-w0+2,B)
                            witness=(w0=w0,l=l,c=cc,da=da,db=db,path=winning,pure=pure,mixed=largesthere)
                        end
                    end
                end
                nxt=Dict{Int128,Float64}()
                for (key,pr) in law, (kn,weight) in transitions[(l,key)]
                    nxt[kn]=get(nxt,kn,0.0)+pr*weight
                end
                law=nxt
            end
        end
        @printf(ROOTS_IO[],"CONDITIONED_J0 states=%d comparisons=%d mixed_beats_pure=%d max_Q_ratio=%.12f\n",initialstates,comparisons,worse,largest)
        println(ROOTS_IO[],"CONDITIONED_J0 witness=",witness)
        flush(ROOTS_IO[])
    end
end

function perfiles_filas()
    # Test del lema uniforme sobre TODOS los caminos a/c hasta profundidad 10.
    # A_p(g)=q*g+p*shift(g), C_p(g)=sqrt(q*g^2+p*shift(g)^2).
    # Se incluyen indicadores iniciales de intervalos de largo 2,3,5,8.
    tested=Ref(0); worst=Ref(0.0); gap=Ref(0.0)
    function visit(g,p,depth)
        tested[]+=1
        a=zeros(length(g)+1); c=zeros(length(g)+1)
        for j in eachindex(a)
            left=j<=length(g) ? g[j] : 0.0
            right=j>1 ? g[j-1] : 0.0
            a[j]=(1-p)*left+p*right
            c[j]=sqrt((1-p)*left^2+p*right^2)
        end
        mass=sum(g); mx=maximum(g)
        normratio=sum(c)/sum(a)
        cap=1+(sqrt(p)+sqrt(1-p)-1)*mx/mass
        @assert normratio<=cap+2e-14
        @assert mx/mass<=0.5+2e-14
        @assert abs(sum(a)/mass-1)<2e-14
        @assert sum(c)>=mass*(1-2e-14)
        imax=argmax(g)
        @assert all(g[j]<=g[j+1]+2e-14 for j in 1:imax-1)
        @assert all(g[j]>=g[j+1]-2e-14 for j in imax:length(g)-1)
        worst[]=max(worst[],normratio)
        gap[]=max(gap[],normratio-cap)
        depth==0 && return
        visit(a/maximum(a),p,depth-1)
        visit(c/maximum(c),p,depth-1)
    end
    for width in (2,3,5,8), p in (0.456,0.5,0.544)
        visit(ones(width),p,10)
    end
    @printf(ROOTS_IO[],"ROW_LEMMA paths=%d violations=0 worst_norm_ratio=%.12f universal_cap=%.12f max_roundoff=%.3e\n",
        tested[],worst[],(1+sqrt(2))/2,gap[])
    @printf(ROOTS_IO[],"ROW_LEMMA B_sharp<=%.12f X_sharp<=%.12f\n",((1+sqrt(2))/2)^2,
        0.5+log2((1+sqrt(2))/2))
    flush(ROOTS_IO[])
end

function main_raices()
    for (k,q) in [(6,3),(8,3)]
        raices_modelo(Modelo(k,q,0,1,true))
    end
    perfiles_filas()
end
if abspath(PROGRAM_FILE)==@__FILE__
    if length(ARGS)==1
        open(ARGS[1],"w") do io
            ROOTS_IO[]=io
            main_raices()
        end
    else
        main_raices()
    end
end
