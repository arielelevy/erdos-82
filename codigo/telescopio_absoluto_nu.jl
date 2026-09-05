# Independiente del DP por histogramas: todos los grafos etiquetados de k=5.
using Random, Printf

bitsize(l)=l*(l+3)÷2

function subsets_abs(values,k)
    out=Vector{Vector{Int}}(); cur=Int[]
    function visit(start,left)
        if left==0
            push!(out,copy(cur)); return
        end
        for i in start:length(values)-left+1
            push!(cur,values[i]); visit(i+1,left-1); pop!(cur)
        end
    end
    visit(1,k); return out
end

function literal_terminal(mask,k,w)
    degrees=zeros(Int,k); da=0; db=0
    for u in 1:k
        offset=bitsize(u-1)
        for v in 1:u-1
            edge=(mask>>(offset+v-1))&1
            degrees[u]+=edge; degrees[v]+=edge
        end
        aa=(mask>>(offset+u-1))&1; bb=(mask>>(offset+u))&1
        da+=aa; db+=bb; degrees[u]+=aa+bb
    end
    da==1 && db==1 || return 0.0,0.0
    all(d in (2,3) for d in degrees) && count(==(2),degrees)==1 || return 0.0,0.0
    sign=iseven(count(==(3),degrees[1:w])) ? 1.0 : -1.0
    return 1.0,sign
end

function product_abs(k,w,io)
    mass=[zeros(1<<bitsize(l)) for l in 0:k]
    signed=[zeros(1<<bitsize(l)) for l in 0:k]
    roots=[zeros(1<<bitsize(l)) for l in 0:k-1]
    vY=[zeros(1<<bitsize(l)) for l in 0:k-1]
    vM=[zeros(1<<bitsize(l)) for l in 0:k-1]
    cov=[zeros(1<<bitsize(l)) for l in 0:k-1]
    for mask in 0:(1<<bitsize(k))-1
        mass[k+1][mask+1],signed[k+1][mask+1]=literal_terminal(mask,k,w)
    end
    for l in k-1:-1:0
        stride=1<<bitsize(l); npat=1<<(l+2)
        for idx in 1:stride
            sm=0.0; sy=0.0; sb=0.0; sy2=0.0; smy=0.0
            for pat in 0:npat-1
                idn=idx+pat*stride
                value=mass[l+2][idn]
                sm+=value; sy+=signed[l+2][idn]; sb+=value^2
                sy2+=signed[l+2][idn]^2; smy+=value*signed[l+2][idn]
            end
            mass[l+1][idx]=sm/npat; signed[l+1][idx]=sy/npat
            roots[l+1][idx]=sqrt(sb/npat)
            vY[l+1][idx]=sy2/npat-(sy/npat)^2
            vM[l+1][idx]=sb/npat-(sm/npat)^2
            cov[l+1][idx]=smy/npat-sm*sy/npat^2
        end
    end
    println(io,"PRODUCT k=$k w=$w patterns=$(1<<bitsize(k)) compatible=$(Int(sum(mass[k+1])))")
    initial=1<<bitsize(w); maxerror=0.0
    for base in 1:initial
        m0=mass[w+1][base]
        sp=m0>0 ? signed[w+1][base]/m0 : 0.0
        budget=0.0
        for l in w:k-1
            terms=0.0
            for idx in base:initial:length(vM[l+1])
                terms+=vY[l+1][idx]-2sp*cov[l+1][idx]+sp^2*vM[l+1][idx]
            end
            budget+=terms/(length(vM[l+1])÷initial)
        end
        discrepancy=abs(budget-m0*(1-sp^2))
        @assert discrepancy<1e-12
        maxerror=max(maxerror,discrepancy)
    end
    @printf(io,"PRODUCT_VARIANCE_BUDGET w=%d initial_states=%d failures=0 max_error=%.3e\n",w,initial,maxerror)
    return mass,signed,roots,vY,cov,vM
end

function encode_abs(A,T)
    mask=0
    for (u,vertex) in enumerate(T)
        offset=bitsize(u-1)
        for v in 1:u-1
            mask|=Int(A[vertex,T[v]])<<(offset+v-1)
        end
        mask|=Int(A[vertex,1])<<(offset+u-1)
        mask|=Int(A[vertex,2])<<(offset+u)
    end
    return mask+1
end

function direct_host(A,T,w)
    ds=[sum(A[u,v] for v in T)+A[u,1]+A[u,2] for u in T]
    sum(A[1,u] for u in T)==1 && sum(A[2,u] for u in T)==1 || return 0,0
    all(d in (2,3) for d in ds) && count(==(2),ds)==1 || return 0,0
    return 1,iseven(count(==(3),ds[1:w])) ? 1 : -1
end

function energy_abs(A,T,available)
    npat=1<<(length(T)+2); counts=zeros(Int,npat)
    for x in available
        x in T && continue
        pat=0
        for (i,u) in enumerate(vcat(T,[1,2]))
            pat|=Int(A[u,x])<<(i-1)
        end
        counts[pat+1]+=1
    end
    total=sum(counts)
    @assert total==length(available)-length(T)
    # Counts include all actual extensions; no restriction to compatible patterns.
    return max(0.0,npat*sum(c*c for c in counts)/total^2-1)
end

