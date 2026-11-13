# Gate GB de la Proposición N1 (C2 §5.2). Predicados reescritos desde el enunciado.
# Q no etiquetado de orden q, G no etiquetado de orden n, H = Q[G], h_D por fuerza bruta.
include(joinpath(@__DIR__, "gb_common.jl"))
using Printf

function run(pairs_spec)
    io = stdout
    tasks = Tuple{Vector{UInt32},Vector{UInt32}}[]
    for (q, n) in pairs_spec
        UQ = unlabeled(q); UG = unlabeled(n)
        for Q in UQ, G in UG
            push!(tasks, (Q, G))
        end
    end
    println(io, "pares totales: ", length(tasks)); flush(io)
    N = length(tasks)
    res = Vector{Any}(undef, N)
    Threads.@threads for i in 1:N
        Q, G = tasks[i]
        q = length(Q); n = length(G)
        H = substitute(Q, G)
        m = q*n
        sQ = spr(Q); sG = spr(G); sH = spr(H)
        hH = hD_from_profile(spread_profile(H))
        hG = hD_from_profile(spread_profile(G))
        hQ = hD_from_profile(spread_profile(Q))
        AH = Aexp(hH, m, sH); AG = Aexp(hG, n, sG); AQ = Aexp(hQ, q, sQ)
        FH = hH[1]; FG = hG[1]; FQ = hQ[1]
        okspr = sH == n*sQ + sG
        ok1 = true; okA1 = true; okF = true; ok2 = true; marg2 = Inf
        if sQ == 0
            for D in 0:m-1
                hg = D <= n-1 ? hG[D+1] : n
                if hH[D+1] < q*hg; ok1 = false; end
            end
            if sG >= 2 && AH < AG - 1e-12; okA1 = false; end
            if FH < FQ*FG; okF = false; end
        else
            Dp = max(sG, 1)
            if sH >= 2 && Dp < sH
                bound = 1 - log(q/2)/log(sH/Dp)
                marg2 = AH - bound
                if marg2 < -1e-12; ok2 = false; end
            end
        end
        # «no crea»: A(H) por debajo de A de ambos factores definidos
        defs = filter(!isnan, [AQ, AG])
        crea = (!isnan(AH) && !isempty(defs) && AH < minimum(defs) - 1e-12)
        res[i] = (q, n, sQ, sG, sH, AH, AQ, AG, okspr, ok1, okA1, okF, ok2, marg2, crea, Q, G, FH, FQ, FG)
    end
    # resumen
    nspr = count(r -> !r[9], res); n1 = count(r -> !r[10], res); nA1 = count(r -> !r[11], res)
    nF = count(r -> !r[12], res); n2 = count(r -> !r[13], res)
    reg = count(r -> r[3] == 0, res); irr = N - reg
    @printf(io, "Q regular: %d pares, Q irregular: %d pares\n", reg, irr)
    @printf(io, "fallas spr(H)=n spr(Q)+s_G: %d\n", nspr)
    @printf(io, "fallas N1(1) h_D(H) >= q h_D(G): %d ; A(H)>=A(G): %d ; F(H)>=F(Q)F(G): %d\n", n1, nA1, nF)
    @printf(io, "fallas N1(2) A(H) >= 1-ln(q/2)/ln(s/spr+(G)): %d\n", n2)
    m2 = minimum(r -> r[14], res)
    @printf(io, "margen mínimo de N1(2) (A(H) - cota): %.6f\n", m2)
    nc = count(r -> r[15], res)
    @printf(io, "pares con A(H) < min(A(Q),A(G)) (\"crea\"): %d\n", nc)
    shown = 0
    for r in res
        if r[15] && shown < 15
            @printf(io, "  crea: q=%d n=%d sQ=%d sG=%d sH=%d A(H)=%.4f A(Q)=%.4f A(G)=%.4f Q=%s G=%s\n",
                r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], string(Int.(r[16])), string(Int.(r[17])))
            shown += 1
        end
    end
    # mínimo de A(H) por q,n y quién lo alcanza
    for (q, n) in pairs_spec
        sub = filter(r -> r[1] == q && r[2] == n && !isnan(r[6]), res)
        isempty(sub) && continue
        r = sub[argmin([x[6] for x in sub])]
        @printf(io, "q=%d n=%d: min A(H)=%.4f (sQ=%d sG=%d A(Q)=%.4f A(G)=%.4f)\n", q, n, r[6], r[3], r[4], r[7], r[8])
    end
    flush(io)
end

spec = [(3,1),(3,2),(3,3),(3,4),(3,5),(4,1),(4,2),(4,3),(4,4),(4,5),(5,1),(5,2),(5,3),(5,4),(6,1),(6,2),(6,3)]
@time run(spec)
