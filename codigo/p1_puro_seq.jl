# P1-puro por SUCESION DE GRADOS — llega a k=10..12. 2026-08-13.
#
# HECHO EXACTO que habilita esto (derivado, y verificable contra k<=9): el conjunto
# admisible de un core es SIEMPRE un singleton. Los cuatro combos (pa,pb) exigen
#   (0,0): q=alpha, beta=alpha,   d~ en {q,q+1},   #(d~=q) = alpha+1
#   (0,1): q=alpha, beta=alpha-1, d~ en {q,q+1},   #(d~=q) = alpha
#   (1,0): q=alpha+1, beta=alpha+1, d~ en {q+1,q+2}... (ventana {q,q+1} con q=alpha+1)
#   (1,1): q=alpha+1, beta=alpha
# y todo par es mutuamente excluyente (beta distinto, o la interseccion de ventanas
# fuerza #low imposible: p.ej. {(0,0),(1,1)} pide alpha = -1). => |g|=1 en toda la
# familia compatible y el denominador DESCOMPONE por combo.
#
# Entonces:  num_tau = sum_combos sign_tau * sum_{cores adm combo} sigma
#            den     = sum_combos count(combo)
# y por combo, el core queda determinado por: el estado (a_i, b_i, low_i) de cada
# vertice (que fija deg_i = q + [!low] - a_i - b_i) y un GRAFO con esa sucesion de
# grados. => peso = N(sucesion), el conteo clasico de grafos etiquetados por grados,
# computado por recursion memoizada (BigInt, exacto).
#
# GATE: reproducir los ratios exactos k=5..9 de la enumeracion/DP antes de leer k>=10.
#
# Uso: julia p1_puro_seq.jl [kmin] [kmax]

# ---------------- N(d): grafos etiquetados con sucesion d, memo exacto ----------------
const MEMO = Dict{Vector{Int},BigInt}()

"cuenta grafos etiquetados sobre |d| vertices con grados d (vector, se muta ordenado)."
function ngraf(d::Vector{Int})::BigInt
    n = length(d)
    dd = sort(d, rev = true)
    while !isempty(dd) && dd[end] == 0
        pop!(dd)
    end
    isempty(dd) && return big(1)
    (dd[1] > length(dd) - 1) && return big(0)
    isodd(sum(dd)) && return big(0)
    haskey(MEMO, dd) && return MEMO[dd]
    # conectar el vertice de mayor grado r con r de los restantes, agrupando por valor
    r = dd[1]; resto = dd[2:end]
    # clases por valor
    vals = unique(resto)
    cnt = [count(==(v), resto) for v in vals]
    nc = length(vals)
    tot = big(0)
    # elegir cuantos socios de cada clase: composicion (c_1..c_nc), 0<=c_j<=cnt_j, sum=r
    pick = zeros(Int, nc)
    function rec(j::Int, falta::Int)
        if j > nc
            falta != 0 && return
            # nueva sucesion: en cada clase, c_j copias de (v-1) y cnt_j - c_j de v
            nuevo = Int[]
            mult = big(1)
            for t in 1:nc
                mult *= binomial(big(cnt[t]), big(pick[t]))
                for _ in 1:pick[t]
                    push!(nuevo, vals[t] - 1)
                end
                for _ in 1:(cnt[t] - pick[t])
                    push!(nuevo, vals[t])
                end
            end
            any(<(0), nuevo) && return
            tot += mult * ngraf(nuevo)
            return
        end
        for c in 0:min(cnt[j], falta)
            pick[j] = c
            rec(j + 1, falta - c)
        end
        pick[j] = 0
    end
    rec(1, r)
    MEMO[dd] = tot
    tot
end

