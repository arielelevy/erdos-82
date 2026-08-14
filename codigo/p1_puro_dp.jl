# P1 exacto en host puro por DP — extiende p1_puro.jl a k=8. 2026-08-13.
#
# La enumeracion bruta es 2^{C(k,2)+2k}: k=7 tardo 266 s, k=8 seria 2^44 (imposible).
# DP con CANONICALIZACION: la suma sobre (am,bm) es invariante bajo permutaciones de las
# posiciones 2..k (permutar deg y los bits de am,bm a la vez es biyeccion del espacio),
# y sigma = (-1)^{(alpha-a1)+deg1} solo usa alpha, a1, deg1. => basta el histograma de
#     clave = (deg1, multiset{deg2..degk})
# sobre las 2^{C(k,2)} configuraciones internas (fase 1), y despues un solo barrido de
# claves x 4^k pares (am,bm) con el peso del histograma (fase 2).
#   k=8: fase 1 = 2^28 = 268M configs; claves <= 8*C(14,7) = 27456; fase 2 = 27k x 65k.
#
# VALIDACION OBLIGATORIA: reproducir el ratio exacto de la enumeracion bruta en k=6 y k=7
# (0.127038 / 0.0939348 a tau=0) ANTES de leer k=8.
#
# Uso: julia --threads=N p1_puro_dp.jl [kmax]

# ---------------- fase 1: histograma de (deg1, sorted deg2..k) ----------------
function fase1(k::Int)
    npar = k * (k - 1) ÷ 2
    pares = Tuple{Int,Int}[]
    for i in 1:k, j in (i+1):k
        push!(pares, (i, j))
    end
    nt = Threads.nthreads()
    dicts = [Dict{UInt64,Int64}() for _ in 1:nt]
    total = Int64(1) << npar
    Threads.@threads for t in 1:nt
        lo = div((t - 1) * total, nt); hi = div(t * total, nt)
        deg = zeros(Int, k)
        d = dicts[t]
        rest = zeros(Int, k - 1)
        for E in lo:(hi-1)
            fill!(deg, 0)
            @inbounds for (idx, (i, j)) in enumerate(pares)
                if (E >> (idx - 1)) & 1 == 1
                    deg[i] += 1; deg[j] += 1
                end
            end
            @inbounds for i in 2:k
                rest[i-1] = deg[i]
            end
            sort!(rest)
            key = UInt64(deg[1])
            @inbounds for v in rest
                key = key * UInt64(k) + UInt64(v)   # base k (deg <= k-1)
            end
            d[key] = get(d, key, 0) + 1
        end
    end
    H = Dict{UInt64,Int64}()
    for d in dicts, (kk, v) in d
        H[kk] = get(H, kk, 0) + v
    end
    H
end

# ---------------- fase 2: barrido (am, bm) sobre las claves ----------------
function fase2(k::Int, H::Dict{UInt64,Int64})
    claves = collect(keys(H))
    nt = Threads.nthreads()
    NUM = zeros(Float64, 4, nt); DEN = zeros(Float64, 4, nt)
    COMPAT = zeros(Float64, nt)
    Threads.@threads for t in 1:nt
        deg = zeros(Int, k)
        g = zeros(Int, 4)
        for ci in t:nt:length(claves)
            key = claves[ci]
            w = Float64(H[key])
            kk = key
            @inbounds for i in k:-1:2
                deg[i] = Int(kk % UInt64(k)); kk ÷= UInt64(k)
            end
            deg[1] = Int(kk)
            d1 = deg[1]
            for am in 0:((1 << k) - 1)
                alpha = count_ones(am); a1 = am & 1
                sg = ((alpha - a1 + d1) & 1) == 1 ? -1.0 : 1.0
                for bm in 0:((1 << k) - 1)
                    beta = count_ones(bm)
                    fill!(g, 0); adm = false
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
                            bit = ((1 + t1) * pa + t2 * pb) & 1
                            g[tau+1] += bit == 1 ? -1 : 1
                        end
                    end
                    adm || continue
                    COMPAT[t] += w
                    @inbounds for tau in 1:4
                        NUM[tau, t] += w * g[tau] * sg
                        DEN[tau, t] += w * abs(g[tau])
                    end
                end
            end
        end
    end
    num = [sum(NUM[tau, :]) for tau in 1:4]
    den = [sum(DEN[tau, :]) for tau in 1:4]
    npar = k * (k - 1) ÷ 2
    ncfg = 2.0^npar * 4.0^k
    (num, den, sum(COMPAT) / ncfg)
end

function corre(k::Int)
    t0 = time()
    H = fase1(k)
    t1 = time()
    num, den, pc = fase2(k, H)
    t2 = time()
    println("k=$k   claves=$(length(H))   fase1=$(round(t1-t0,digits=1))s  fase2=$(round(t2-t1,digits=1))s")
    for tau in 1:4
        r = den[tau] > 0 ? abs(num[tau]) / den[tau] : NaN
        println("  tau=", tau - 1, "  ratio=", round(r, digits = 7),
                "  tasa/vert=", round(r^(1 / (k - 1)), digits = 4))
    end
    println("  P(compat) = ", round(pc, digits = 7))
    flush(stdout)
end

function main()
    kmax = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 8
    println("== VALIDACION: el DP debe clavar la enumeracion bruta ==")
    println("   esperado k=6: ratio(tau=0) = 0.127038 | k=7: 0.0939348\n")
    for k in 6:min(7, kmax)
        corre(k)
    end
    if kmax >= 8
        println("\n== k=8 (la direccion de la asintotica) ==")
        corre(8)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
