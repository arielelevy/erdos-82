# BK-K como lema: verificacion de las dos piezas nuevas de la prueba. 2026-08-14.
# Documento: SMOOTH_BKK_2026-08-14.md (redaccion del bookkeeping BK-K de SMOOTH_S2b §A).
#
# CRITERIOS PREFIJADOS:
#  BKL1 (cota de la recurrencia, exacta en racionales):
#    para n in {50, 200, 1000}, w in 1..10, Delta in 0..n:
#      |K_w(Delta;n)/C(n,w) - (1-2Delta/n)^w| <= w^2/(n-w).
#    PASS = 0 fallas. Si falla, la induccion del Lema BK-K.1 esta mal.
#  BKL2 (spike de densidad y centrado, host G(256, 0.6), seed 97):
#    (i)  lambda_max(K_1) >= 0.5*(2*qbar-1)^2*m   -- el spike EXISTE: la cota global
#         lambda_max = O(B_spec) sin hipotesis de densidad es IMPOSIBLE.
#    (ii) para xi = 1_{N(a)} - qhat_a (centrado empirico, 100 anclas a):
#         max_a xi' K_w xi / |xi|^2 <= 4*B_spec_emp + w^2 + 3   para w = 1..6.
#    Si (ii) falla, la salida rango-2/centrado del Lema BK-K.3 esta mal y ESE es el
#    resultado.
#
# Uso: julia smooth_bkk_lema.jl

using LinearAlgebra, Random

# ---------- BKL1: exacto en Rational{BigInt} ----------

function kraw_exact(w::Int, d::Int, n::Int)
    # K_w(d; n) = sum_j (-1)^j C(d,j) C(n-d, w-j), exacto
    s = big(0)
    for j in 0:min(w, d)
        w - j <= n - d || continue
        t = binomial(big(d), big(j)) * binomial(big(n - d), big(w - j))
        s += isodd(j) ? -t : t
    end
    s
end

function bkl1()
    fallas = 0
    peor = big(0) // big(1)
    for n in (50, 200, 1000), w in 1:10
        Cnw = binomial(big(n), big(w))
        cota = big(w)^2 // big(n - w)
        for d in 0:n
            r = kraw_exact(w, d, n) // Cnw
            mu = (big(n) - 2big(d)) // big(n)
            e = abs(r - mu^w)
            e > cota && (fallas += 1)
            ratio = e // cota
            ratio > peor && (peor = ratio)
        end
    end
    println("BKL1: fallas = $fallas   peor e/(w^2/(n-w)) = $(Float64(peor))",
            fallas == 0 ? "   OK" : "   !! FALLA")
    fallas == 0
end

# ---------- BKL2: host denso q = 0.6 ----------

function kraw_ratio_f(w::Int, d::Int, n::Int)
    Float64(kraw_exact(w, d, n) // binomial(big(n), big(w)))
end

function bkl2()
    m = 256
    q = 0.6
    rng = MersenneTwister(97)
    A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < q ? 1 : 0
        A[u, v] = e; A[v, u] = e
    end
    qbar = sum(A) / (m * (m - 1))
    # B_spec empirico: |Abar|^2/m con Abar = A - qbar*(J-I)
    Abar = Float64.(A) .- qbar .* (ones(m, m) .- I(m))
    Bspec = maximum(abs.(eigvals(Symmetric(Abar))))^2 / m
    # distancias de Hamming entre columnas, excluyendo u,v (convencion smooth_bkk_test)
    D = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        d = 0
        for x in 1:m
            (x == u || x == v) && continue
            d += A[u, x] != A[v, x] ? 1 : 0
        end
        D[u, v] = d; D[v, u] = d
    end
    n = m - 2
    println("BKL2: G($m, $q)  qbar_emp = $(round(qbar, digits=4))  ",
            "B_spec_emp = $(round(Bspec, digits=3))  spike teorico (2q-1)^2 m = ",
            round((2qbar - 1)^2 * m, digits = 1))
    ok = true
    # tabla de valores del kernel por distancia (memoizada)
    for w in 1:6
        rmemo = Dict{Int,Float64}()
        K = zeros(m, m)
        for u in 1:m
            K[u, u] = 1.0
            for v in (u+1):m
                r = get!(rmemo, D[u, v]) do
                    kraw_ratio_f(w, D[u, v], n)
                end
                K[u, v] = r; K[v, u] = r
            end
        end
        lm = maximum(eigvals(Symmetric(K)))
        # (ii) forma cuadratica centrada, 100 anclas
        rmax = 0.0
        for a in 1:100
            xi = zeros(m)
            na = 0
            for v in 1:m
                v == a && continue
                xi[v] = A[a, v]
                na += A[a, v]
            end
            qa = na / (m - 1)
            for v in 1:m
                v == a && continue
                xi[v] -= qa
            end
            rq = dot(xi, K * xi) / dot(xi, xi)
            rq > rmax && (rmax = rq)
        end
        cota2 = 4Bspec + w^2 + 3
        if w == 1
            spike_min = 0.5 * (2qbar - 1)^2 * m
            oki = lm >= spike_min
            println("  w=1: lambda_max = $(round(lm, digits=2))  (i) >= ",
                    round(spike_min, digits = 1), oki ? "  OK spike existe" : "  !! sin spike")
            ok &= oki
        end
        okii = rmax <= cota2
        println("  w=$w: lambda_max = $(rpad(round(lm, digits=3), 8)) ",
                "Rayleigh centrado max = $(rpad(round(rmax, digits=3), 8)) ",
                "cota (ii) = $(round(cota2, digits=2))", okii ? "   OK" : "   !! FALLA")
        ok &= okii
    end
    ok
end

function main()
    println("== BK-K lema: BKL1 (recurrencia exacta) + BKL2 (spike vs centrado) ==")
    o1 = bkl1()
    o2 = bkl2()
    println(o1 && o2 ? "== TODO OK ==" : "== HAY FALLAS ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
