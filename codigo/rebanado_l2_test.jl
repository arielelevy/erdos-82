# Reparacion L2 del rebanado: la identidad chi2 del sublatico y las escalas. 2026-08-15.
# Documento: TRANS_rebanado_L2_2026-08-15.md.
#
# CRITERIOS PREFIJADOS:
#  PL2 (identidad chi2, exacta): en gnp(1024,1/2), para L aleatorio de tamanos
#    l in {6, 8, 10}:  sum_{u,u'} prod_{v in L}(1 + z_v(u)z_v(u')) = sum_tau N_tau^2/p_tau
#    a tolerancia relativa 1e-9. (Y ambos = sum_{S subset L} T_S^2 por el binomio.)
#  PL3 (escala): Q := (chi2 - m^2-diagonal... definido abajo) cumple Q*m/2^l in
#    [0.05, 20] para los tres l (la escala tipica 2^l/m del promedio E_L[Q]).
#  PL4 (celda tipica): para la celda de masa maxima tau*: |N/(m p) - 1| <= 10*sqrt(Q/p).
#    Se reporta la distribucion de R_tau (max, mediana ponderada).
#
# Uso: julia rebanado_l2_test.jl

using Random, Statistics

function main()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 1024
    rng = MersenneTwister(29)
    A = falses(m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5
        A[u, v] = e; A[v, u] = e
    end
    q = [sum(A[v, :]) / m for v in 1:m]
    println("== Reparacion L2: identidad chi2 + escalas, gnp($m, 1/2) ==")
    okall = true
    for l in (6, 8, 10)
        # L aleatorio y trazas de los u fuera de L
        L = Int[]
        while length(L) < l
            x = rand(rng, 1:m)
            x in L || push!(L, x)
        end
        us = [u for u in 1:m if !(u in L)]
        nu = length(us)
        # z_v(u) = (x - q_v)/sigma_v con x = 1[u ~ v]
        Z = zeros(nu, l)
        tr_ = zeros(Int, nu)
        for (iu, u) in enumerate(us)
            t = 0
            for (iv, v) in enumerate(L)
                x = A[u, v] ? 1.0 : 0.0
                Z[iu, iv] = (x - q[v]) / sqrt(q[v] * (1 - q[v]))
                A[u, v] && (t |= 1 << (iv - 1))
            end
            tr_[iu] = t
        end
        # lado 1: sum_{u,u'} prod (1 + z z')
        lhs = 0.0
        for i in 1:nu, j in 1:nu
            p = 1.0
            for k in 1:l
                p *= 1 + Z[i, k] * Z[j, k]
                p == 0.0 && break
            end
            lhs += p
        end
        # lado 2: sum_tau N^2/p_tau  (p_tau con prob q_v del bit observado)
        N = zeros(Int, 1 << l)
        for i in 1:nu
            N[tr_[i]+1] += 1
        end
        rhs = 0.0
        ptau = zeros(1 << l)
        for t in 0:(1<<l)-1
            p = 1.0
            for (iv, v) in enumerate(L)
                p *= (t >> (iv - 1)) & 1 == 1 ? q[v] : 1 - q[v]
            end
            ptau[t+1] = p
            rhs += N[t+1]^2 / p
        end
        okid = abs(lhs - rhs) / rhs < 1e-9
        okall &= okid
        # Q = chi2 normalizado menos el termino S = vacio:
        # sum_S (T_S/nu)^2 = lhs/nu^2 ; T_vacio = nu => restar 1
        Q = lhs / nu^2 - 1
        okq = 0.05 <= Q * nu / 2^l <= 20
        okall &= okq
        # celdas: R_tau = N/(nu*p) - 1
        Rs = [N[t+1] / (nu * ptau[t+1]) - 1 for t in 0:(1<<l)-1]
        imax = argmax(N)
        Rmax_cell = abs(Rs[imax])
        cota4 = 10 * sqrt(Q / ptau[imax])
        ok4 = Rmax_cell <= cota4
        okall &= ok4
        wmed = median(abs.(Rs))
        println(" l=$l: identidad rel.err=$(round(abs(lhs-rhs)/rhs, sigdigits=2)) ",
                okid ? "OK" : "!!", "   Q*m/2^l=$(round(Q*nu/2^l, digits=2)) ",
                okq ? "OK" : "!!", "   |R(tau_max)|=$(round(Rmax_cell, digits=3)) <= ",
                round(cota4, digits = 3), ok4 ? " OK" : " !!",
                "   mediana|R|=$(round(wmed, digits=3))")
    end
    println(okall ? "== PL2/PL3/PL4 OK ==" : "== HAY FALLAS ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
