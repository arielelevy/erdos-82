# JT-2: P1-puro via McKay-Wormald (primer orden) — 2026-08-13.
#
# La familia compatible es una VENTANA DE ANCHO 2 en la sucesion de grados aumentados
# d~_i = deg_i + a_i + b_i (todos en {q, q+1}, con #lows = q+1-pa-pb fijado): el objeto
# clasico del conteo por sucesion de grados. El primer orden de MW reemplaza el conteo
# exacto de grafos N(d) por el modelo PRODUCTO-BINOMIAL CON PARIDAD:
#     N_model(d) = 2^{C(k,2)} * 2 * prod_i P[Bin(k-1,1/2) = d_i] * 1[sum d_i par]
# (el 2 normaliza la paridad; las correcciones de codegree de MW son el (1+o(1))).
#
# GATE PREFIJADO (plan v2, JT-2): reproducir los ratios EXACTOS k=3..8
#     0.116279  0.064378  0.111111  0.127038  0.0939348  0.0664594
# con error relativo DECRECIENTE en k. Si no decrece, el modelo de primer orden no
# alcanza y se documenta la discrepancia (seria la medida de cuanto pesan los codegrees).
#
# Implementacion: fase2 del DP validado (p1_puro_dp.jl), cambiando SOLO el histograma
# verdadero H[clave] por el peso del modelo:
#     W_model(clave) = #ordenamientos(resto) * 2^{C(k,2)} * 2 * prod b(d_i) * 1[paridad]
#
# Uso: julia --threads=N p1_mw.jl [kmax]

include(joinpath(@__DIR__, "p1_puro_dp.jl"))

"pesos del modelo producto-binomial-con-paridad, mismas claves que fase1."
function fase1_model(k::Int)
    # b(d) = C(k-1,d)/2^{k-1}
    b = [binomial(big(k - 1), big(d)) for d in 0:(k-1)]
    tot2 = Float64(big(2)^(k - 1))
    bf = [Float64(x) / tot2 for x in b]
    H = Dict{UInt64,Float64}()
    # todas las multisets ordenadas de k-1 valores en 0..k-1, por composicion
    rest = zeros(Int, k - 1)
    fact = [factorial(big(i)) for i in 0:(k-1)]
    esc = Float64(big(2)^(k * (k - 1) ÷ 2))          # 2^{C(k,2)}
    function rec(pos::Int, lo::Int)
        if pos > k - 1
            # multiplicidad = (k-1)! / prod(counts!)
            cnt = zeros(Int, k)
            for v in rest
                cnt[v+1] += 1
            end
            mult = fact[k]                       # (k-1)! esta en fact[k] (0-based)
            for c in cnt
                c > 0 && (mult ÷= fact[c+1])
            end
            pb_rest = 1.0
            s_rest = 0
            for v in rest
                pb_rest *= bf[v+1]; s_rest += v
            end
            for d1 in 0:(k-1)
                s = s_rest + d1
                iseven(s) || continue
                key = UInt64(d1)
                for v in rest
                    key = key * UInt64(k) + UInt64(v)
                end
                w = Float64(mult) * bf[d1+1] * pb_rest * 2.0 * esc
                H[key] = get(H, key, 0.0) + w
            end
            return
        end
        for v in lo:(k-1)
            rest[pos] = v
            rec(pos + 1, v)
        end
    end
    rec(1, 0)
    H
end

# fase2 identica pero con pesos Float64
function fase2f(k::Int, H::Dict{UInt64,Float64})
    claves = collect(keys(H))
    nt = Threads.nthreads()
    NUM = zeros(Float64, 4, nt); DEN = zeros(Float64, 4, nt)
    Threads.@threads for t in 1:nt
        deg = zeros(Int, k); g = zeros(Int, 4)
        for ci in t:nt:length(claves)
            key = claves[ci]; w = H[key]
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
                    @inbounds for tau in 1:4
                        NUM[tau, t] += w * g[tau] * sg
                        DEN[tau, t] += w * abs(g[tau])
                    end
                end
            end
        end
    end
    ([sum(NUM[tau, :]) for tau in 1:4], [sum(DEN[tau, :]) for tau in 1:4])
end

function main()
    kmax = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 8
    EXACTO = Dict(3 => 0.116279, 4 => 0.064378, 5 => 0.111111, 6 => 0.127038,
                  7 => 0.0939348, 8 => 0.0664594)
    println("== GATE JT-2: modelo producto-binomial-con-paridad vs EXACTO ==")
    println(" k    ratio_MW      ratio_exacto   err.rel      tasa_MW")
    for k in 3:kmax
        H = fase1_model(k)
        num, den = fase2f(k, H)
        r = abs(num[1]) / den[1]
        e = get(EXACTO, k, NaN)
        println(" ", k, "   ", rpad(round(r, digits = 6), 12),
                "  ", rpad(isnan(e) ? "-" : round(e, digits = 6), 12),
                "  ", rpad(isnan(e) ? "-" : round(abs(r - e) / e, digits = 4), 9),
                "  ", round(r^(1 / (k - 1)), digits = 4))
        flush(stdout)
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
