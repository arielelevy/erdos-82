# Pase en limpio, item 1: el piso de beta_c por orden. 2026-08-15.
# Documento: integracion_RAM_2026-08-15.md.
#
# CRITERIO PREFIJADO (PL1): en gnp(2048,1/2), la MEDIANA de beta_c sobre c aleatorios
# de orden w = 2..6 esta en [0.3, 3] * m^{-1/2} para TODO w (el piso CLT no decae con
# el orden). Si decae geometricamente, la hipotesis por-instancia de TRANS_rebanado §0
# (beta_c <= beta2^{|c|/2}) se sostiene y mi lectura esta mal.
# Se reporta tambien el maximo sobre la muestra (la forma "para todo c").
#
# Uso: julia pase_limpio_floor.jl

using Random, Statistics

function main()
    m = length(ARGS) >= 1 ? parse(Int, ARGS[1]) : 2048
    rng = MersenneTwister(41)
    A = falses(m, m)
    for u in 1:m, v in (u+1):m
        e = rand(rng) < 0.5
        A[u, v] = e; A[v, u] = e
    end
    q = [sum(A[v, :]) / m for v in 1:m]
    piso = 1 / sqrt(m)
    println("== PL1: piso de beta_c por orden, gnp($m, 1/2), 2000 muestras/orden ==")
    println(" w    mediana/piso   max/piso   beta2^{w/2}/piso (beta2 = m^{-1/2})")
    ok = true
    for w in 2:6
        vals = Float64[]
        for _ in 1:2000
            c = Int[]
            while length(c) < w
                x = rand(rng, 1:m)
                x in c || push!(c, x)
            end
            T = 0.0
            for u in 1:m
                u in c && continue
                p = 1.0
                for v in c
                    zv = ((A[u, v] ? 1.0 : 0.0) - q[v]) / sqrt(q[v] * (1 - q[v]))
                    p *= zv
                end
                T += p
            end
            push!(vals, abs(T) / m)
        end
        med = median(vals) / piso
        mx = maximum(vals) / piso
        hip = piso^(w / 2 - 1)   # beta2^{w/2}/piso con beta2 = m^{-1/2}
        okw = 0.3 <= med <= 3.0
        ok &= okw
        println(" ", w, "    ", rpad(round(med, digits = 3), 14),
                rpad(round(mx, digits = 2), 11), round(hip, sigdigits = 3),
                okw ? "   OK piso" : "   !! decae")
    end
    println(ok ? "== PL1 OK: el piso NO decae con el orden ==" :
                 "== PL1: el piso decae — revisar lectura ==")
end

if abspath(PROGRAM_FILE) == @__FILE__
    main()
end
