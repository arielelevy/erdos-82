# Frente D -- punto 5: familias dirigidas con h y F exactos (fuerza bruta sobre 2^n subconjuntos).
# Uso: julia -t 4 familias.jl OUTDIR
#  bases: H_r(G) = P4[rG,K_r[G],K_r[G],rG], Q_t[G] con cruce ciclo / bloques.
#  perturbaciones: todas las de 1 arista (toggle), todas las de 2 aristas si orden <= 16,
#  y k toggles aleatorios (k = 3..12, semilla fija) si orden <= 16.
include(joinpath(@__DIR__, "familias_lib.jl"))
using Random
using Printf

struct PRes
    spread::Int; h::Int; F::Int; prime::Bool; minclos::Int; mindist::Int
end

function evalg(adj::Vector{UInt32}, n::Int)
    h, F, _ = halving_F_brute(adj, n)
    pr, mc, _ = modules_pairs(adj, n)
    md, _ = mindist_of(adj, n)
    return PRes(spread_of(adj, n), h, F, pr, mc, md)
end

small_graphs(n) = begin
    out = Vector{UInt32}[]
    keys = UInt64[0]
    for k in 2:n
        keys = extend_level(keys, k, 1)
    end
    for key in keys
        push!(out, key_to_adj!(zeros(UInt32, n), key, n))
    end
    out
end

function bases()
    B = Tuple{String,Vector{UInt32},Int}[]
    for G in small_graphs(3)
        H, nh = build_Hr(G, 3, 1); push!(B, ("H_1(G3:" * adj_to_g6(G, 3) * ")=Q_2[G]", H, nh))
    end
    for G in small_graphs(4)
        H, nh = build_Hr(G, 4, 1); push!(B, ("H_1(G4:" * adj_to_g6(G, 4) * ")=Q_2[G]", H, nh))
    end
    for G in small_graphs(2)
        H, nh = build_Hr(G, 2, 2); push!(B, ("H_2(G2:" * adj_to_g6(G, 2) * ")", H, nh))
        H, nh = Qt_of_G(4, :ciclo, G, 2); push!(B, ("Q_4ciclo[G2:" * adj_to_g6(G, 2) * "]", H, nh))
    end
    for G in small_graphs(1)
        H, nh = build_Hr(G, 1, 2); push!(B, ("H_2(K1)=Q_4bloques", H, nh))
        H, nh = build_Hr(G, 1, 3); push!(B, ("H_3(K1)=Q_6bloques", H, nh))
        H, nh = build_Hr(G, 1, 4); push!(B, ("H_4(K1)=Q_8bloques", H, nh))
        H, nh = Qt_of_G(4, :ciclo, G, 1); push!(B, ("Q_4ciclo", H, nh))
        H, nh = Qt_of_G(6, :ciclo, G, 1); push!(B, ("Q_6ciclo", H, nh))
        H, nh = Qt_of_G(8, :ciclo, G, 1); push!(B, ("Q_8ciclo", H, nh))
    end
    for G in small_graphs(3)
        H, nh = build_Hr(G, 3, 2); push!(B, ("H_2(G3:" * adj_to_g6(G, 3) * ")", H, nh))
        H, nh = Qt_of_G(4, :ciclo, G, 3); push!(B, ("Q_4ciclo[G3:" * adj_to_g6(G, 3) * "]", H, nh))
    end
    for G in small_graphs(2)
        H, nh = build_Hr(G, 2, 3); push!(B, ("H_3(G2:" * adj_to_g6(G, 2) * ")", H, nh))
        H, nh = Qt_of_G(6, :ciclo, G, 2); push!(B, ("Q_6ciclo[G2:" * adj_to_g6(G, 2) * "]", H, nh))
    end
    return B
end

function run_batch(H::Vector{UInt32}, n::Int, flips::Vector{Vector{Tuple{Int,Int}}})
    res = Vector{PRes}(undef, length(flips))
    Threads.@threads for i in eachindex(flips)
        A = copy(H)
        for (a, b) in flips[i]
            flip!(A, a, b)
        end
        res[i] = evalg(A, n)
    end
    return res
end

