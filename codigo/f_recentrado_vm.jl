# (F-recentrado) a ESCALA ASINTOTICA: host difuso perezoso, chi2 por celdas (lineal
# en m) — la inflacion del centrado por-vertice CRECE con m y el centrado por-par la
# repara. 2026-08-15, para la VM.
# Documento: F_recentrado_2026-08-15.md (seccion escala).
#
# CRITERIO PREFIJADO (FRV1): host difuso p_uv = 1/2 + eta*v_u*v_w con eta = 0.044
# (el borde de la banda del perfil), l = round(0.52*log2(m)), 20 L aleatorios:
#   (i)  la mediana de Q_vert/esc CRECE con m en m = 2^16, 2^20, 2^24
#        (prediccion cosh: ~ 1 + 12*eta^4*l^2*m/2^l = 1.7 / ~4 / ~28);
#   (ii) a m = 2^24: Q_vert/esc >= 5;
#   (iii) el centrado POR PAR (dos clases de signo, oraculo): max_s Q_s/esc_s
#        in [0.05, 20] en TODOS los m (repara).
# Host perezoso: bit de arista por hash del par (sin materializar A).
#
# Uso: julia f_recentrado_vm.jl

using Random, Statistics

# splitmix64: el hash de Julia tiene bits bajos correlacionados entre claves vecinas
# (medido: joint 0.07 vs 0.25) — mezclador real obligatorio para el host perezoso.
function sm64(x::UInt64)
    z = x + 0x9E3779B97F4A7C15
    z = (z ⊻ (z >> 30)) * 0xBF58476D1CE4E5B9
    z = (z ⊻ (z >> 27)) * 0x94D049BB133111EB
    z ⊻ (z >> 31)
end

edge_bit(u::Int, w::Int, seed::UInt64, p::Float64) = begin
    a, b = minmax(u, w)
    h = sm64(sm64(UInt64(a) * 0x9E3779B97F4A7C15 ⊻ seed) ⊻ UInt64(b))
    (h >> 11) / Float64(1 << 53) < p
end

function corrida(m::Int, eta::Float64, seed::UInt64; reps = 20)
    l = round(Int, 0.52 * log2(m))
    esc = 2.0^l / m
    # v_u por splitmix (reproducible sin almacenar)
    vsign(u) = (sm64(UInt64(u) ⊻ sm64(seed ⊻ 0x5eed)) % 2 == 0) ? 1 : -1
    rng = MersenneTwister(11)
    qv_list = Float64[]; qp_list = Float64[]
    for rep in 1:reps
        L = Int[]
        while length(L) < l
            x = rand(rng, 1:m)
            x in L || push!(L, x)
        end
        vL = [vsign(v) for v in L]
        # grados de los v in L (para el centrado por vertice): muestreo exacto O(m*l)
        deg = zeros(Int, l)
        # trazas y clases de signo de todos los u
        NT = zeros(Int, 2, 1 << l)   # [clase de signo de u, traza]
        nu = 0
        ns = zeros(Int, 2)
        for u in 1:m
            u in L && continue
            nu += 1
            su = vsign(u) == 1 ? 1 : 2
            ns[su] += 1
            t = 0
            for (iv, v) in enumerate(L)
                p = 0.5 + eta * vsign(u) * vL[iv]
                if edge_bit(u, v, seed, p)
                    t |= 1 << (iv - 1)
                    deg[iv] += 1
                end
            end
            NT[su, t+1] += 1
        end
        # (a) centrado por VERTICE: q_v = deg(v)/nu, p_tau producto
        qdeg = deg ./ nu
        Qv = 0.0
        for t in 0:(1<<l)-1
            p = 1.0
            for iv in 1:l
                p *= (t >> (iv - 1)) & 1 == 1 ? qdeg[iv] : 1 - qdeg[iv]
            end
            N = NT[1, t+1] + NT[2, t+1]
            Qv += N^2 / (p * nu^2)
        end
        push!(qv_list, (Qv - 1) / esc)
        # (b) centrado por PAR (oraculo): por clase de signo s, q_s(v) = 1/2 + eta*s*vL
        Qs_max = 0.0
        for (si, s) in ((1, 1), (2, -1))
            ns[si] == 0 && continue
            Qs = 0.0
            for t in 0:(1<<l)-1
                p = 1.0
                for iv in 1:l
                    q = 0.5 + eta * s * vL[iv]
                    p *= (t >> (iv - 1)) & 1 == 1 ? q : 1 - q
                end
                Qs += NT[si, t+1]^2 / (p * ns[si]^2)
            end
            Qs_max = max(Qs_max, (Qs - 1) / (2.0^l / ns[si]))
        end
        push!(qp_list, Qs_max)
    end
    median(qv_list), median(qp_list), l
end

function main()
    eta = 0.044
    println("== FRV1: inflacion asintotica y reparacion por-par, eta=$eta (banda) ==")
    println(" m        l    Q_vert/esc   Q_par/esc   prediccion vert ~ 1+12 eta^4 l^2 m/2^l")
    res = Float64[]
    okp = true
    for k in (16, 20, 24)
        m = 1 << k
        qv, qp, l = corrida(m, eta, UInt64(97); reps = k >= 24 ? 8 : 20)
        pred = 1 + 12 * eta^4 * l^2 * m / 2.0^l
        push!(res, qv)
        okp &= 0.05 <= qp <= 20
        println(" 2^$k    ", rpad(l, 4), rpad(round(qv, digits = 2), 13),
                rpad(round(qp, digits = 2), 12), round(pred, digits = 1))
        flush(stdout)
    end
    oki = res[1] < res[2] < res[3]
    okii = res[3] >= 5
    println("(i) crece con m: ", oki ? "OK" : "!! FALLA",
            "   (ii) 2^24 >= 5x: ", okii ? "OK" : "!! FALLA",
            "   (iii) par repara: ", okp ? "OK" : "!! FALLA")
    println(oki && okii && okp ? "== FRV1 OK ==" : "== HAY FALLAS ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
