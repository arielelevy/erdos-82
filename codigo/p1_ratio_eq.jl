# (RATIO-EQ), primer test EXACTO: la distorsion C(k,p) sobre la ventana del perfil.
# 2026-08-14.
#
# Los hosts HOMOGENEOS bajo el perfil son G(m,p) con p en [0.50, 0.544] (la ventana de q
# tras post-AKS). La identidad de P1_puro (§1) vale para todo p: el aparato depende de
# C(k,2)+2k monedas ahora sesgadas p. => el ratio de P1 en G(m,p) es EXACTO por la misma
# arquitectura seq, con peso por clase de grados
#     w = mult * N(d) * p^{sum d/2} (1-p)^{C(k,2)-sum d/2} * prod_i p^{a_i+b_i}(1-p)^{2-a_i-b_i}
#
# CRITERIO PREFIJADO:
#   (RQ1) C(k,p) := ratio(k,p)/ratio(k,1/2) se mantiene ACOTADA POLINOMIALMENTE en k
#         sobre p en {0.51, 0.52, 0.53, 0.544}: |ln C(k,p)| <= A + B*ln k con B moderado
#         (no crecimiento lineal en k = exponencial). Se decide mirando ln C vs k.
#   Si (RQ1) CUMPLE: (RATIO-EQ) queda VERIFICADA EXACTA para los hosts homogeneos del
#   perfil — la parte inhomogenea queda como la unica pendiente (controlada por C1-E-c).
#   Si FALLA: la distorsion es exponencial ya en el caso homogeneo y (RATIO-EQ) esta en
#   problemas serios — ESE seria el resultado.
#
# Uso: julia p1_ratio_eq.jl [kmax]

include(joinpath(@__DIR__, "p1_puro_seq.jl"))    # ngraf memoizado

function nivel_k_p(k::Int, p::Float64)
    NUM = zeros(Float64, 4); DEN = 0.0
    est = [(a, b, lo) for a in 0:1, b in 0:1, lo in (true, false)][:]
    ne = length(est)
    fact = [factorial(big(i)) for i in 0:k]
    lfact = [Float64(log(x)) for x in fact]
    lp = log(p); lq = log(1 - p)
    npar = k * (k - 1) ÷ 2
    for pa in 0:1, pb in 0:1
        sg_tau0 = pa == 1 ? -1.0 : 1.0
        for q in 0:(2k)
            alpha = q - pa; beta = q - pb; L = q + 1 - pa - pb
            (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
            degof = [q + (lo ? 0 : 1) - a - b for (a, b, lo) in est]
            ok_e = [0 <= degof[j] <= k - 1 for j in 1:ne]
            cnts = zeros(Int, ne)
            function rec(j::Int, falta::Int, sa::Int, sb::Int, sl::Int)
                if j == ne
                    cnts[ne] = falta
                    falta > 0 && !ok_e[ne] && return
                    (a8, b8, l8) = est[ne]
                    SA = sa + falta * a8; SB = sb + falta * b8; SL = sl + falta * (l8 ? 1 : 0)
                    for j1 in 1:ne
                        ok_e[j1] || continue
                        (a1, b1, l1) = est[j1]
                        (SA + a1 == alpha && SB + b1 == beta && SL + (l1 ? 1 : 0) == L) || continue
                        d1 = degof[j1]
                        dv = Int[d1]
                        llmult = lfact[k]
                        for t in 1:ne
                            llmult -= lfact[cnts[t]+1]
                            for _ in 1:cnts[t]
                                push!(dv, degof[t])
                            end
                        end
                        sd = sum(dv)
                        isodd(sd) && continue
                        Ng = ngraf(dv)
                        Ng == 0 && continue
                        e = sd ÷ 2
                        # peso: grafos + monedas a,b sesgadas
                        lw = llmult + Float64(log(Ng)) + e * lp + (npar - e) * lq +
                             (alpha + beta) * lp + (2k - alpha - beta) * lq
                        w = exp(lw)
                        sg = ((alpha - a1 + d1) & 1) == 1 ? -1.0 : 1.0
                        NUM[1] += sg_tau0 * sg * w
                        DEN += w
                    end
                    return
                end
                if !ok_e[j]
                    cnts[j] = 0; rec(j + 1, falta, sa, sb, sl); return
                end
                (aj, bj, lj) = est[j]
                for c in 0:falta
                    cnts[j] = c
                    rec(j + 1, falta - c, sa + c * aj, sb + c * bj, sl + c * (lj ? 1 : 0))
                end
                cnts[j] = 0
            end
            rec(1, k - 1, 0, 0, 0)
        end
    end
    (abs(NUM[1]), DEN)
end

function main()
    kmax = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 14
    PS = (0.50, 0.51, 0.52, 0.53, 0.544)
    println("== (RQ1): distorsion C(k,p) = ratio(k,p)/ratio(k,1/2), EXACTA, ventana del perfil ==")
    println("   CONTROL: p=0.50 debe reproducir la serie exacta conocida.")
    EX = Dict(5 => 0.1111111, 8 => 0.0664594, 11 => 0.0695032, 14 => 0.063729)
    print(" k    ")
    for p in PS
        print(rpad("r(p=$p)", 13))
    end
    println(" |  C(k,0.52)   C(k,0.544)")
    for k in 5:kmax
        rs = Float64[]
        for p in PS
            n, d = nivel_k_p(k, p)
            push!(rs, n / d)
        end
        haskey(EX, k) && abs(rs[1] - EX[k]) / EX[k] > 1e-4 &&
            println("  !! CONTROL FALLA en k=$k: ", rs[1], " vs ", EX[k])
        print(" ", rpad(k, 4))
        for r in rs
            print(rpad(round(r, digits = 6), 13))
        end
        println(" |  ", rpad(round(rs[3] / rs[1], digits = 4), 11),
                round(rs[5] / rs[1], digits = 4))
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
