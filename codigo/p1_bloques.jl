# (RATIO-EQ), parte INHOMOGENEA: test de DOS BLOQUES con la inhomogeneidad maxima del
# perfil. 2026-08-14.
#
# Host: dos mitades con p_u = 0.50 (baja) / 0.544 (alta), arista con prob (p_u+p_v)/2
# => probs {0.50, 0.522, 0.544} — la ventana entera del perfil en un solo host.
# q_v del host: ~0.511 (bloque bajo) y ~0.533 (alto): AMBOS dentro de la ventana. Es el
# host inhomogeneo extremo que el perfil post-AKS permite.
#
# CRITERIO PREFIJADO:
#   (RQ2) para k = 5..10, el ratio MC del host de dos bloques cae en la banda
#         [0.75*min_hom, 1.25*max_hom], donde min/max_hom son los ratios EXACTOS
#         homogeneos sobre p en {0.50, 0.522, 0.544} (nivel_k_p), y el error MC se
#         reporta al lado. Si cae adentro: la distorsion inhomogenea maxima tambien es
#         O(1) y (RATIO-EQ) queda verificada en el caso extremo de dos bloques.
#         Si cae afuera: ESE es el resultado — la inhomogeneidad rompe la transferencia
#         y (RATIO-EQ) necesita la correccion en sum (q_v - qbar)^2 como termino real.
#
# Uso: julia --threads=N p1_bloques.jl [kmax] [ncompat_objetivo]

include(joinpath(@__DIR__, "sigma_core.jl"))     # mix, K1, K2 (host perezoso)
include(joinpath(@__DIR__, "p1_ratio_eq.jl"))    # nivel_k_p + ngraf

# ---- host perezoso de dos bloques ----
@inline function adj2(seed::UInt64, m::Int, u::Int, v::Int)::Int
    u == v && return 0
    a, b = u < v ? (u, v) : (v, u)
    h = mix((UInt64(a) * K1) ⊻ (UInt64(b) * K2) ⊻ (seed * 0x9E3779B1))
    pu = a < m ÷ 2 ? 0.50 : 0.544
    pv = b < m ÷ 2 ? 0.50 : 0.544
    ((h >> 11) / 9007199254740992.0 < (pu + pv) / 2) ? 1 : 0
end

"ratio MC en el host de dos bloques, plantillas frescas por muestra."
function mc_bloques(m::Int, k::Int, ncompat::Int, semilla::UInt64)
    nt = Threads.nthreads()
    NUM = zeros(Float64, nt); DEN = zeros(Float64, nt)
    seedH = UInt64(4014)
    Threads.@threads for t in 1:nt
        st = semilla ⊻ (UInt64(t) * 0x9E3779B97F4A7C15)
        F = Vector{Int}(undef, k)
        deg = Vector{Int}(undef, k)
        av = Vector{Int}(undef, k); bv = Vector{Int}(undef, k)
        obj = cld(ncompat, nt)
        hechos = 0
        while hechos < obj
            st = mix(st + 1); a = Int(st % UInt64(m))
            st = mix(st + 1); b = Int(st % UInt64(m))
            st = mix(st + 1); c = Int(st % UInt64(m))
            (a == b || b == c || a == c) && continue
            adj2(seedH, m, c, b) == 1 || continue
            adj2(seedH, m, a, b) == 0 || continue
            ok = true
            for i in 1:k
                tries = 0
                while true
                    tries += 1
                    if tries > 200; ok = false; break; end
                    st = mix(st + 1); v = Int(st % UInt64(m))
                    (v == a || v == b || v == c) && continue
                    rep = false
                    for j in 1:(i-1)
                        F[j] == v && (rep = true; break)
                    end
                    rep && continue
                    F[i] = v; break
                end
                ok || break
            end
            ok || continue
            fill!(deg, 0)
            for i in 1:k, j in (i+1):k
                if adj2(seedH, m, F[i], F[j]) == 1
                    deg[i] += 1; deg[j] += 1
                end
            end
            alpha = 0; beta = 0
            for i in 1:k
                av[i] = adj2(seedH, m, F[i], a); bv[i] = adj2(seedH, m, F[i], b)
                alpha += av[i]; beta += bv[i]
            end
            g0 = 0; adm = false
            for pa in 0:1, pb in 0:1
                q = alpha + pa
                beta + pb == q || continue
                s = 0; okp = true
                for i in 1:k
                    ti = q + 1 - (deg[i] + av[i] + bv[i])
                    if ti != 0 && ti != 1; okp = false; break; end
                    s += ti
                end
                (!okp || s + pa + pb != q + 1) && continue
                adm = true
                g0 += pa == 1 ? -1 : 1          # tau = 0
            end
            adm || continue
            hechos += 1
            sg = ((alpha - av[1] + deg[1]) & 1) == 1 ? -1.0 : 1.0
            NUM[t] += g0 * sg
            DEN[t] += abs(g0)
        end
    end
    (abs(sum(NUM)), sum(DEN))
end

function main()
    kmax = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 10
    ncomp = length(ARGS) >= 2 ? parse(Int, ARGS[2]) : 40_000
    m = 1 << 14
    println("== (RQ2): dos bloques {0.50, 0.522, 0.544} (inhomogeneidad maxima del perfil) ==")
    println("   MC con host perezoso m=2^14, $ncomp cores compatibles por k | banda homogenea EXACTA\n")
    println(" k    hom(0.50)   hom(0.522)  hom(0.544)  | 2bloques(MC)  SE_MC     banda [0.75min,1.25max]  veredicto")
    for k in 5:kmax
        rs = Float64[]
        for p in (0.50, 0.522, 0.544)
            n, d = nivel_k_p(k, p)
            push!(rs, n / d)
        end
        n2, d2 = mc_bloques(m, k, ncomp, UInt64(31000 + k))
        r2 = n2 / d2
        se = 1.0 / sqrt(d2)
        lo = 0.75 * minimum(rs); hi = 1.25 * maximum(rs)
        ver = (lo - 2se <= r2 <= hi + 2se) ? "DENTRO" : "FUERA"
        println(" ", rpad(k, 4), rpad(round(rs[1], digits = 5), 11), rpad(round(rs[2], digits = 5), 11),
                rpad(round(rs[3], digits = 5), 11), " | ", rpad(round(r2, digits = 5), 12),
                rpad(round(se, digits = 5), 9), " [", round(lo, digits = 4), ", ",
                round(hi, digits = 4), "]   ", ver)
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
