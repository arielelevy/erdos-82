# El radio espectral de P1-puro: modelo-1 via seq (k<=22) + DFT de transferencia (k grande)
# 2026-08-14.
#
# CRITERIO PREFIJADO (nuevo, tras el cierre de JT-2-MW):
#  (R1) modelo-1 corrido por la arquitectura seq: |ratio_m1/ratio_exacto - 1| -> 0 en la
#       TENDENCIA k = 10..22, admitiendo anomalias aisladas de cancelacion (k=8 dio 32 %
#       pero k=9 dio 0,4 %: el criterio es la MEDIANA del error en ventanas de 4).
#  (R2) si (R1) pasa, rho_inf := lim tasa del modelo (DFT, k = 30..100) y el veredicto es
#       rho_inf_model vs 0.947 — etiquetado como DEL MODELO; el enlace modelo<->exacto es
#       (R1), numerico.
#
# La DFT: por vertice (resto) el peso es un polinomio en (u,v,t,zeta) con 8 monomios
# (u^a v^b t^low zeta^deg, coef b(deg), y para el numerador el twist (-1)^a); el total es
# transfer^(k-1) x (termino del vertice 1) con extraccion de coeficientes (alpha,beta,L)
# por raices de la unidad y paridad por zeta = +-1.

include(joinpath(@__DIR__, "p1_puro_seq.jl"))

# ---------- (R1): modelo-1 por la arquitectura seq ----------
function nivel_k_m1(k::Int)
    NUM = zeros(Float64, 4); DEN = 0.0
    b = [Float64(binomial(big(k - 1), big(d))) / Float64(big(2)^(k - 1)) for d in 0:(k-1)]
    est = [(a, bb, lo) for a in 0:1, bb in 0:1, lo in (true, false)][:]
    ne = length(est)
    fact = [factorial(big(i)) for i in 0:k]
    lfact = [Float64(log(x)) for x in fact]
    for pa in 0:1, pb in 0:1
        sg_tau0 = pa == 1 ? -1.0 : 1.0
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
                        stot = d1
                        llw = lfact[k]
                        for t in 1:ne
                            llw -= lfact[cnts[t]+1]
                            stot += cnts[t] * degof[t]
                        end
                        isodd(stot) && continue
                        lb = log(b[d1+1])
                        for t in 1:ne
                            cnts[t] > 0 && (lb += cnts[t] * log(b[degof[t]+1]))
                        end
                        w = exp(llw + lb) * 2.0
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
    (NUM, DEN)
end

# ---------- (R2): el modelo grande por DFT de la transferencia ----------
"""
ratio del modelo-1 a nivel k por extraccion de coeficientes con raices de la unidad.
Por (pa,pb,q): num,den = (1/M) sum_{u,v,t,zeta} w1(punto) * f(punto)^{k-1} * conj(fases)
con f = sum_estados b(deg)*(twist)*u^a v^b t^low zeta^(deg mod 2), M = (k+1)^3*2.
"""
function nivel_k_dft(k::Int)
    b = [Float64(binomial(big(k - 1), big(d))) / Float64(big(2)^(k - 1)) for d in 0:(k-1)]
    est = [(a, bb, lo) for a in 0:1, bb in 0:1, lo in (true, false)][:]
    ne = length(est)
    n1 = k + 1
    wu = [exp(2im * pi * j / n1) for j in 0:(n1-1)]
    NUM = 0.0; DEN = 0.0
    for pa in 0:1, pb in 0:1
        sg_tau0 = pa == 1 ? -1.0 : 1.0
        for q in 0:(2k)
            alpha = q - pa; beta = q - pb; L = q + 1 - pa - pb
            (0 <= alpha <= k && 0 <= beta <= k && 0 <= L <= k) || continue
            degof = [q + (lo ? 0 : 1) - a - bb for (a, bb, lo) in est]
            ok_e = [0 <= degof[j] <= k - 1 for j in 1:ne]
            accNs = zeros(ComplexF64, Threads.maxthreadid())
            accDs = zeros(ComplexF64, Threads.maxthreadid())
            Threads.@threads for iu in 1:n1
              tid = Threads.threadid()
              for iv in 1:n1, it in 1:n1, iz in 1:2
                u = wu[iu]; v = wu[iv]; t = wu[it]; z = iz == 1 ? 1.0 : -1.0
                fD = 0.0 + 0.0im; fN = 0.0 + 0.0im
                @inbounds for j in 1:ne
                    ok_e[j] || continue
                    (aj, bj, lj) = est[j]
                    d = degof[j]
                    mono = b[d+1] * (aj == 1 ? u : 1.0) * (bj == 1 ? v : 1.0) *
                           (lj ? t : 1.0) * (isodd(d) ? z : 1.0)
                    fD += mono
                    fN += (aj == 1 ? -mono : mono)          # twist (-1)^a
                end
                # potencia k-1 con log complejo (escala controlada)
                pD = fD == 0 ? 0.0im : exp((k - 1) * log(fD))
                pN = fN == 0 ? 0.0im : exp((k - 1) * log(fN))
                # vertice 1
                v1D = 0.0 + 0.0im; v1N = 0.0 + 0.0im
                @inbounds for j1 in 1:ne
                    ok_e[j1] || continue
                    (a1, b1, l1) = est[j1]
                    d1 = degof[j1]
                    mono = b[d1+1] * (a1 == 1 ? u : 1.0) * (b1 == 1 ? v : 1.0) *
                           (l1 ? t : 1.0) * (isodd(d1) ? z : 1.0)
                    v1D += mono
                    v1N += (isodd(d1) ? -mono : mono)       # sigma: (-1)^{deg1} (twist a en resto)
                end
                fase = conj(wu[mod(alpha * (iu - 1), n1)+1] * wu[mod(beta * (iv - 1), n1)+1] *
                            wu[mod(L * (it - 1), n1)+1])
                # paridad: proyector (1 + zeta)/2 con zeta = +-1 -> promedio con peso 1 (z=+1) y
                # la paridad global par se selecciona sumando ambos z sin fase extra
                accDs[tid] += fase * pD * v1D
                accNs[tid] += fase * pN * v1N
              end
            end
            accN = sum(accNs); accD = sum(accDs)
            M = Float64(n1)^3 * 2.0
            NUM += sg_tau0 * real(accN) / M * 2.0        # el *2 de la paridad del modelo
            DEN += real(accD) / M * 2.0
        end
    end
    (abs(NUM), DEN)
