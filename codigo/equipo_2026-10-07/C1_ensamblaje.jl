# C1, Codex, 2026-10-07. Instrumento exacto, autocontenido, sin gate.
using Random, Printf

const LIMIT = 24
bit(v) = UInt64(1) << (v - 1)
fullmask(n) = (UInt64(1) << n) - 1

function validate_graph(a)
    1 <= length(a) <= LIMIT || error("Orden fuera de 1:$LIMIT")
    full = fullmask(length(a))
    for v in eachindex(a)
        a[v] & ~full == 0 || error("Bits fuera del grafo")
        a[v] & bit(v) == 0 || error("Loop")
        for w in eachindex(a)
            ((a[v] & bit(w)) != 0) == ((a[w] & bit(v)) != 0) || error("Asimetria")
        end
    end
end

function degree(a, mask)
    mask == 0 && return -1
    todo = mask
    d = count_ones(a[trailing_zeros(todo)+1] & mask)
    todo &= todo-1
    while todo != 0
        v = trailing_zeros(todo)+1
        count_ones(a[v] & mask) == d || return -1
        todo &= todo-1
    end
    d
end

function regular_subsets(a)
    validate_graph(a)
    regular = Dict{UInt64,Int}()
    for mask in UInt64(1):fullmask(length(a))
        d = degree(a, mask)
        d >= 0 && (regular[mask] = d)
    end
    regular
end

# Sólo se enumeran partes regulares conocidas; evita 3^n particiones inútiles.
function build_hierarchy(regular)
    bysize = Dict{Int,Vector{UInt64}}()
    for mask in keys(regular)
        push!(get!(bysize, count_ones(mask), UInt64[]), mask)
    end
    good = Set{UInt64}()
    parents = Dict{UInt64,Tuple{UInt64,UInt64}}()
    for size in sort(collect(keys(bysize)))
        ispow2(size) || continue
        for mask in bysize[size]
            if size == 1
                push!(good, mask)
                continue
            end
            root = mask & (-mask)
            for left in get(bysize, size÷2, UInt64[])
                left & mask == left && left & root != 0 || continue
                left in good || continue
                right = mask ⊻ left
                right in good || continue
                regular[left] == regular[right] || continue
                push!(good, mask)
                parents[mask] = (left, right)
                break
            end
        end
    end
    good, parents, bysize
end

function has_split(mask, regular, bysize)
    size = count_ones(mask)
    iseven(size) || return false
    root = mask & (-mask)
    for left in get(bysize, size÷2, UInt64[])
        left & mask == left && left & root != 0 || continue
        right = mask ⊻ left
        haskey(regular, right) && regular[left] == regular[right] && return true
    end
    false
end

function measure(a)
    regular = regular_subsets(a)
    good, parents, bysize = build_hierarchy(regular)
    fm = first(keys(regular)); hm = first(good)
    fp2 = 1; fb = 1; fbp2 = 1
    for mask in keys(regular)
        size = count_ones(mask)
        size > count_ones(fm) && (fm = mask)
        ispow2(size) && (fp2 = max(fp2, size))
        has_split(mask, regular, bysize) || continue
        fb = max(fb, size)
        ispow2(size) && (fbp2 = max(fbp2, size))
    end
    for mask in good
        count_ones(mask) > count_ones(hm) && (hm = mask)
    end
    profile = zeros(Int, length(a))
    for (mask, d) in regular
        profile[d+1] = max(profile[d+1], count_ones(mask))
    end
    (F=count_ones(fm), FH=count_ones(hm), Fpow2=fp2, FB=fb,
     FBpow2=fbp2, Fmask=fm, Hmask=hm, profile=profile,
     regular=regular, good=good, parents=parents)
end

function complement(a)
    [fullmask(length(a)) ⊻ bit(v) ⊻ a[v] for v in eachindex(a)]
end

function literal(code, n)
    a = zeros(UInt64, n); pos = 0
    for v in 1:n, w in v+1:n
        if (code >> pos) & 1 == 1
            a[v] |= bit(w); a[w] |= bit(v)
        end
        pos += 1
    end
    a
end

function gnp(n, rng)
    a = zeros(UInt64, n)
    for v in 1:n, w in v+1:n
        if rand(rng, Bool)
            a[v] |= bit(w); a[w] |= bit(v)
        end
    end
    a
end

function cycles(lengths)
    a = zeros(UInt64, sum(lengths)); off = 0
    for len in lengths
        len >= 3 || error("Ciclo demasiado corto")
        for v in 1:len
            w = mod(v, len)+1
            a[off+v] |= bit(off+w); a[off+w] |= bit(off+v)
        end
        off += len
    end
    a
end

