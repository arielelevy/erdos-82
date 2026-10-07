# C1: conteo agregado de embeddings en un árbol binario etiquetado fijo.
# No confunde número de árboles con número de subconjuntos.
include("C1_ensamblaje.jl")

function embedding_counts(a)
    regular = regular_subsets(a)
    bysize = Dict{Int,Vector{UInt64}}()
    for mask in keys(regular)
        size = count_ones(mask)
        size in (1,2,4,8) || continue
        push!(get!(bysize,size,UInt64[]),mask)
    end
    weights = Dict{UInt64,Int128}()
    sums = Dict(2=>Int128(0),4=>Int128(0),8=>Int128(0))
    for size in (1,2,4,8)
        for mask in get(bysize,size,UInt64[])
            if size == 1
                weights[mask] = 1
                continue
            end
            total = Int128(0)
            # Partes ordenadas: no fijar raíz ni dividir por dos.
            for left in get(bysize,size÷2,UInt64[])
                left & mask == left || continue
                right = mask ⊻ left
                haskey(weights,left) && haskey(weights,right) || continue
                regular[left] == regular[right] || continue
                total += weights[left]*weights[right]
            end
            total > 0 && (weights[mask] = total)
            sums[size] += total
        end
    end
    sums
end

function literal_tree(a, order)
    length(order) == 1 && return true
    mask = foldl(|,(bit(v) for v in order);init=UInt64(0))
    degree(a,mask) >= 0 || return false
    middle = length(order)÷2
    left,right = order[1:middle],order[middle+1:end]
    lm = foldl(|,(bit(v) for v in left);init=UInt64(0))
    rm = mask ⊻ lm
    degree(a,lm) == degree(a,rm) && literal_tree(a,left) && literal_tree(a,right)
end

function permutation_count(a)
    n = length(a); used = falses(n); order = Int[]; total = 0
    function visit()
        if length(order) == n
            total += literal_tree(a,order)
            return
        end
        for v in 1:n
            used[v] && continue
            used[v]=true;push!(order,v);visit();pop!(order);used[v]=false
        end
    end
    visit()
    total
end

function controls_aggregate(io)
    for code in UInt64(0):UInt64(63)
        a = literal(code,4)
        z = embedding_counts(a)
        @assert z[4] == permutation_count(a)
        @assert z == embedding_counts(complement(a))
    end
    # Dos predicados propios: DP por subconjuntos vs permutación de hojas.
    for seed in 1:12
        a = gnp(8,MersenneTwister(seed))
        z = embedding_counts(a)
        @assert z[8] == permutation_count(a)
    end
    # Controles positivos necesarios: las doce muestras n=8 pueden dar cero.
    empty = zeros(UInt64,8)
    matching = [bit(isodd(v) ? v+1 : v-1) for v in 1:8]
    for a in (empty,complement(empty),matching,complement(matching))
        z = embedding_counts(a)
        @assert z[8] == permutation_count(a) && z[8] > 0
    end
    @assert embedding_counts(empty)[8] == factorial(8)
    @assert embedding_counts(cycles((3,5)))[8] == 0
    # Embeddings puros sobreviven al injerto; incluye cruces si los hay.
    for seed in 1:12
        a = gnp(5,MersenneTwister(seed)); b = cycles((3,))
        za,zb,z = embedding_counts(a),embedding_counts(b),embedding_counts(disjoint(a,b))
        @assert all(z[k] >= za[k]+zb[k] for k in (2,4,8))
    end
    println(io,"AGGREGATE_CONTROLS graphs_n4=64 permutations_n8=16 positive_n8=4 negative_cycles=1 transplants=12 discrepancies=0")
    flush(io)
end

function main_aggregate()
    length(ARGS)==1 || error("Uso C1_agregado.jl log")
    open(ARGS[1],"w") do io
        controls_aggregate(io)
        for line in eachline("codigo/equipo_2026-10-07/C1_gnp.log")
            startswith(line,"GNP ") || continue
            fields = Dict(split(token,'=';limit=2) for token in split(line)[2:end])
            a = parse.(UInt64,split(fields["rows"],','))
            z = embedding_counts(a)
            @assert (z[8]>0) == (parse(Int,fields["FH"])>=8)
            println(io,"AGGREGATE n=$(length(a)) seed=$(fields["seed"]) Z2=$(z[2]) Z4=$(z[4]) Z8=$(z[8])")
            flush(io)
        end
    end
end

main_aggregate()