function check_abs(A,k,w,model,io)
    mass,signed,roots,vY,cov,vM=model
    vertices=collect(3:size(A,1)); cells=subsets_abs(vertices,w)
    errors=zeros(length(cells)); den=zeros(length(cells)); predicted=zeros(length(cells))
    Bs=zeros(length(cells),k-w)
    As=zeros(length(cells),k-w)
    localtests=0; zeroden=0; worst=0.0; badrelative=0; deterministic=0
    for (ci,cell) in enumerate(cells)
        free=setdiff(vertices,cell)
        base=encode_abs(A,cell); m0=mass[w+1][base]
        sp=m0>0 ? signed[w+1][base]/m0 : 0.0
        Z=zeros(k-w+1); Y=zeros(k-w+1)
        for l in w:k
            extensions=subsets_abs(free,l-w)
            for ext in extensions
                T=vcat(cell,ext); idx=encode_abs(A,T)
                Z[l-w+1]+=mass[l+1][idx]; Y[l-w+1]+=signed[l+1][idx]
                if l<k
                    energy=energy_abs(A,T,vertices)
                    Bs[ci,l-w+1]+=sqrt(energy)*roots[l+1][idx]
                    vm=vM[l+1][idx]
                    variance=vY[l+1][idx]-2sp*cov[l+1][idx]+sp^2*vm
                    @assert variance>=-1e-14
                    As[ci,l-w+1]+=sqrt(energy*max(variance,0.0))
                else
                    dm,dy=direct_host(A,T,w)
                    @assert dm==mass[l+1][idx] && dy==signed[l+1][idx]
                end
            end
            Z[l-w+1]/=length(extensions); Y[l-w+1]/=length(extensions)
            l<k && (Bs[ci,l-w+1]/=length(extensions))
            l<k && (As[ci,l-w+1]/=length(extensions))
        end
        @assert abs(Y[1]-sp*Z[1])<1e-14
        for j in 1:k-w
            bound=Bs[ci,j]
            @assert abs(Z[j+1]-Z[j])<=bound+1e-11
            @assert abs(Y[j+1]-Y[j])<=bound+1e-11
            @assert abs(Y[j+1]-sp*Z[j+1]-Y[j]+sp*Z[j])<=As[ci,j]+1e-11
            @assert As[ci,j]<=2bound+1e-11
            if Z[j]>0 && bound/Z[j]>0.5
                badrelative+=1
            end
            localtests+=2
        end
        errors[ci]=Y[end]-sp*Z[end]; den[ci]=Z[end]; predicted[ci]=sp*Z[end]
        @assert abs(errors[ci])<=2sum(Bs[ci,:])+1e-11
        @assert abs(errors[ci])<=sum(As[ci,:])+1e-11
        if abs(sp)==1
            deterministic+=1
            @assert sum(As[ci,:])<1e-12 && abs(errors[ci])<1e-12
        end
        @assert abs(sum(diff(Y-sp*Z))-errors[ci])<1e-13
        worst=max(worst,abs(errors[ci])/max(2sum(Bs[ci,:]),eps()))
        zeroden+=(Z[end]==0)
    end
    normden=sqrt(sum(abs2,den)); @assert normden>0
    lhs=sqrt(sum(abs2,errors))/normden
    rhs=2sum(sqrt(sum(abs2,Bs[:,j])) for j in 1:k-w)/normden
    centered=sum(sqrt(sum(abs2,As[:,j])) for j in 1:k-w)/normden
    actual=sqrt(sum(abs2,predicted+errors))/normden
    baseline=sqrt(sum(abs2,predicted))/normden
    @assert lhs<=rhs+1e-11
    @assert lhs<=centered+1e-11 && centered<=rhs+1e-11
    @assert actual<=baseline+rhs+1e-11
    @printf(io,"HOST m=%d w=%d cells=%d den_zero=%d local_checks=%d relative_bound_above_half=%d max_residual/bound=%.8f L2_error=%.8f L2_bound=%.8f sqrt_Lambda=%.8f baseline=%.8f\n",
            size(A,1),w,length(cells),zeroden,localtests,badrelative,worst,lhs,rhs,actual,baseline)
    @printf(io,"CENTERED m=%d w=%d deterministic_cells=%d bound=%.8f ratio_to_2B=%.8f\n",size(A,1),w,deterministic,centered,centered/max(rhs,eps()))
    return length(cells),localtests,badrelative
end

function main_abs(io)
    k=5; totalcells=0; totalchecks=0; totalbad=0
    for w in (2,4)
        model=product_abs(k,w,io)
        for m in (10,12), seed in 1:3
            rng=MersenneTwister(seed); A=falses(m,m)
            for u in 1:m,v in u+1:m
                A[u,v]=A[v,u]=rand(rng,Bool)
            end
            # Plant exactly the compatible k=5 core on vertices 3:7.
            for u in 3:7,v in u+1:7
                A[u,v]=A[v,u]=(u<=6 && v<=6)
            end
            for a in 1:2,u in 3:7
                A[a,u]=A[u,a]=(u==7)
            end
            nc,nt,nb=check_abs(A,k,w,model,io)
            totalcells+=nc; totalchecks+=nt; totalbad+=nb
        end
        flush(io)
    end
    println(io,"TOTAL cells=$totalcells local_checks=$totalchecks relative_bound_above_half=$totalbad failures=0")
end

if abspath(PROGRAM_FILE)==@__FILE__
    if isempty(ARGS)
        main_abs(stdout)
    else
        open(ARGS[1],"w") do io
            main_abs(io)
        end
    end
end
