# Enumeracion EXACTA del ratio |T|/sum|eta| para w = 1 y w = 2, directamente de TD-F'.
# Paso 2bis del PLAN_T2_incondicional: verdad de referencia ANTES de tocar la DFT.
#
# TD-F' (TD_reparacion §3, Probado 0/4348):
#   J' := J0        si w PAR        J' := J0 u {a}   si w IMPAR
#   T(J0,tau) = sum_{F} eta_F * prod_{u in F\J0} chi_{J'}(u),  chi_{J'}(u) = (-1)^{|N(u) cap J'|}
#   eta_F     = sum_{pi in Pi(F)} (-1)^{w*pi_a + <tau,pi>}
#
# Especializando (J0 = {1..w}):
#   sum_{u in F\J0} |N(u) cap J0| = sum_{i in J0} (deg(i) - |N(i) cap J0|) == sum_i deg(i)  (mod 2)
#       porque sum_i |N(i) cap J0| = 2*(aristas dentro de J0) es PAR.
#   sum_{u in F\J0} [u~a] = alpha - sum_{i in J0} a_i .
# =>  w PAR  : signo = (-1)^{sum_i deg(i)}
#     w IMPAR: signo = (-1)^{sum_i deg(i) + alpha - sum_i a_i}
#
# CONTROL: en w = 1 esto debe dar (-1)^{d1 + alpha - a1}, que es EXACTAMENTE el sg de
# p1_puro.jl. Si el control falla, la especializacion esta mal y no se sigue.

function exacto_w(k::Int, w::Int)
    npar = k * (k - 1) ÷ 2
    pares = Tuple{Int,Int}[]
    for i in 1:k, j in (i+1):k
        push!(pares, (i, j))
    end
    NUM = zeros(Float64, 4); DEN = zeros(Float64, 4)
    compat = 0
    deg = zeros(Int, k)
    total = Int64(1) << npar
    for E in 0:(total-1)
        fill!(deg, 0)
        @inbounds for (idx, (i, j)) in enumerate(pares)
            if (E >> (idx - 1)) & 1 == 1
                deg[i] += 1; deg[j] += 1
            end
        end
        sdeg = 0
        @inbounds for i in 1:w; sdeg += deg[i]; end
        for am in 0:((1 << k) - 1)
            alpha = count_ones(am)
            sa = 0
            @inbounds for i in 1:w; sa += (am >> (i-1)) & 1; end
            # signo de TD-F', segun paridad de w
            expo = isodd(w) ? (sdeg + alpha - sa) : sdeg
            sg = (expo & 1) == 1 ? -1.0 : 1.0
            for bm in 0:((1 << k) - 1)
                beta = count_ones(bm)
                g = zeros(Int, 4)
                adm = false
                for pa in 0:1, pb in 0:1
                    q = alpha + pa
                    beta + pb == q || continue
                    s = 0; ok = true
                    @inbounds for i in 1:k
                        ti = q + 1 - (deg[i] + ((am >> (i-1)) & 1) + ((bm >> (i-1)) & 1))
                        if ti != 0 && ti != 1
                            ok = false; break
                        end
                        s += ti
                    end
                    (!ok || s + pa + pb != q + 1) && continue
                    adm = true
                    for tau in 0:3
                        t1 = tau & 1; t2 = (tau >> 1) & 1
                        bit = ((w + t1) * pa + t2 * pb) & 1     # <- la w entra aca
                        g[tau+1] += bit == 1 ? -1 : 1
                    end
                end
                adm || continue
                compat += 1
                @inbounds for tau in 1:4
                    NUM[tau] += g[tau] * sg
                    DEN[tau] += abs(g[tau])
                end
            end
        end
    end
    (NUM, DEN, compat)
end

function main()
    println("== EXACTO: ratio |T|/sum|eta| para w = 1 y w = 2, desde TD-F' ==")
    println("   rho_eff = ratio^{1/(k-w)}   |   vara de T1 = 0.90995\n")
    println(" k   w   tau=0 ratio   rho_eff    tau=1 ratio   rho_eff   compat")
    for k in 3:6
        for w in 1:2
            (N, D, c) = exacto_w(k, w)
            r0 = D[1] > 0 ? abs(N[1]) / D[1] : NaN
            r1 = D[2] > 0 ? abs(N[2]) / D[2] : NaN
            e0 = r0 > 0 ? r0^(1 / (k - w)) : 0.0
            e1 = r1 > 0 ? r1^(1 / (k - w)) : 0.0
            println(" ", k, "   ", w, "   ", rpad(round(r0, digits=6), 12), " ",
                    rpad(round(e0, digits=4), 9), " ", rpad(round(r1, digits=6), 12), " ",
                    rpad(round(e1, digits=4), 9), " ", c)
            flush(stdout)
        end
    end
    println("\nCONTROL (w=1 debe reproducir p1_puro.jl):")
    println("  p1_puro k=3 tau=0 ratio = 0.116279 ; k=4 -> 0.064378 ; k=5 -> 0.111111 ; k=6 -> 0.127038")
end

main()
