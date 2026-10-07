include(joinpath(@__DIR__,"F_dens_dilucion.jl"))

function pure_budget(rows)
    n=length(rows); full=(UInt64(1)<<n)-1; b=0; fc=0
    for a in UInt64(1):full
        allowed=full ⊻ a; vertices=a; d=-1; regular=true
        while vertices!=0
            u=trailing_zeros(vertices)+1; allowed&=~rows[u]
            du=count_ones(rows[u]&a)
            d<0 ? (d=du) : (regular &= du==d)
            vertices&=vertices-1
        end
        b=max(b,min(count_ones(a),count_ones(allowed)))
        if regular
            seen=UInt64(1)<<trailing_zeros(a); front=seen
            while front!=0
                u=trailing_zeros(front)+1; front&=front-1
                new=rows[u]&a&~seen; seen|=new; front|=new
            end
            seen==a && (fc=max(fc,count_ones(a)))
        end
    end
    b,fc
end

function interface_count(s,r)
    initial=Tuple(vcat(s,zeros(Int,r)))
    law=Dict(initial=>big(1))
    for row in 1:s
        nxt=Dict{Tuple,BigInt}()
        for (counts,ways) in law
            take=zeros(Int,r+1)
            function choose(level,left,mult)
                if level>r
                    left==0 || return
                    dest=collect(counts)
                    for j in 1:r
                        dest[j]-=take[j]; dest[j+1]+=take[j]
                    end
                    any(dest[j]>0 && j-1+s-row<r for j in 1:r+1) && return
                    key=Tuple(dest)
                    nxt[key]=get(nxt,key,big(0))+ways*mult
                    return
                end
                for amount in 0:min(counts[level],left)
                    take[level]=amount
                    choose(level+1,left-amount,mult*binomial(counts[level],amount))
                end
            end
            choose(1,r,big(1))
        end
        law=nxt
    end
    get(law,Tuple(vcat(zeros(Int,r),s)),big(0))
end

function literal_columns(s,r)
    rowmasks=[mask for mask in 0:(1<<s)-1 if count_ones(mask)==r]
    counts=zeros(Int,s); histogram=Dict{Tuple,Int}()
    function visit(row)
        if row>s
            key=Tuple(counts); histogram[key]=get(histogram,key,0)+1
            return
        end
        for mask in rowmasks
            for j in 1:s; counts[j]+=(mask>>(j-1))&1; end
            visit(row+1)
            for j in 1:s; counts[j]-=(mask>>(j-1))&1; end
        end
    end
    visit(1); histogram
end

function run_interfaces(io)
    graphs=0; sharp=0
    for n in 1:5, code in 0:(1<<(n*(n-1)÷2))-1
        rows=graph_rows(n,code); f=maximum(regular_profile(rows)); b,fc=pure_budget(rows)
        @assert f<=fc+2b
        graphs+=1; sharp+=(b>0 && f==fc+2b)
    end
    println(io,"PURE_BUDGET graphs=$graphs equality_nonzero=$sharp failures=0"); flush(io)
    comparisons=0
    for s in 1:5
        r=s÷2; hist=literal_columns(s,r); balanced=get(hist,Tuple(fill(r,s)),0)
        exact=interface_count(s,r); @assert exact==balanced
        @assert balanced==maximum(values(hist))
        for (key,value) in hist, i in 1:s, j in 1:s
            key[i]>=key[j]+2 || continue
            dest=collect(key); dest[i]-=1; dest[j]+=1
            @assert get(hist,Tuple(dest),0)>=value
            comparisons+=1
        end
        @assert exact*big(s+1)^(s-1)>=big(binomial(s,r))^s
        println(io,"LITERAL s=$s r=$r matrices=$(sum(values(hist))) profiles=$(length(hist)) B=$exact failures=0")
        flush(io)
    end
    println(io,"SMOOTHING comparisons=$comparisons failures=0")
    for s in (2,4,6,8,10)
        r=s÷2; exact=interface_count(s,r)
        @assert exact*big(s+1)^(s-1)>=big(binomial(s,r))^s
        bits=Float64(s*s-log2(BigFloat(exact)))
        @printf(io,"INTERFACE s=%d r=%d B=%s cost_bits=%.9f pure_bits=%d ratio=%.9f\n",s,r,string(exact),bits,s*s,bits/(s*s))
        # Canfield--McKay 2005, Theorem 1(b), m=n=s, lambda=1/2.
        approx=BigFloat(binomial(big(s),r))^(2s)/BigFloat(binomial(big(s*s),s*s÷2)) *
               (BigFloat(s-1)/s)^(s-1)*exp(BigFloat(0.5))
        @printf(io,"CM2005 s=%d exact_over_asymptotic=%.12f lower_bits=%.9f upper_bits=%.9f\n",
                s,Float64(BigFloat(exact)/approx),s/2*log2(s/2+1),(2s-1)*log2(s+1))
        @assert s/2*log2(s/2+1)<=bits<=(2s-1)*log2(s+1)
        flush(io)
    end
    for h in 1:4
        k=1<<h; bits=k/2
        for j in 2:h
            s=1<<(j-1); b=interface_count(s,s÷2)
            bits+=(k÷(2s))*Float64(s*s-log2(BigFloat(b)))
        end
        bound=k*(h*(h+1)-1)/2
        @assert bits<=bound+1e-10
        @printf(io,"HIERARCHY k=%d cost_bits=%.9f bound_bits=%.9f failures=0\n",k,bits,bound)
    end
end

if abspath(PROGRAM_FILE)==@__FILE__
    if isempty(ARGS)
        run_interfaces(stdout)
    else
        open(run_interfaces,ARGS[1],"w")
    end
end
