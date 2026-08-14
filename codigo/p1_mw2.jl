# JT-2 segundo acto: la correccion de SEGUNDO ORDEN de MW, medida exacta y testeada.
# 2026-08-13.
#
# El primer orden (producto-binomial-con-paridad) fallo el gate en k=8 (32 %). La teoria
# MW dice que el segundo orden es una funcion de INVARIANTES de la sucesion — para
# p = 1/2, esencialmente la energia s2 = sum (d_i - (k-1)/2)^2. Aca no se recuerda la
# formula: SE LA MIDE contra el N(d) exacto (ngraf, BigInt) y se testea la hipotesis
# estructural
#     ln r(d) := ln[ N(d) / (2^{C(k,2)} * 2 * prod b(d_i) * 1[par]) ]  =  a_k + b_k * s2(d)
# por minimos cuadrados, con el spread residual como criterio:
#
# GATE-2 (prefijado):
#   (G2a) el ajuste lineal en s2 deja residuos con sd < 0.02 en ln r (la hipotesis de
#         invariantes es correcta), para k = 10, 14, 18.
#   (G2b) con la correccion puesta, el ratio del modelo-2 reproduce el exacto k = 5..22
#         con error relativo DECRECIENTE en k (el gate que el primer orden fallo).
#
# Uso: julia p1_mw2.jl

include(joinpath(@__DIR__, "p1_puro_seq.jl"))

