# Control del nucleo Julia contra HiGHS (B2_valida.py lee la salida). Instancias aleatorias y degeneradas.
include(joinpath(@__DIR__, "B2_lib.jl"))
function main()
    rng = MersenneTwister(7)
    for K in (2, 3, 4, 5, 6, 7, 8), rep in 1:(K <= 6 ? 40 : 10)
        w = rand(rng, K) .+ 0.05; w ./= sum(w)
        A = rand(rng, K, K)
        if rep % 4 == 0; A = round.(A .* 4) ./ 4; end            # degeneradas
        if rep % 5 == 0; w = fill(1.0 / K, K); end
        Q = zeros(K, K)
        for i in 1:K, j in i:K; Q[i, j] = A[i, j]; Q[j, i] = A[i, j]; end
        s = spread(w, Q, K)
        s < 1e-3 && continue
        r, ch, _ = eval_full(w, Q, K, [0.45, 0.30])
        println(K, ";", join(w, ","), ";", join(vec(Q), ","), ";", r, ";", ch[1], ";", ch[2])
    end
end
main()
