# Verificaciones de las redacciones finales de (RAM). 2026-08-15.
# Documento: RAM_redacciones_finales_2026-08-15.md.
#
# CRITERIOS PREFIJADOS:
#  RF1 (Lema M, momento sin-reemplazo): para n in {30, 60}, s in 1..6, y 50 vectores w
#    con |w| <= M: |e_s(w)/C(n,s) - wbar^s| <= 2*s^2*M^s/n, con e_s exacto (racional).
#    0 fallas.
#  RF2 (chi2 ANCLADO, identidad exacta): en gnp(512), L de tamano 6, f arbitrario
#    (f = eps'_a centrado): sum_{S subset L} T_S(f)^2 = sum_tau (sum_{celda} f)^2 / p_tau
#    a 1e-9 relativo. [la base de R'(ii)(iii)]
#
# Uso: julia redacciones_finales_test.jl

using Random, Statistics

function rf1()
    rng = MersenneTwister(3)
    fallas = 0
    peor = 0.0
    for n in (30, 60), rep in 1:25
        M = 1.2
        w = [(2rand(rng) - 1) * M for _ in 1:n]
        wr = [rationalize(BigInt, x; tol = 1e-12) for x in w]
        wbar = sum(wr) / n
        # e_s exacto por DP
        e = zeros(Rational{BigInt}, 7)
        e[1] = 1
        for x in wr
            for s in 6:-1:1
                e[s+1] += e[s] * x
            end
        end
        for s in 1:6
            r = e[s+1] / binomial(big(n), big(s))
            err = abs(Float64(r - wbar^s))
            cota = 2 * s^2 * M^s / n
            err > cota && (fallas += 1)
            peor = max(peor, err / cota)
        end
    end
    println("RF1: fallas = $fallas   peor err/cota = $(round(peor, digits=3))",
            fallas == 0 ? "   OK" : "   !! FALLA")
    fallas == 0
end

function rf2()
    m = 512
    rng = MersenneTwister(9)
    A = falses(m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5
        A[u, v] = e; A[v, u] = e
    end
    q = [sum(A[v, :]) / m for v in 1:m]
    l = 6
    L = Int[]
    while length(L) < l
        x = rand(rng, 4:m)
        x in L || push!(L, x)
    end
    us = [u for u in 1:m if !(u in L) && u != 1]
    nu = length(us)
    # f = eps'_1 (ancla a = vertice 1), centrado global exacto sobre us
    f0 = [(A[u, 1] ? 1.0 : 0.0) for u in us]
    f = f0 .- mean(f0)
    # z por vertice
    Z = zeros(nu, l)
    tr_ = zeros(Int, nu)
    for (iu, u) in enumerate(us), (iv, v) in enumerate(L)
        x = A[u, v] ? 1.0 : 0.0
        Z[iu, iv] = (x - q[v]) / sqrt(q[v] * (1 - q[v]))
        A[u, v] && (tr_[iu] |= 1 << (iv - 1))
    end
    # lado 1: suma directa sobre S
    lhs = 0.0
    for Smask in 0:(1<<l)-1
        T = 0.0
        for iu in 1:nu
            p = f[iu]
            for iv in 1:l
                (Smask >> (iv - 1)) & 1 == 1 && (p *= Z[iu, iv])
            end
            T += p
        end
        lhs += T^2
    end
    # lado 2: celdas
    S2 = zeros(1 << l)
    for iu in 1:nu
        S2[tr_[iu]+1] += f[iu]
    end
    rhs = 0.0
    for t in 0:(1<<l)-1
        p = 1.0
        for (iv, v) in enumerate(L)
            p *= (t >> (iv - 1)) & 1 == 1 ? q[v] : 1 - q[v]
        end
        rhs += S2[t+1]^2 / p
    end
    err = abs(lhs - rhs) / rhs
    ok = err < 1e-9
    println("RF2: identidad anclada  lhs = $(round(lhs, digits=6))  rhs = $(round(rhs, digits=6))",
            "  err rel = $(round(err, sigdigits=2))", ok ? "   EXACTA" : "   !! FALLA")
    ok
end

function main()
    println("== Redacciones finales: RF1 (Lema M) + RF2 (chi2 anclado) ==")
    o1 = rf1()
    o2 = rf2()
    println(o1 && o2 ? "== TODO OK ==" : "== HAY FALLAS ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