# ---------------- el aparato por combo ----------------
"""
num[tau], den para el nivel k. Por combo (pa,pb) y q:
vertice i tiene estado (a,b,low) => deg = q + (low ? 0 : 1) - a - b, en [0,k-1].
Restricciones: sum a = q-pa, sum b = q-pb, #low = q+1-pa-pb.
Vertice 1 distinguido (sigma usa a_1, deg_1). Peso = multinomial * N(sucesion).
"""
function nivel_k(k::Int)
    NUM = zeros(Float64, 4); DEN = 0.0
    est = [(a, b, lo) for a in 0:1, b in 0:1, lo in (true, false)][:]   # 8 estados
    ne = length(est)
    fact = [factorial(big(i)) for i in 0:k]
    for pa in 0:1, pb in 0:1
        # signos por tau: bit = ((1+t1)*pa + t2*pb) & 1
        sg_tau = [(((1 + (tau & 1)) * pa + ((tau >> 1) & 1) * pb) & 1) == 1 ? -1.0 : 1.0
                  for tau in 0:3]
        for q in 0:(2k)
            alpha = q - pa; beta = q - pb
            L = q + 1 - pa - pb
            (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
            # deg por estado
            degof = [q + (lo ? 0 : 1) - a - b for (a, b, lo) in est]
            ok_e = [0 <= degof[j] <= k - 1 for j in 1:ne]
            # composiciones de los k-1 vertices del resto sobre los 8 estados
            cnts = zeros(Int, ne)
            function rec(j::Int, falta::Int, sa::Int, sb::Int, sl::Int)
                if j == ne
                    cnts[ne] = falta
                    (falta >= 0 && ok_e[ne] || falta == 0) || return
                    falta > 0 && !ok_e[ne] && return
                    (a8, b8, l8) = est[ne]
                    SA = sa + falta * a8; SB = sb + falta * b8
                    SL = sl + falta * (l8 ? 1 : 0)
                    # vertice 1: probar los 8 estados
                    for j1 in 1:ne
                        ok_e[j1] || continue
                        (a1, b1, l1) = est[j1]
                        SA + a1 == alpha || continue
                        SB + b1 == beta || continue
                        SL + (l1 ? 1 : 0) == L || continue
                        d1 = degof[j1]
                        # sucesion completa
                        dv = Int[d1]
                        mult = fact[k]                     # (k-1)! en fact[k] (0-based)
                        for t in 1:ne
                            mult ÷= fact[cnts[t]+1]
                            for _ in 1:cnts[t]
                                push!(dv, degof[t])
                            end
                        end
                        Ng = ngraf(dv)
                        Ng == 0 && continue
                        w = Float64(mult * Ng)
                        sg = ((alpha - a1 + d1) & 1) == 1 ? -1.0 : 1.0
                        for tau in 1:4
                            NUM[tau] += sg_tau[tau] * sg * w
                        end
                        DEN += w
                    end
                    return
                end
                if !ok_e[j]
                    cnts[j] = 0
                    rec(j + 1, falta, sa, sb, sl)
                    return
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
    (NUM, DEN)
end

function main()
    kmin = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 5
    kmax = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 10
    EX = Dict(3 => 0.116279, 4 => 0.064378, 5 => 0.111111, 6 => 0.127038,
              7 => 0.0939348, 8 => 0.0664594, 9 => 0.0801081)
    println("== P1-puro por sucesion de grados (exacto; gate contra k<=9) ==")
    println(" k    ratio(tau=0)   exacto-previo  tasa      rho2 = sqrt(r_k/r_{k-2})")
    prev = Dict{Int,Float64}()
    for k in kmin:kmax
        t0 = time()
        num, den = nivel_k(k)
        r = abs(num[1]) / den
        prev[k] = r
        rho = haskey(prev, k - 2) ? sqrt(r / prev[k-2]) : NaN
        e = get(EX, k, NaN)
        println(" ", k, "   ", rpad(round(r, digits = 7), 13),
                "  ", rpad(isnan(e) ? "-" : round(e, digits = 7), 13),
                " ", rpad(round(r^(1 / (k - 1)), digits = 4), 8),
                " ", isnan(rho) ? "-" : round(rho, digits = 4),
                "   (", round(time() - t0, digits = 1), " s, memo=", length(MEMO), ")")
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
