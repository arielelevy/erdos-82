using Printf

function graph_rows(n,code)
    rows=zeros(UInt64,n); bit=0
    for u in 1:n, v in u+1:n
        if ((code>>bit)&1)==1
            rows[u]|=UInt64(1)<<(v-1); rows[v]|=UInt64(1)<<(u-1)
        end
        bit+=1
    end
    rows
end

function complement_rows(rows)
    n=length(rows); full=(UInt64(1)<<n)-1
    [(~rows[u]) & (full ⊻ (UInt64(1)<<(u-1))) for u in 1:n]
end

function disjoint_rows(blocks)
    result=UInt64[]; offset=0
    for rows in blocks
        append!(result,[r<<offset for r in rows]); offset+=length(rows)
    end
    result
end

# Predicado literal: igualdad de grados sobre TODOS los subconjuntos.
function regular_profile(rows)
    n=length(rows); profile=zeros(Int,n)
    for subset in UInt64(1):(UInt64(1)<<n)-1
        vertices=subset; degree=-1; ok=true
        while vertices!=0
            u=trailing_zeros(vertices)+1
            d=count_ones(rows[u]&subset)
            if degree<0
                degree=d
            elseif d!=degree
                ok=false; break
            end
            vertices&=vertices-1
        end
        ok && (profile[degree+1]=max(profile[degree+1],count_ones(subset)))
    end
    profile
end

function main(io)
    checks=0; triplechecks=0; best_ratio=0.0
    for n in 1:5
        ng=1<<(n*(n-1)÷2)
        for code in 0:ng-1
            g=graph_rows(n,code); gc=complement_rows(g)
            pg=regular_profile(g); pc=regular_profile(gc)
            fg=maximum(pg); @assert maximum(pc)==fg
            h=disjoint_rows((g,gc)); ph=regular_profile(h); fh=maximum(ph)
            @assert fg<=fh<=2fg
            @assert fh==maximum(pg+pc)
            @assert ph[1:n]==pg+pc && all(==(0),ph[n+1:end])
            edges=sum(count_ones,h)÷2
            @assert edges==n*(n-1)÷2
            @assert 2edges*(2n-1)==n*(n-1)*(2n-1)
            best_ratio=max(best_ratio,fh/fg)
            if n<=4
                triple=disjoint_rows((g,g,g)); pt=regular_profile(triple)
                @assert maximum(pt)==3fg
                @assert pt[1:n]==3pg && all(==(0),pt[n+1:end])
                triplechecks+=1
            end
            checks+=1
        end
        @printf(io,"EXHAUSTIVE n=%d graphs=%d transformed_order=%d density=%.12f failures=0\n",n,ng,2n,(n-1)/(2*(2n-1)))
        flush(io)
    end
    @printf(io,"TOTAL complement_union=%d triple_union=%d max_FH_over_FG=%.12f failures=0\n",checks,triplechecks,best_ratio)
end

if abspath(PROGRAM_FILE)==@__FILE__
    if isempty(ARGS)
        main(stdout)
    else
        open(main,ARGS[1],"w")
    end
end
