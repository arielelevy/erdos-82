# E2_valida.jl — valida el DP de perfiles contra fuerza bruta (tolerancia cero)
include(joinpath(@__DIR__, "E2_lib.jl"))
using Random

function randct(n::Int, rng, op::Symbol)
    n == 1 && return leaf()
    # partir n en ≥2 partes
    parts = Int[]; rem = n
    while rem > 0
        p = rand(rng, 1:max(1, min(rem, n - 1)))
        if isempty(parts) && p == n; p = n - 1; end
        push!(parts, p); rem -= p
    end
    if length(parts) == 1; parts = [n - 1, 1]; end
    other = op == :u ? :j : :u
    CT(op, [randct(p, rng, other) for p in parts])
end

function main()
    rng = MersenneTwister(20261111)
    nt = 0; nbad = 0
    for n in 1:13
        reps = n <= 10 ? 400 : (n <= 12 ? 120 : 40)
        for r in 1:reps
            t = randct(n, rng, rand(rng, (:u, :j)))
            T = cttable(t)
            adj = ctadj(t)
            B = brutetable(adj)
            nt += 1
            if T != B
                nbad += 1
                println("DIFERENCIA n=$n  ", ctstr(t))
            end
            # complemento
            Tc = tcompl(T)
            full = (UInt64(1) << n) - 1
            adjc = [(~adj[i]) & full & ~(UInt64(1) << (i-1)) for i in 1:n]
            if n <= 11
                Bc = brutetable(adjc)
                if Tc != Bc
                    nbad += 1
                    println("DIFERENCIA COMPLEMENTO n=$n  ", ctstr(t))
                end
            end
        end
        println("n=$n  acumulado: $nt cotrees, $nbad diferencias"); flush(stdout)
    end
    println("TOTAL cotrees=$nt diferencias=$nbad")
end
main()
