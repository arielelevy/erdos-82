# BK-K: espectro de los kernels de nivel K_w vs K_1 en hosts reales. 2026-08-14.
# Documento: SMOOTH_S2b_2026-08-14.md §A.
#
# Claim: lambda_max(K_w) <= lambda_max(K_1)*(1+chico) uniforme en w, con
# K_w(v,v') = Kraw_w(Delta_vv')/C(m,w) (diag = 1), y lambda_max(K_1) = O(B_spec).
# CRITERIO PREFIJADO (BK1): en G(m,1/2) y en el host de dos bloques del perfil
# (0.50/0.544), para w = 1..6: lambda_max(K_w) <= max(lambda_max(K_1), 1) * 1.1.
# (El 1.1 cubre la correccion Krawtchouk<->Hadamard O(w^2/m).) Si crece con w,
# la cota uniforme de S2b esta mal y ESE es el resultado.
#
# Uso: julia smooth_bkk_test.jl [m]

using LinearAlgebra, Random

function kraw_ratio(w::Int, d::Int, m::Int)
    # K_w(d; m)/C(m,w) con K_w = sum_j (-1)^j C(d,j) C(m-d, w-j)
    num = 0.0
    lgm = lgamma_v(m + 1) - lgamma_v(w + 1) - lgamma_v(m - w + 1)   # ln C(m,w)
    for j in 0:min(w, d)
        w - j <= m - d || continue
        lt = lgamma_v(d + 1) - lgamma_v(j + 1) - lgamma_v(d - j + 1) +
             lgamma_v(m - d + 1) - lgamma_v(w - j + 1) - lgamma_v(m - d - w + j + 1)
        num += (isodd(j) ? -1.0 : 1.0) * exp(lt - lgm)
    end
    num
end

"lgamma propio (Lanczos), sin SpecialFunctions"
function lgamma_v(x::Float64)
    g = 7.0
    c = [0.99999999999980993, 676.5203681218851, -1259.1392167224028,
        771.32342877765313, -176.61502916214059, 12.507343278686905,
        -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7]
    x < 0.5 && return log(pi / sin(pi * x)) - lgamma_v(1 - x)
    x -= 1
    a = c[1]
    t = x + g + 0.5
    for i in 2:9
        a += c[i] / (x + i - 1)
    end
    0.5 * log(2pi) + (x + 0.5) * log(t) - t + log(a)
end
lgamma_v(x::Int) = lgamma_v(Float64(x))

function espectro(A::Matrix{Int}, m::Int, nombre::String)
    D = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        d = 0
        for x in 1:m
            (x == u || x == v) && continue
            d += A[u, x] != A[v, x] ? 1 : 0
        end
        D[u, v] = d; D[v, u] = d
    end
    l1 = 0.0
    println("  [$nombre] m=$m")
    println("   w    lambda_max(K_w)   cota BK1")
    for w in 1:6
        K = zeros(m, m)
        for u in 1:m
            K[u, u] = 1.0
            for v in (u+1):m
                r = kraw_ratio(w, D[u, v], m - 2)
                K[u, v] = r; K[v, u] = r
            end
        end
        lm = maximum(eigvals(Symmetric(K)))
        w == 1 && (l1 = lm)
        cota = max(l1, 1.0) * 1.1
        println("   ", rpad(w, 4), rpad(round(lm, digits = 4), 18),
                round(cota, digits = 4), lm <= cota ? "   OK" : "   !! FALLA")
        flush(stdout)
    end
end

function main()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 512
    rng = MersenneTwister(97)
    A = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5 ? 1 : 0
        A[u, v] = e; A[v, u] = e
    end
    println("== BK-K: lambda_max(K_w) vs K_1, w=1..6 ==")
    espectro(A, m, "gnp 1/2")
    A2 = zeros(Int, m, m)
    for u in 1:m, v in (u+1):m
        pu = u <= m ÷ 2 ? 0.50 : 0.544
        pv = v <= m ÷ 2 ? 0.50 : 0.544
        e = rand(rng) < (pu + pv) / 2 ? 1 : 0
        A2[u, v] = e; A2[v, u] = e
    end
    espectro(A2, m, "dos bloques perfil")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