function report(io, csv, name, n, base::PRes, mode, k, res::Vector{PRes})
    N = length(res)
    pr = [r for r in res if r.prime]
    np = [r for r in res if !r.prime]
    mret(v) = isempty(v) ? NaN : sum(r.h for r in v) / (n * length(v))
    mF(v) = isempty(v) ? NaN : sum(r.F for r in v) / length(v)
    f(x) = isnan(x) ? "--" : @sprintf("%.3f", x)
    up(v) = isempty(v) ? NaN : count(r -> r.h > base.h, v) / length(v)
    println(io, "| ", name, " | ", n, " | ", mode, " | ", k, " | ", N, " | ", f(base.h / n), " | ", base.F, " | ",
        f(length(pr) / N), " | ", f(mret(res)), " | ", f(minimum(r.h for r in res) / n), " | ", f(maximum(r.h for r in res) / n), " | ",
        f(mret(np)), " | ", f(mret(pr)), " | ", isempty(pr) ? "--" : f(minimum(r.h for r in pr) / n), " | ", f(up(np)), " | ", f(up(pr)), " | ",
        f(mF(res)), " | ", f(mF(pr)), " |")
    flush(io)
    agg = Dict{NTuple{6,Int},Int}()
    for r in res
        key = (r.spread, r.h, r.F, r.prime ? 1 : 0, r.minclos, r.mindist)
        agg[key] = get(agg, key, 0) + 1
    end
    for key in sort(collect(keys(agg)))
        println(csv, name, ",", n, ",", mode, ",", k, ",", join(key, ","), ",", agg[key])
    end
    flush(csv)
end

function main()
    outdir = ARGS[1]
    mkpath(outdir)
    io = open(joinpath(outdir, "familias_resumen.md"), "w")
    csv = open(joinpath(outdir, "familias_perturb.csv"), "w")
    println(csv, "base,orden,modo,k,spread,h,F,prime,minclausura,mindist,count")
    B = bases()
    println(io, "## Bases\n\n| base | orden | spread | D | h | retención | F | λ=F/log₂n | primo | menor clausura de par | mindist |\n|---|---|---|---|---|---|---|---|---|---|---|")
    bres = PRes[]
    for (name, H, n) in B
        t0 = time()
        h, F, _ = n >= 20 ? halving_F_brute_par(H, n) : halving_F_brute(H, n)
        pr, mc, _ = modules_pairs(H, n)
        md, _ = mindist_of(H, n)
        r = PRes(spread_of(H, n), h, F, pr, mc, md)
        push!(bres, r)
        println(io, "| ", name, " | ", n, " | ", r.spread, " | ", r.spread >> 1, " | ", r.h, " | ", @sprintf("%.3f", r.h / n), " | ", r.F, " | ",
            @sprintf("%.2f", r.F / log2(n)), " | ", r.prime ? "sí" : "no", " | ", r.minclos, " | ", r.mindist, " |")
        flush(io)
        println("base ", name, " n=", n, " h=", h, " F=", F, " t=", round(time() - t0, digits=1)); flush(stdout)
    end
    println(io, "\n## Perturbaciones\n\nColumnas: fracción de perturbados primos; retención media/mín/máx de todos los perturbados; retención media de los NO primos y de los primos; mínima entre primos; fracción con h mayor que la base (no primos / primos); F medio.\n")
    println(io, "| base | orden | modo | k | N | ret. base | F base | frac. primos | ret. media | ret. mín | ret. máx | ret. media no primos | ret. media primos | ret. mín primos | sube h (no primos) | sube h (primos) | F medio | F medio primos |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    flush(io)
    for (bi, (name, H, n)) in enumerate(B)
        base = bres[bi]
        base.spread > 1 || continue
        pairs = [(a, b) for a in 1:n for b in a+1:n]
        t0 = time()
        report(io, csv, name, n, base, "exhaustivo", 1, run_batch(H, n, [[p] for p in pairs]))
        if n <= 16
            fl2 = Vector{Tuple{Int,Int}}[]
            for i in eachindex(pairs), j in i+1:length(pairs)
                push!(fl2, [pairs[i], pairs[j]])
            end
            report(io, csv, name, n, base, "exhaustivo", 2, run_batch(H, n, fl2))
            rng = MersenneTwister(20261111 + bi)
            for k in (3, 4, 6, 8, 12)
                fl = Vector{Tuple{Int,Int}}[]
                for s in 1:400
                    push!(fl, pairs[randperm(rng, length(pairs))[1:k]])
                end
                report(io, csv, name, n, base, "aleatorio(400)", k, run_batch(H, n, fl))
            end
        end
        println("perturbaciones ", name, " t=", round(time() - t0, digits=1)); flush(stdout)
    end
    close(io); close(csv)
    println("FIN"); flush(stdout)
end
main()
