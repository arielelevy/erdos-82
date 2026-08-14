# BK-W como lema: la serie de (S2b-cond) con la cota espectral TRIVIAL |lambda_S| <= lambda_0.
# 2026-08-14. Documento: SMOOTH_BKW_2026-08-14.md.
#
# Claim de la redaccion: la serie E = sum_{S!=0} (lambda_S/lambda_0)*corr_S converge SIN
# decaimiento central, porque |lambda_S| <= lambda_0 (trivial) y |corr_S| <= beta2^{s/2}
# (stack) dan  E <= (1+x)^{n_c} - 1  con  x = sqrt(beta2),  n_c*x -> 0.
#
# CRITERIO PREFIJADO (BW2): con el espectro EXACTO (WHT completa, k=5, combo de masa
# maxima):  S(x) := sum_{S!=0} (|lambda_S|/lambda_0) x^{|S|}  <=  (1+x)^{n_c} - 1
# para x in {0.1, 0.03, 0.01}  (m ~ 1e4, 1e6, 1e8 con x = m^{-1/4}).  0 fallas.
# Se reporta el cociente cota/exacto = margen que el decaimiento central agrega.
#
# Uso: julia smooth_bkw_lema.jl [k]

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
    println("== BK-W lema: serie exacta vs cota trivial, k=$k, n_c=$nc ==")
    pares = Tuple{Int,Int}[]
    for i in 1:k, j in (i+1):k
        push!(pares, (i, j))
    end
    # combo de masa maxima (pasada 1)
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
    key = sort(collect(masa); by = x -> -x[2])[1][1]
    (q, alpha, beta, L) = key
    println("combo de masa maxima: $key  (masa $(masa[key]))")
    # indicador y WHT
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
    fwht!(f)
    l0 = f[1]
    # suma exacta por orden: sum_{|S|=s} |lambda_S|/lambda_0
    sums = zeros(Float64, nc + 1)
    for mask in 1:(N-1)
        sums[count_ones(mask)+1] += abs(f[mask+1]) / l0
    end
    # chequeo de paridades determinadas: |lambda_{allA}| = lambda_0 exacto
    maskA = ((1 << k) - 1) << ne
    maskB = ((1 << k) - 1) << (ne + k)
    println("paridades determinadas: |l_allA|/l0 = ", abs(f[maskA+1]) / l0,
            "  |l_allB|/l0 = ", abs(f[maskB+1]) / l0,
            "  |l_AB|/l0 = ", abs(f[xor(maskA, maskB)+1]) / l0)
    ok = true
    println(" x        S(x) exacto     (1+x)^nc - 1    cota/exacto")
    for x in (0.1, 0.03, 0.01)
        Sx = 0.0
        for s in 1:nc
            Sx += sums[s+1] * x^s
        end
        cota = (1 + x)^nc - 1
        oki = Sx <= cota
        ok &= oki
        println(" ", rpad(x, 9), rpad(round(Sx, digits = 5), 16),
                rpad(round(cota, digits = 5), 16), round(cota / Sx, digits = 2),
                oki ? "   OK" : "   !! FALLA")
    end
    println(ok ? "== BW2 OK ==" : "== BW2 FALLA ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
