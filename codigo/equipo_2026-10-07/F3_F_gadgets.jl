# F3 — F exacto de G' para los gadgets aleatorios de F3_gadgets.py (O2_F.jl como caja negra). SIN GATE.
include(joinpath(@__DIR__, "O2_F.jl"))

function main()
    dir = joinpath(@__DIR__, "F3_resultados")
    for f in sort(filter(x -> startswith(x, "gadgets_") && endswith(x, ".rows"), readdir(dir)))
        mF = match(r"_F(\d+)\.rows", f); F0 = parse(Int, mF.captures[1])
        res = Dict{Float64,Vector{Int}}()
        for l in eachline(joinpath(dir, f))
            t = split(l); N = parse(Int, t[1]); k = parse(Int, t[2]); pW = parse(Float64, t[3])
            adj = [parse(W, t[3 + i]) for i in 1:N]
            g = Grafo(N, adj)
            F, S, d = Fexacto(g)
            push!(get!(res, pW, Int[]), F)
        end
        for pW in sort(collect(keys(res)))
            v = sort(res[pW])
            println("{\"archivo\":\"$f\",\"F_G\":$F0,\"pW\":$pW,\"m\":$(length(v)),\"F_ext_min\":$(v[1]),\"F_ext_med\":$(v[(length(v)+1)÷2]),\"F_ext_max\":$(v[end])}")
            flush(stdout)
        end
    end
end
main()
