# Autor: Codex, 2026-09-06. Instrumento autocontenido; no importa el DP previo.
using Printf

function degree_on(a, mask)
    degree = -1
    for v in eachindex(a)
        ((mask >> (v-1)) & 1) == 0 && continue
        dv = count_ones(a[v] & mask)
        degree == -1 ? (degree = dv) : (degree == dv || return -1)
    end
    degree
end

function split_count(a, mask; spectral=false)
    n = count_ones(mask)
    iseven(n) || return 0
    d = degree_on(a, mask)
    d >= 0 || return 0
    root = mask & (-mask)
    splits = 0
    sub = mask
    while sub != 0
        if count_ones(sub) == n÷2 && sub & root != 0
            other = mask ⊻ sub
            if spectral
                lam = nothing
                ok = true
                for v in eachindex(a)
                    ((mask >> (v-1)) & 1) == 0 && continue
                    xv = ((sub >> (v-1)) & 1) == 1 ? 1 : -1
                    value = xv * (count_ones(a[v]&sub)-count_ones(a[v]&other))
                    if lam === nothing
                        lam = value
                    elseif lam != value
                        ok = false; break
                    end
                end
                splits += ok
            else
                da = degree_on(a, sub)
                splits += da >= 0 && da == degree_on(a, other)
            end
        end
        sub = (sub-1) & mask
    end
    splits
end

function hierarchical(a, mask, memo)
    haskey(memo, mask) && return memo[mask]
    n = count_ones(mask)
    if n == 1
        return memo[mask] = true
    end
    if !ispow2(n) || degree_on(a, mask) < 0
        return memo[mask] = false
    end
    root = mask & (-mask)
    sub = mask
    while sub != 0
        if count_ones(sub) == n÷2 && sub & root != 0
            other = mask ⊻ sub
            da = degree_on(a, sub)
            if da >= 0 && da == degree_on(a, other) &&
               hierarchical(a, sub, memo) && hierarchical(a, other, memo)
                return memo[mask] = true
            end
        end
        sub = (sub-1)&mask
    end
    memo[mask] = false
end

function hierarchy_max(a)
    memo = Dict{UInt64,Bool}()
    best = 1
    for sub in UInt64(1):(UInt64(1)<<length(a))-1
        sz = count_ones(sub)
        sz > best && ispow2(sz) && hierarchical(a,sub,memo) && (best=sz)
    end
    best
end

function connected(a)
    seen=UInt64(1); front=seen
    while front != 0
        v=trailing_zeros(front)+1; front &= front-1
        new=a[v]&~seen; seen |= new; front |= new
    end
    count_ones(seen)==length(a)
end

function cycles(lengths)
    a=zeros(UInt64,sum(lengths)); offset=0
    for len in lengths
        for i in 1:len
            u=offset+i; v=offset+mod(i,len)+1
            a[u] |= UInt64(1)<<(v-1); a[v] |= UInt64(1)<<(u-1)
        end
        offset += len
    end
    a
end

function complement(a)
    full=(UInt64(1)<<length(a))-1
    [full ⊻ row ⊻ (UInt64(1)<<(v-1)) for (v,row) in enumerate(a)]
end

# Enumera cada grafo d-regular etiquetado una vez, fijando la fila menor pendiente.
function regular_graphs(visit,n,d)
    a=zeros(UInt64,n); rem=fill(d,n)
    function row(v)
        if v>n
            visit(a); return
        end
        rem[v]>=0 || return
        candidates=[w for w in v+1:n if rem[w]>0]
        need=rem[v]
        need<=length(candidates) || return
        function pick(pos,left)
            if left==0
                all(0<=rem[w]<=n-v-1 for w in v+1:n) || return
                row(v+1); return
            end
            length(candidates)-pos+1>=left || return
            for idx in pos:length(candidates)-left+1
                w=candidates[idx]
                a[v] |= UInt64(1)<<(w-1); a[w] |= UInt64(1)<<(v-1); rem[w]-=1
                pick(idx+1,left-1)
                a[v] &= ~(UInt64(1)<<(w-1)); a[w] &= ~(UInt64(1)<<(v-1)); rem[w]+=1
            end
        end
        pick(1,need)
    end
    row(1)
end

function main(io)
    # Control del generador contra TODOS los grafos etiquetados de seis vertices.
    literal=zeros(Int,6)
    for code in 0:(1<<15)-1
        a=zeros(UInt64,6); bit=0
        for v in 1:6, w in v+1:6
            if (code>>bit)&1==1
                a[v]|=UInt64(1)<<(w-1); a[w]|=UInt64(1)<<(v-1)
            end
            bit+=1
        end
        d=degree_on(a,UInt64(63)); d>=0 && (literal[d+1]+=1)
    end
    for d in 0:5
        seen=Set{Tuple}()
        regular_graphs(6,d) do a
            @assert degree_on(a,UInt64(63))==d
            push!(seen,Tuple(a))
        end
        @assert length(seen)==literal[d+1]
    end
    println(io,"GENERATOR n=6 literal_graphs=32768 regular_by_degree=$literal failures=0"); flush(io)
    for d in 0:7
        total=0; fail=0; conn=0; connfail=0; fullhier=0; witness=nothing
        regular_graphs(8,d) do a
            @assert degree_on(a,UInt64(255))==d
            cnt=split_count(a,UInt64(255))
            @assert cnt==split_count(a,UInt64(255);spectral=true)
            isconn=connected(a)
            total+=1; fail+=(cnt==0); conn+=isconn; connfail+=(isconn && cnt==0)
            fullhier+=hierarchical(a,UInt64(255),Dict{UInt64,Bool}())
            cnt==0 && witness===nothing && (witness=copy(a))
        end
        println(io,"REGULAR n=8 d=$d total=$total no_split=$fail connected=$conn connected_no_split=$connfail hierarchical=$fullhier failures=0")
        witness!==nothing && println(io,"WITNESS d=$d rows=$(Int.(witness))")
        flush(io)
    end
    for n in (8,16)
        a=cycles((3,n-3)); ac=complement(a); full=(UInt64(1)<<n)-1
        @assert split_count(a,full)==split_count(ac,full)==0
        @assert connected(ac)
        h=hierarchy_max(a); hc=hierarchy_max(ac)
        @assert h==hc==n÷2
        println(io,"ODD_CYCLES n=$n F=$n hierarchy=$h complement_hierarchy=$hc splits=0 complement_connected=true failures=0"); flush(io)
    end
end

if abspath(PROGRAM_FILE)==@__FILE__
    isempty(ARGS) ? main(stdout) : open(main,ARGS[1],"w")
end
