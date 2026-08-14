# BK-W: coeficientes de Fourier del indicador de ventana (modelo puro p=1/2), EXACTOS
# por Walsh-Hadamard completa. 2026-08-14. Documento: SMOOTH_S2b_cond_2026-08-14.md §2.
#
# Claim a verificar: para el indicador 1_adm de un combo (q,alpha,beta,L) sobre las
# n_c = C(k,2) + 2k coordenadas (aristas internas + a-bits + b-bits), los coeficientes
# relativos decaen central-Krawtchouk:
#     ratio_s := max_{|S|=s} |lambda_S| / lambda_vacio  <=  (C*s/n_c)^{s/2}
# CRITERIO PREFIJADO (BW1): C_s := ratio_s^{2/s} * n_c / s acotada (no crece con s) en
# s = 1..8, para los 3 combos de mas masa, k = 5 y 6. Si C_s crece con s, el esquema
# (S2b-cond) esta mal calibrado y ESE es el resultado.
# Se reporta tambien el RMS por orden (la forma que la serie usa de verdad).
#
# Uso: julia smooth_bkw_test.jl [k]

function fwht!(f::Vector{Float64})
    n = length(f)
    h = 1
    while h < n
        for i in 0:(2h):(n-1)
            for j in (i+1):(i+h)
                x = f[j]; y = f[j+h]
                f[j] = x + y; f[j+h] = x - y
            end
        end
        h <<= 1
    end
    f
end

function main()
    k = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 5
    ne = k * (k - 1) ÷ 2
    nc = ne + 2k
    N = 1 << nc
    println("== BK-W: Fourier exacta del indicador de ventana, k=$k, n_c=$nc, 2^n_c=$N ==")
    # mapa de pares -> bit de arista
    pares = Tuple{Int,Int}[]
    for i in 1:k, j in (i+1):k
        push!(pares, (i, j))
    end
    # pasada 1: masa por key para elegir combos
    masa = Dict{NTuple{4,Int},Int}()
    deg = zeros(Int, k)
    dt = zeros(Int, k)
    for x in 0:(N-1)
        fill!(deg, 0)
        for (eb, (i, j)) in enumerate(pares)
            if (x >> (eb - 1)) & 1 == 1
                deg[i] += 1; deg[j] += 1
            end
        end
        alpha = 0; beta = 0
        for i in 1:k
            ai = (x >> (ne + i - 1)) & 1
            bi = (x >> (ne + k + i - 1)) & 1
            dt[i] = deg[i] + ai + bi
            alpha += ai; beta += bi
        end
        dmin, dmax = extrema(dt)
        dmax - dmin > 1 && continue
        qs = dmax == dmin ? (dmin - 1 >= 0 ? (dmin - 1, dmin) : (dmin,)) : (dmin,)
        for q in qs
            key = (q, alpha, beta, count(==(q), dt))
            masa[key] = get(masa, key, 0) + 1
        end
    end
    top = sort(collect(masa); by = x -> -x[2])[1:min(3, length(masa))]
    println("combos top por masa: ", [(K, v) for (K, v) in top])
    for (key, mv) in top
        (q, alpha, beta, L) = key
        f = zeros(Float64, N)
        for x in 0:(N-1)
            fill!(deg, 0)
            for (eb, (i, j)) in enumerate(pares)
                if (x >> (eb - 1)) & 1 == 1
                    deg[i] += 1; deg[j] += 1
                end
            end
            al = 0; be = 0
            for i in 1:k
                ai = (x >> (ne + i - 1)) & 1
                bi = (x >> (ne + k + i - 1)) & 1
                dt[i] = deg[i] + ai + bi
                al += ai; be += bi
            end
            (al == alpha && be == beta) || continue
            okw = true; lo = 0
            for i in 1:k
                if dt[i] == q
                    lo += 1
                elseif dt[i] != q + 1
                    okw = false; break
                end
            end
            (okw && lo == L) && (f[x+1] = 1.0)
        end
        fwht!(f)                      # f[mask+1] = suma_x f(x)(-1)^{<x,mask>} = N*lambda
        l0 = f[1]
        println("\ncombo $key  (masa $mv, lambda0 = $(l0/N))")
        println(" s    max|l_S|/l0     rms/l0        C_s(max)   C_s(rms)")
        for s in 1:min(8, nc)
            mx = 0.0; ss = 0.0; cnt = 0
            for mask in 1:(N-1)
                count_ones(mask) == s || continue
                r = abs(f[mask+1]) / l0
                r > mx && (mx = r)
                ss += r^2; cnt += 1
            end
            rms = sqrt(ss / cnt)
            cmax = mx^(2 / s) * nc / s
            crms = rms^(2 / s) * nc / s
            println(" ", rpad(s, 4), rpad(round(mx, digits = 6), 16),
                    rpad(round(rms, digits = 6), 14), rpad(round(cmax, digits = 3), 11),
                    round(crms, digits = 3))
            flush(stdout)
        end
    end
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
