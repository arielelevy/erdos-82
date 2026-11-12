# Frente C2 -- curva exacta de H_r(I_n) (y, por complemento, de H_r(K_n)) por enumeracion
# estructurada de perfiles, para N = rn hasta ~40, contra la formula
#     h_D = max(2N, 2D + 2n),   0 <= D <= s-1,   s = (2r-1)n.
# Validacion del enumerador contra el literal (todos los subconjuntos) en casos chicos.
#
# H_r(I_n): A = D = I_N (independientes), B = C = multipartito completo K_r[I_n].
# Seleccion: a = |S∩A|, d = |S∩D|; en B trazas t_1..t_r (suma b), en C trazas u_i (suma c).
#   grado en A: b            grado en D: c
#   grado en B (copia i): b - t_i + a + c       grado en C (copia i): c - u_i + b + d
# Solo importan (b, tmin, tmax) y (c, umin, umax) sobre las copias no vacias.
#
# uso: julia c2_curva_vacio.jl
include(joinpath(@__DIR__, "c2_common.jl"))

# perfiles alcanzables (b, tmin, tmax) con a lo sumo r copias no vacias de tamano <= n
function perfiles(r::Int, n::Int)
    P = Tuple{Int,Int,Int}[(0, 0, 0)]
    for tmin in 1:n, tmax in tmin:n
        bs = Set{Int}()
        if tmin == tmax
            for k in 1:r; push!(bs, k * tmin); end
        else
            for k in 2:r
                for b in (tmin + tmax + (k - 2) * tmin):(tmin + tmax + (k - 2) * tmax)
                    push!(bs, b)
                end
            end
        end
        for b in bs; push!(P, (b, tmin, tmax)); end
    end
    return P
end

function curva_vacio(r::Int, n::Int)
    N = r * n; M = 4N
    P = perfiles(r, n)
    best = zeros(Int, M + 1)
    for a in 0:N, d in 0:N, (b, tmin, tmax) in P, (c, umin, umax) in P
        sz = a + b + c + d
        sz == 0 && continue
        mn = typemax(Int); mx = -1
        if a > 0; mn = min(mn, b); mx = max(mx, b); end
        if d > 0; mn = min(mn, c); mx = max(mx, c); end
        if b > 0
            mn = min(mn, b - tmax + a + c); mx = max(mx, b - tmin + a + c)
        end
        if c > 0
            mn = min(mn, c - umax + b + d); mx = max(mx, c - umin + b + d)
        end
        sp = mx - mn
        if sz > best[sp+1]; best[sp+1] = sz; end
    end
    return acumular(best)
end

function main()
    println("== validacion del enumerador contra el literal (todos los subconjuntos)")
    for (n, r) in ((1, 1), (1, 3), (1, 5), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1), (5, 1), (6, 1))
        N = r * n; M = 4N
        G0 = zeros(UInt64, n)
        hl = acumular(curva_exacta(build_H(G0, n, r), M))
        Gk = complemento(G0, n)
        hk = acumular(curva_exacta(build_H(Gk, n, r), M))
        he = curva_vacio(r, n)
        println("(n,r)=($n,$r): enumerador==literal(I_n): ", he == hl, "   literal(K_n)==literal(I_n): ", hk == hl)
    end
    println("== formula h_D = max(2N, 2D+2n) en 0<=D<=s-1 ; control: max(2N, 2D+2n)-1 y +1")
    tot = 0; bad = 0; ctrl_m = 0; ctrl_p = 0
    casos = [(1, r) for r in 1:40]
    append!(casos, [(2, r) for r in 1:20])
    append!(casos, [(3, r) for r in 1:13])
    append!(casos, [(4, r) for r in 1:10])
    append!(casos, [(5, r) for r in 1:8])
    append!(casos, [(6, r) for r in 1:6])
    append!(casos, [(8, r) for r in 1:4])
    for (n, r) in casos
        N = r * n; s = (2r - 1) * n
        h = curva_vacio(r, n)
        b0 = 0
        for D in 0:s-1
            tot += 1
            ex = max(2N, 2D + 2n)
            if h[D+1] != ex; bad += 1; b0 += 1; end
            if h[D+1] == ex - 1; ctrl_m += 1; end
            if h[D+1] == ex + 1; ctrl_p += 1; end
        end
        # exponente de pareja variable y de la region theta >= 1/2
        A, DA = exponente_A(h, 4N, s)
        a_alto = -Inf; D_alto = 0
        for D in 1:s-1
            if 2D >= s
                x = 1 - log(4N / h[D+1]) / log(s / D)
                if x > a_alto; a_alto = x; D_alto = D; end
            end
        end
        cota = log2(1 + 1 / (2r))
        println("(n,r)=($n,$r) N=$N s=$s: fallas=$b0   A(H)=$(round(A,digits=4)) (D=$DA)   max a en theta>=1/2: $(round(a_alto,digits=5)) (D=$D_alto)  log2(1+1/2r)=$(round(cota,digits=5))  ", a_alto <= cota + 1e-12 ? "OK" : "EXCEDE")
        flush(stdout)
    end
    println("TOTAL pares (n,r,D): $tot   fallas de la formula: $bad   [control] coincidencias con formula-1: $ctrl_m, con formula+1: $ctrl_p")
end

main()
