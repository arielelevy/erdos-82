# Frente D -- controles del instrumento (punto 4 del encargo).
#  (a) retencion minima exacta a n = 4,5,6 (C3 sec.5: 3/4, 4/5, 2/3), leida de datos/tabla_n*.csv
#  (b) lema H_r: max sobre G de orden n del halving optimo de H_r(G) = P4[rG, K_r[G], K_r[G], rG]
#      para (r,n) = (2,2), (2,3), (3,2): esperado 10, 16, 14 (cotas 2N+4n-4 = 12, 20, 16).
#  (c) conteo de grafos primos por orden (A079473, de memoria: 1,4,26,260,4670,145870 a n=4..9).
# Uso: julia -t 4 controles.jl DATOS
include(joinpath(@__DIR__, "familias_lib.jl"))

function control_a(datos)
    for n in 4:6
        hmin = 99
        for line in readlines(joinpath(datos, "tabla_n$(n).csv"))[2:end]
            f = parse.(Int, split(line, ","))
            if f[2] > 1
                hmin = min(hmin, f[4])
            end
        end
        println("(a) n=", n, " retencion minima = ", hmin, "/", n); flush(stdout)
    end
end

function control_c(datos)
    for n in 4:10
        p = joinpath(datos, "tabla_n$(n).csv")
        isfile(p) || continue
        np = 0
        for line in readlines(p)[2:end]
            f = parse.(Int, split(line, ","))
            if f[5] == 1
                np += f[12]
            end
        end
        println("(c) n=", n, " grafos primos = ", np); flush(stdout)
    end
end

function control_b()
    for (r, n) in ((2, 2), (2, 3), (3, 2))
        best = 0
        N = r * n
        for code in 0:(1<<((n*(n-1))>>1))-1
            G = zeros(UInt32, n)
            p = 0
            for i in 1:n, j in i+1:n
                if (code >> p) & 1 == 1
                    G[i] |= UInt32(1) << (j - 1)
                    G[j] |= UInt32(1) << (i - 1)
                end
                p += 1
            end
            H, nh = build_Hr(G, n, r)
            sG = spread_of(G, n)
            sH = spread_of(H, nh)
            sH == 2N - n + sG || error("spread(H) != 2N-n+s_G")
            h, F, _ = halving_F_brute(H, nh)
            println("(b) r=", r, " n=", n, " G=", code, " |H|=", nh, " spread=", sH, " h=", h, " F=", F,
                " cota=", 2N + 4n - 4); flush(stdout)
            best = max(best, h)
        end
        println("(b) r=", r, " n=", n, " MAX sobre G de h(H_r(G)) = ", best); flush(stdout)
    end
end

function main()
    control_a(ARGS[1])
    control_c(ARGS[1])
    control_b()
    println("FIN"); flush(stdout)
end
main()