# ---------- recolectar (s2, ln r) sobre las sucesiones que el aparato visita ----------
function coleccion(k::Int)
    pts = Dict{Vector{Int},Tuple{Float64,Float64}}()   # dv ordenado -> (s2, ln r)
    b = [Float64(binomial(big(k - 1), big(d))) / Float64(big(2)^(k - 1)) for d in 0:(k-1)]
    l2 = Float64(k * (k - 1) ÷ 2) * log(2.0)
    est = [(a, bb, lo) for a in 0:1, bb in 0:1, lo in (true, false)][:]
    ne = length(est)
    for pa in 0:1, pb in 0:1, q in 0:(2k)
        alpha = q - pa; beta = q - pb; L = q + 1 - pa - pb
        (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
        degof = [q + (lo ? 0 : 1) - a - bb for (a, bb, lo) in est]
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
                    dv = Int[degof[j1]]
                    for t in 1:ne, _ in 1:cnts[t]
                        push!(dv, degof[t])
                    end
                    isodd(sum(dv)) && continue
                    key = sort(dv)
                    haskey(pts, key) && continue
                    Ng = ngraf(dv)
                    Ng == 0 && continue
                    lb = sum(log(b[d+1]) for d in dv)
                    lnr = Float64(log(Ng)) - (l2 + log(2.0) + lb)
                    mu = (k - 1) / 2
                    s2 = sum((d - mu)^2 for d in dv)
                    pts[key] = (s2, lnr)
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
    collect(values(pts))
end

function ajuste(k::Int)
    pts = coleccion(k)
    n = length(pts)
    xs = [p[1] for p in pts]; ys = [p[2] for p in pts]
    mx = sum(xs) / n; my = sum(ys) / n
    sxx = sum((x - mx)^2 for x in xs)
    bcoef = sum((xs[i] - mx) * (ys[i] - my) for i in 1:n) / sxx
    acoef = my - bcoef * mx
    res = [ys[i] - (acoef + bcoef * xs[i]) for i in 1:n]
    sd = sqrt(sum(r^2 for r in res) / n)
    (acoef, bcoef, sd, n)
end

# ---------- nivel_k con pesos del modelo-2 ----------
function nivel_k_m2(k::Int, acoef::Float64, bcoef::Float64)
    NUM = zeros(Float64, 4); DEN = 0.0
    b = [Float64(binomial(big(k - 1), big(d))) / Float64(big(2)^(k - 1)) for d in 0:(k-1)]
    l2 = Float64(k * (k - 1) ÷ 2) * log(2.0)
    est = [(a, bb, lo) for a in 0:1, bb in 0:1, lo in (true, false)][:]
    ne = length(est)
    fact = [factorial(big(i)) for i in 0:k]
    for pa in 0:1, pb in 0:1
        sg_tau = [(((1 + (tau & 1)) * pa + ((tau >> 1) & 1) * pb) & 1) == 1 ? -1.0 : 1.0
                  for tau in 0:3]
        for q in 0:(2k)
            alpha = q - pa; beta = q - pb; L = q + 1 - pa - pb
            (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
            degof = [q + (lo ? 0 : 1) - a - bb for (a, bb, lo) in est]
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
                        mult = fact[k]
                        for t in 1:ne
                            mult ÷= fact[cnts[t]+1]
                            for _ in 1:cnts[t]
                                push!(dv, degof[t])
                            end
                        end
                        isodd(sum(dv)) && continue
                        mu = (k - 1) / 2
                        s2 = sum((d - mu)^2 for d in dv)
                        lb = sum(log(b[d+1]) for d in dv)
                        lw = log(Float64(mult)) + l2 + log(2.0) + lb + acoef + bcoef * s2
                        w = exp(lw)
                        sg = ((alpha - a1 + d1) & 1) == 1 ? -1.0 : 1.0
                        for tau in 1:4
                            NUM[tau] += sg_tau[tau] * sg * w
                        end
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
    (NUM, DEN)
end

function main()
    EX = Dict(5 => 0.1111111, 6 => 0.1270382, 7 => 0.0939348, 8 => 0.0664594,
              9 => 0.0801081, 10 => 0.0851751, 11 => 0.0695032, 12 => 0.0548563,
              13 => 0.061257, 14 => 0.063729, 15 => 0.0547059, 16 => 0.0457026,
              17 => 0.0493932, 18 => 0.0508529, 19 => 0.0450059, 20 => 0.0389301,
              21 => 0.0413255, 22 => 0.0422881)
    println("== (G2a): ln r = a + b*s2 — la hipotesis de invariantes, contra N(d) exacto ==")
    println(" k     a          b            sd(residuos)   #sucesiones")
    AB = Dict{Int,Tuple{Float64,Float64}}()
    for k in (10, 14, 18)
        a, bc, sd, n = ajuste(k)
        AB[k] = (a, bc)
        println(" ", k, "   ", rpad(round(a, digits = 5), 9), "  ", rpad(round(bc, digits = 7), 12),
                "  ", rpad(round(sd, digits = 5), 13), "  ", n,
                sd < 0.02 ? "   OK" : "   FALLA (G2a)")
        flush(stdout)
    end
    println("\n== (G2b): modelo-2 vs exacto (con (a,b) ajustados POR k, interp/extrap lineal) ==")
    # interpolar (a,b) linealmente en k a partir de los tres ajustes
    ks = sort(collect(keys(AB)))
    function ab(k)
        k <= ks[1] && return AB[ks[1]]
        k >= ks[end] && return AB[ks[end]]
        for i in 1:(length(ks)-1)
            if ks[i] <= k <= ks[i+1]
                t = (k - ks[i]) / (ks[i+1] - ks[i])
                a = AB[ks[i]][1] * (1 - t) + AB[ks[i+1]][1] * t
                b = AB[ks[i]][2] * (1 - t) + AB[ks[i+1]][2] * t
                return (a, b)
            end
        end
        AB[ks[end]]
    end
    println(" k    ratio_m2      exacto        err.rel     tasa_m2")
    for k in 5:22
        a, bc = ab(k)
        num, den = nivel_k_m2(k, a, bc)
        r = abs(num[1]) / den
        e = EX[k]
        println(" ", k, "   ", rpad(round(r, digits = 6), 12), "  ",
                rpad(round(e, digits = 6), 12), "  ",
                rpad(round(abs(r - e) / e, digits = 4), 9), "  ",
                round(r^(1 / (k - 1)), digits = 4))
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
