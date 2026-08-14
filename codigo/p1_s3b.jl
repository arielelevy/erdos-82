# (S3b): no-degeneracion de las multiplicidades Xbar, Ybar — EXACTO en el modelo puro.
# 2026-08-14. Documento: SMOOTH_S3_2026-08-14.md §2.
#
# Xbar(key) = E[#{i: a_i=1, dtilde_i=q+1}] sobre el ensamble de ventana (q,alpha,beta,L);
# Ybar(key') con key' = (q,alpha-1,beta,L+1) y marca (a=0, dtilde=q). A p=1/2 el peso de
# una clase de conteos por estado es proporcional a mult * ngraf(d) (los factores 2^-*
# son constantes del ensamble). Estados: (a,b,lo) en {0,1}^2 x {low,high},
# deg(estado) = q + (lo?0:1) - a - b.
#
# CRITERIO PREFIJADO (S3B1): sobre los 4 combos de P1 (en su q dominante), el decaimiento
# de min(Xbar, Ybar) en k es A LO SUMO polinomial: la pendiente de ln(min) vs ln(k) en la
# mitad superior del rango es >= -2, y ln(min) vs k no muestra pendiente negativa
# constante (exponencial). Si hay decaimiento exponencial, (S3b) FALLA y ese es el
# resultado. Esperado: Xbar, Ybar = Theta(k).
#
# Uso: julia p1_s3b.jl [kmax]

include(joinpath(@__DIR__, "p1_puro_seq.jl"))    # ngraf memoizado

const EST = [(a, b, lo) for a in 0:1, b in 0:1, lo in (true, false)][:]

"suma de mult*ngraf y de mult*ngraf*marca sobre el ensamble (q,alpha,beta,L)"
function ensamble(k::Int, q::Int, alpha::Int, beta::Int, L::Int)
    ne = length(EST)
    degof = [q + (lo ? 0 : 1) - a - b for (a, b, lo) in EST]
    ok_e = [0 <= degof[j] <= k - 1 for j in 1:ne]
    lfact = [Float64(log(factorial(big(i)))) for i in 0:k]
    N = 0.0; MX = 0.0; MY = 0.0
    cnts = zeros(Int, ne)
    function rec(j::Int, falta::Int, sa::Int, sb::Int, sl::Int)
        if j == ne
            cnts[ne] = falta
            (falta == 0 || ok_e[ne]) || return
            (a8, b8, l8) = EST[ne]
            (sa + falta * a8 == alpha && sb + falta * b8 == beta &&
             sl + falta * (l8 ? 1 : 0) == L) || return
            dv = Int[]
            llm = lfact[k+1]
            for t in 1:ne
                llm -= lfact[cnts[t]+1]
                for _ in 1:cnts[t]
                    push!(dv, degof[t])
                end
            end
            isodd(sum(dv)) && return
            Ng = ngraf(sort(dv))
            Ng == 0 && return
            w = exp(llm + Float64(log(Ng)))
            nx = 0; ny = 0
            for t in 1:ne
                (at, bt, lt) = EST[t]
                (at == 1 && !lt) && (nx += cnts[t])
                (at == 0 && lt) && (ny += cnts[t])
            end
            N += w; MX += w * nx; MY += w * ny
            return
        end
        if !ok_e[j]
            cnts[j] = 0
            rec(j + 1, falta, sa, sb, sl)
            return
        end
        (aj, bj, lj) = EST[j]
        for c in 0:falta
            cnts[j] = c
            rec(j + 1, falta - c, sa + c * aj, sb + c * bj, sl + c * (lj ? 1 : 0))
            cnts[j] = 0
        end
    end
    rec(1, k, 0, 0, 0)
    (N, MX, MY)
end

function main()
    kmax = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 14
    println("== (S3b): Xbar, Ybar exactos en el modelo puro, combos P1 en q dominante ==")
    println(" k   combo(pa,pb)  q*   Xbar      Ybar'     min/k")
    for k in 5:kmax
        minx = Inf
        for pa in 0:1, pb in 0:1
            best = (0.0, 0, 0.0, 0.0)
            for q in 1:(2k-1)
                alpha = q - pa; beta = q - pb; L = q + 1 - pa - pb
                (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
                (N, MX, _) = ensamble(k, q, alpha, beta, L)
                N > best[1] || continue
                (N2, _, MY2) = ensamble(k, q, alpha - 1, beta, L + 1)
                N2 > 0 || continue
                best = (N, q, MX / N, MY2 / N2)
            end
            best[1] > 0 || continue
            xb, yb = best[3], best[4]
            mn = min(xb, yb)
            mn < minx && (minx = mn)
            println(" ", rpad(k, 4), rpad("($pa,$pb)", 13), rpad(best[2], 5),
                    rpad(round(xb, digits = 4), 10), rpad(round(yb, digits = 4), 10),
                    round(mn / k, digits = 4))
        end
        println("   -> min sobre combos: ", round(minx, digits = 4),
                "  (min/k = ", round(minx / k, digits = 4), ")")
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