function disjoint(a, b)
    vcat(a, [row << length(a) for row in b])
end

# Predicado independiente: permutar todo el árbol binario sería redundante;
# enumerar submáscaras y grados desde matriz es suficiente para contrastar el DP.
function direct_hierarchy(a, mask, memo)
    haskey(memo, mask) && return memo[mask]
    size = count_ones(mask)
    size == 1 && return (memo[mask] = true)
    ispow2(size) && degree(a, mask) >= 0 || return (memo[mask] = false)
    root = mask & (-mask)
    left = (mask-1) & mask
    while left != 0
        if count_ones(left) == size÷2 && left & root != 0
            right = mask ⊻ left
            dl = degree(a, left)
            if dl >= 0 && dl == degree(a, right) &&
                direct_hierarchy(a, left, memo) && direct_hierarchy(a, right, memo)
                return (memo[mask] = true)
            end
        end
        left = (left-1) & mask
    end
    memo[mask] = false
end

function controls(io)
    graphs = 0; predicates = 0; transplants = 0
    for n in 1:5, code in UInt64(0):(UInt64(1) << (n*(n-1)÷2))-1
        a = literal(code, n); m = measure(a); mc = measure(complement(a))
        @assert m.F == mc.F && m.FH == mc.FH
        memo = Dict{UInt64,Bool}()
        for mask in UInt64(1):fullmask(n)
            @assert direct_hierarchy(a, mask, memo) == (mask in m.good)
            predicates += 1
        end
        @assert m.FH <= m.Fpow2 <= m.F
        @assert m.FH <= m.FBpow2 <= m.FB <= m.F
        # Identidad de perfiles en unión disjunta, contra enumeración completa.
        if n <= 4
            r = complement(cycles((3,5)))
            mr = measure(r); union = measure(disjoint(a, r))
            expected = vcat(m.profile, zeros(Int, 8)) + vcat(mr.profile, zeros(Int,n))
            @assert union.profile == expected
            @assert union.F == maximum(expected)
            @assert all(mr.profile[e+1] <= e+3 for e in 0:7)
            transplants += 1
        end
        graphs += 1
    end
    for t in (8,16)
        r = complement(cycles((3,t-3))); m = measure(r)
        @assert m.F == t && m.FH == t÷2
        println(io,"ODD_CYCLE_COMPLEMENT t=$t F=$(m.F) FH=$(m.FH) rows=$(join(r,','))")
    end
    # Aquí t>2L+2; el máximo es el R completo, único y sin bisección.
    for seed in 1:24
        a = gnp(7, MersenneTwister(seed)); ma = measure(a)
        ma.F < 7 || continue
        r = complement(cycles((3,13))); joined = measure(disjoint(a,r))
        @assert joined.F == 16 && joined.FH == 8
        @assert count(mask -> count_ones(mask)==16, keys(joined.regular)) == 1
        transplants += 1
    end
    println(io,"CONTROLS graphs=$graphs predicates=$predicates transplants=$transplants failures=0")
    flush(io)
end

function sample(io, count)
    println(io,"SAMPLE protocol=exact_all_subsets seeds=1:$count n=8:2:24 threads=$(Threads.nthreads())")
    flush(io)
    for n in 8:2:24, seed in 1:count
        a = gnp(n, MersenneTwister(10000n+seed)); started = time()
        m = measure(a)
        @printf(io,"GNP n=%d seed=%d F=%d FH=%d Fpow2=%d FB=%d FBpow2=%d Fmask=%d Hmask=%d seconds=%.4f rows=%s\n",
            n,seed,m.F,m.FH,m.Fpow2,m.FB,m.FBpow2,m.Fmask,m.Hmask,time()-started,join(a,','))
        flush(io)
    end
end

function input_rows(io, path)
    for line in eachline(path)
        isempty(strip(line)) && continue
        id, rows = split(line, '\t')
        a = parse.(UInt64, split(rows, ',')); m = measure(a)
        println(io,"CORPUS id=$id n=$(length(a)) F=$(m.F) FH=$(m.FH) Fpow2=$(m.Fpow2) FB=$(m.FB) FBpow2=$(m.FBpow2) Fmask=$(m.Fmask) Hmask=$(m.Hmask) rows=$rows")
        flush(io)
    end
end

function main()
    length(ARGS) >= 2 || error("Uso: controls|sample|rows log [count|rows.tsv]")
    mode, path = ARGS[1:2]
    open(path,"w") do io
        if mode == "controls"
            controls(io)
        elseif mode == "sample"
            sample(io, parse(Int, ARGS[3]))
        elseif mode == "rows"
            input_rows(io, ARGS[3])
        else
            error("Modo desconocido: $mode")
        end
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
