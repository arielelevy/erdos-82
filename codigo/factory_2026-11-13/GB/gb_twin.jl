# Gate GB, N1: el caso de spread 2 que N1(2) deja vacío. H = T[K2] o T[2K1] con spr(T) = 1
# tiene spr(H) = 2 y la cota de N1(2) es 1 - log2(q/2) <= 0 para q >= 4.
# Mide h_1(H)/|H|, F(H) y F(T) exactos (fuerza bruta) en T casi-regulares aleatorios.
using Printf, Random
include(joinpath(@__DIR__, "gb_common.jl"))

function rand_s1(rng, M)
    while true
        d = rand(rng, 2:M-4); j = rand(rng, 1:M-1)
        iseven(M*d + j) || continue
        target = shuffle!(rng, [i <= j ? d+1 : d for i in 1:M])
        adj = zeros(UInt32, M); rem = copy(target); ok = true
        while true
            order = sortperm(rem, rev=true); v = order[1]; r = rem[v]
            r == 0 && break
            cands = [u for u in order[2:end] if rem[u] > 0]
            length(cands) < r && (ok = false; break)
            for u in cands[1:r]
                adj[v] |= UInt32(1) << (u-1); adj[u] |= UInt32(1) << (v-1); rem[u] -= 1
            end
            rem[v] = 0
        end
        ok || continue
        for _ in 1:40*M*(d+1)
            a, b, c, e = rand(rng, 1:M, 4)
            length(unique((a,b,c,e))) == 4 || continue
            ((adj[a]>>(b-1))&1 == 1 && (adj[c]>>(e-1))&1 == 1 && (adj[a]>>(c-1))&1 == 0 && (adj[b]>>(e-1))&1 == 0) || continue
            adj[a] ⊻= (UInt32(1)<<(b-1)) | (UInt32(1)<<(c-1)); adj[b] ⊻= (UInt32(1)<<(a-1)) | (UInt32(1)<<(e-1))
            adj[c] ⊻= (UInt32(1)<<(e-1)) | (UInt32(1)<<(a-1)); adj[e] ⊻= (UInt32(1)<<(c-1)) | (UInt32(1)<<(b-1))
        end
        return adj
    end
end

function main()
    K2 = UInt32[2, 1]; I2 = UInt32[0, 0]
    for M in (6, 7, 8, 9, 10, 11)
        reps = M <= 9 ? 40 : 16
        out = Vector{Any}(undef, reps)
        Threads.@threads for t in 1:reps
            rng = MersenneTwister(82_000 + 100M + t)
            T = rand_s1(rng, M)
            pT = hD_from_profile(spread_profile(T))
            r = []
            for (nm, G) in (("K2", K2), ("2K1", I2))
                H = substitute(T, G)
                @assert spr(H) == 2
                pH = hD_from_profile(spread_profile(H))
                push!(r, (nm, pH[2] / (2M), pH[1], pT[1]))
            end
            out[t] = r
        end
        for nm in ("K2", "2K1")
            rows = [x for o in out for x in o if x[1] == nm]
            rmin = minimum(x[2] for x in rows); rmax = maximum(x[2] for x in rows)
            fr = maximum(x[3] / x[4] for x in rows)
            @printf("M=%d T[%s] (|H|=%d, %d muestras): h_1/|H| en [%.4f, %.4f]; max F(H)/F(T) = %.3f\n",
                M, nm, 2M, length(rows), rmin, rmax, fr)
        end
        flush(stdout)
    end
end
@time main()
