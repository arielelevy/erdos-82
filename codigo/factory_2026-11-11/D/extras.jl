# Frente D -- chequeos complementarios:
#  (1) los dos extremales del censo a n = 8 son exactamente Q_4 con sus dos cruces (comparacion por forma canonica);
#  (2) Q_t desnudo (G = K_1), t = 4..12, cruces ciclo y bloques: h, F, primalidad, descenso (dhalf, dquart si orden <= 16);
#  (3) Q_8: desglose de las perturbaciones de 1 arista por spread resultante.
include(joinpath(@__DIR__, "familias_lib.jl"))

function main()
    ws = CanonWS()
    K1 = zeros(UInt32, 1)
    for cr in (:ciclo, :bloques)
        H, n = Qt_of_G(4, cr, K1, 1)
        key = canon(H, n, ws)
        g6 = adj_to_g6(key_to_adj!(zeros(UInt32, n), key, n), n)
        println("(1) Q_4 ", cr, " -> graph6 canonico ", g6); flush(stdout)
    end
    for t in (4, 6, 8, 10, 12), cr in (:ciclo, :bloques)
        H, n = Qt_of_G(t, cr, K1, 1)
        h, F, _ = n >= 20 ? halving_F_brute_par(H, n) : halving_F_brute(H, n)
        pr, mc, _ = modules_pairs(H, n)
        md, _ = mindist_of(H, n)
        extra = ""
        if n <= 16
            s = gstats(H, n, zeros(UInt8, 1 << n), zeros(UInt8, 1 << n))
            (s.h == h && s.F == F && s.prime == pr) || error("instrumentos discrepan")
            extra = string(" dhalf=", s.dhalf, " dquart=", s.dquart, " #S_opt=", s.nopt)
        end
        println("(2) Q_", t, " ", cr, " orden=", n, " spread=", spread_of(H, n), " h=", h, " ret=", h / n, " F=", F,
            " primo=", pr, " mindist=", md, extra); flush(stdout)
    end
    for cr in (:ciclo, :bloques)
        H, n = Qt_of_G(8, cr, K1, 1)
        agg = Dict{Tuple{Int,Int},Int}()
        for a in 1:n, b in a+1:n
            A = copy(H); flip!(A, a, b)
            h, _, _ = halving_F_brute(A, n)
            k = (spread_of(A, n), h)
            agg[k] = get(agg, k, 0) + 1
        end
        for k in sort(collect(keys(agg)))
            println("(3) Q_8 ", cr, " +1 toggle: spread=", k[1], " D=", k[1] >> 1, " h=", k[2], " : ", agg[k], " perturbaciones")
        end
        flush(stdout)
    end
end
main()