end

function main()
    EX = Dict(5 => 0.1111111, 6 => 0.1270382, 7 => 0.0939348, 8 => 0.0664594,
              9 => 0.0801081, 10 => 0.0851751, 11 => 0.0695032, 12 => 0.0548563,
              13 => 0.061257, 14 => 0.063729, 15 => 0.0547059, 16 => 0.0457026,
              17 => 0.0493932, 18 => 0.0508529, 19 => 0.0450059, 20 => 0.0389301,
              21 => 0.0413255, 22 => 0.0422881)
    modo = length(ARGS) >= 1 ? ARGS[1] : "r1"
    if modo == "r1"
        println("== (R1): modelo-1 por seq vs exacto, k = 5..22 ==")
        println(" k    ratio_m1     exacto       err.rel    tasa_m1")
        errs = Float64[]
        for k in 5:22
            num, den = nivel_k_m1(k)
            r = abs(num[1]) / den
            e = EX[k]
            er = abs(r - e) / e
            push!(errs, er)
            println(" ", k, "   ", rpad(round(r, digits = 6), 11), "  ",
                    rpad(round(e, digits = 6), 11), "  ", rpad(round(er, digits = 4), 8),
                    "  ", round(r^(1 / (k - 1)), digits = 4))
            flush(stdout)
        end
        med(v) = sort(v)[div(length(v) + 1, 2)]
        v1 = errs[6:9]; v2 = errs[10:13]; v3 = errs[14:18]
        println("\n  medianas del err.rel por ventanas: k=10-13: ",
                round(med(v1), digits = 4), "  k=14-17: ", round(med(v2), digits = 4),
                "  k=18-22: ", round(med(v3), digits = 4),
                "   -> (R1) ", med(v3) < med(v1) ? "CUMPLE" : "FALLA")
    elseif modo == "dft"
        println("== control DFT vs m1 (deben coincidir; despues k grande) ==")
        for k in (8, 12, 16)
            n1, d1 = nivel_k_m1(k)
            n2, d2 = nivel_k_dft(k)
            println(" k=", k, "  m1=", round(abs(n1[1]) / d1, digits = 6),
                    "  dft=", round(n2 / d2, digits = 6))
            flush(stdout)
        end
        println("\n== (R2): tasa del modelo a k grande ==")
        ks = length(ARGS) >= 2 ? [parse(Int,x) for x in split(ARGS[2], ",")] : [24, 28, 32, 40, 48, 60, 80]
        for k in ks
            t0 = time()
            n2, d2 = nivel_k_dft(k)
            r = n2 / d2
            println(" k=", k, "  ratio=", round(r, digits = 7), "  tasa=",
                    round(r^(1 / (k - 1)), digits = 4), "   (", round(time() - t0, digits = 1), " s)")
            flush(stdout)
        end
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
