# C1, gate de C2. Instrumento propio: no importa C2 ni C1 previos.
# Corte: cualquier terna mal clasificada, grado desigual o cota falsa aborta.
using Printf

flag(v) = UInt64(1) << (v-1)

function matrix_graph(n, code)
    a = zeros(UInt64, n)
    index = 0
    for i in 1:n, j in i+1:n
        if (code >> index) & 1 == 1
            a[i] |= flag(j); a[j] |= flag(i)
        end
        index += 1
    end
    a
end

function exact_parameters(a)
    n = length(a); alpha = 0; regular = 0
    for mask in UInt64(1):((UInt64(1)<<n)-1)
        size = count_ones(mask)
        degrees = [count_ones(a[v] & mask) for v in 1:n if mask & flag(v) != 0]
        if all(d -> d == degrees[1], degrees)
            regular = max(regular, size)
        end
        all(==(0), degrees) && (alpha = max(alpha, size))
    end
    alpha, regular
end

function triples_literal(a)
    n = length(a); zero = 0; one = 0
    for x in 1:n, y in x+1:n, z in y+1:n
        a[x] ⊻ a[y] ⊻ a[z] == 0 || continue
        edges = [(a[x] & flag(y)) != 0, (a[x] & flag(z)) != 0, (a[y] & flag(z)) != 0]
        @assert all(==(edges[1]), edges)
        if edges[1]
            one += 1
        else
            zero += 1
        end
    end
    zero, one
end

function anchored_certificates(a)
    # Buscar parejas de vértices literalmente; luego colapsar clases de filas.
    groups = Dict{UInt64,Vector{Int}}()
    for v in eachindex(a)
        push!(get!(groups, a[v], Int[]), v)
    end
    multiplicity = maximum(length, values(groups))
    anchored = 0; maxselected = 0
    for x in eachindex(a)
        count = 0; selected = Int[]
        for y in eachindex(a), z in y+1:length(a)
            x != y && x != z || continue
            if a[y] ⊻ a[z] == a[x] && a[x] & flag(y) != 0
                @assert a[x] & flag(z) != 0 && a[y] & flag(z) != 0
                count += 1
            end
        end
        pairs = 0
        for (row, vertices) in groups
            partner = row ⊻ a[x]
            row < partner && haskey(groups, partner) || continue
            a[x] & flag(first(vertices)) != 0 || continue
            other = groups[partner]
            h = min(length(vertices), length(other))
            append!(selected, vertices[1:h]); append!(selected, other[1:h])
            pairs += length(vertices)*length(other)
        end
        @assert count == pairs
        @assert length(unique(selected)) == length(selected) && !(x in selected)
        mask = foldl(|, (flag(v) for v in selected); init=UInt64(0))
        @assert all(v -> count_ones(a[v] & mask) == length(selected)÷2, selected)
        @assert 2pairs <= multiplicity*length(selected)
        anchored += count
        maxselected = max(maxselected, length(selected))
    end
    anchored, maxselected, multiplicity
end

function edge_fiber_controls(a, regular, mu)
    groups = Dict{UInt64,Vector{Int}}()
    fibers = Dict{UInt64,Vector{Tuple{Int,Int}}}()
    for v in eachindex(a)
        push!(get!(groups,a[v],Int[]),v)
    end
    for y in eachindex(a), z in y+1:length(a)
        a[y] & flag(z) != 0 || continue
        push!(get!(fibers,a[y]⊻a[z],Tuple{Int,Int}[]),(y,z))
    end
    energy = 0; edges = 0
    for (difference,pairs) in fibers
        @assert difference != 0
        selected = Int[]; seen = Set{UInt64}()
        for (y,z) in pairs
            a[y] in seen && continue
            left,right = groups[a[y]],groups[a[z]]
            push!(seen,a[y]);push!(seen,a[z])
            size = min(length(left),length(right))
            append!(selected,left[1:size]);append!(selected,right[1:size])
        end
        mask = foldl(|,(flag(v) for v in selected);init=UInt64(0))
        @assert all(v -> difference & flag(v) != 0, selected)
        @assert all(v -> count_ones(a[v] & mask)==length(selected)÷2,selected)
        @assert length(selected)<=regular && 2length(pairs)<=mu*length(selected)
        edges += length(pairs);energy += length(pairs)^2
    end
    @assert 2energy <= mu*regular*edges
    edges,energy
end

function main()
    length(ARGS) == 1 || error("Uso: C1_gate_xor.jl log")
    open(ARGS[1], "w") do io
        total = 0; totals = [0,0]; energy_total=0
        for n in 1:6
            count = UInt64(1) << (n*(n-1)÷2)
            for code in UInt64(0):count-1
                a = matrix_graph(n, code)
                alpha, regular = exact_parameters(a)
                t0,t1 = triples_literal(a)
                anchored, selected, mu = anchored_certificates(a)
                @assert anchored == 3t1 && selected <= regular && mu <= alpha
                @assert 6t1 <= n*mu*regular <= n*alpha*regular
                edges,energy = edge_fiber_controls(a,regular,mu)
                @assert edges == sum(count_ones,a)÷2
                energy_total += energy
                totals .+= [t0,t1]; total += 1
            end
            println(io,"GATE n=$n graphs=$count discrepancies=0"); flush(io)
        end
        println(io,"TOTAL graphs=$total T0=$(totals[1]) T1=$(totals[2]) edge_energy=$energy_total discrepancies=0 threads=$(Threads.nthreads())")
        flush(io)
    end
end

main()
