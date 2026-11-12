# Control de kappa* (Julia) para contrastar con HiGHS (B2_valida_kappa.py).
include(joinpath(@__DIR__, "B2_lib.jl"))
function main()
    rng = MersenneTwister(11)
    for K in (2, 3, 4, 5, 6), rep in 1:25
        w = rand(rng, K) .+ 0.05; w ./= sum(w)
        A = rand(rng, K, K); if rep % 4 == 0; A = round.(A .* 4) ./ 4; end
        Q = zeros(K, K)
        for i in 1:K, j in i:K; Q[i, j] = A[i, j]; Q[j, i] = A[i, j]; end
        s = spread(w, Q, K); s < 1e-3 && continue
        ws = WS(K); prep!(ws, w, K)
        mu0 = maximum(w) + 0.05 + 0.3 * rand(rng) * (1 - maximum(w) - 0.05)
        println(K, ";", join(w, ","), ";", join(vec(Q), ","), ";", mu0, ";", kappa_star!(ws, w, Q, K, s, mu0), ";", kappa_star!(ws, w, Q, K, s, 0.5))
    end
end
main()
