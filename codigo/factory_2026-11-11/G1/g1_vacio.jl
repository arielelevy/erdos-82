# Frente G1. Curva exacta de H_r(I_n) por perfiles (enumerador propio) y contraste con
# la formula (2) de C2: h_D = max(2N, 2D+2n) para 0 <= D <= s-1, s = (2r-1)n.
# G = I_n: un vertice de A tiene grado b; de D, grado c; de B en una copia con traza t,
# a+b+c-t; de C, b+c+d-t. Perfil de un centro: (total, tmin, tmax) alcanzable con r copias.
# Validacion del enumerador contra el literal (g1_common) donde 4N <= 20.
include(joinpath(@__DIR__, "g1_common.jl"))

function center_profiles(n::Int, r::Int)
    P = Set{Tuple{Int,Int,Int}}()
    push!(P, (0, 0, 0))                     # parte vacia
    for t in 1:n
        push!(P, (t, t, t))                 # una copia no vacia
    end
    for k in 2:r, tm in 1:n, tM in tm:n
        for b in (tm+tM+(k-2)*tm):(tm+tM+(k-2)*tM)
            push!(P, (b, tm, tM))
        end
    end
    return collect(P)
end

function profile_curve(n::Int, r::Int)
    N = r * n
    M = 4N
    best = zeros(Int, M + 1)
    P = center_profiles(n, r)
    for a in 0:N, d in 0:N
        for (b, bm, bM) in P, (c, cm, cM) in P
            sz = a + b + c + d
            sz == 0 && continue
            mn = typemax(Int)
            mx = -1
            if a > 0
                mn = min(mn, b)
                mx = max(mx, b)
            end
            if d > 0
                mn = min(mn, c)
                mx = max(mx, c)
            end
            if b > 0
                mn = min(mn, a + b + c - bM)
                mx = max(mx, a + b + c - bm)
            end
            if c > 0
                mn = min(mn, b + c + d - cM)
                mx = max(mx, b + c + d - cm)
            end
            sp = mx - mn
            if sz > best[sp+1]
                best[sp+1] = sz
            end
        end
    end
    return hcurve(best)
end

function main()
    println("hilos=", Threads.nthreads())
    # 1. validacion contra el literal
    nval = 0
    for (n, r) in [(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (2, 1), (2, 2), (3, 1), (4, 1), (5, 1)]
        g = zeros(UInt64, n)
        hl = hcurve(curve(build_H(g, n, r), 4 * r * n))
        hp = profile_curve(n, r)
        @assert hl == hp "perfil != literal en (n,r)=($n,$r)"
        nval += 1
    end
    println("enumerador por perfiles == literal en ", nval, " casos (I_n)")
    flush(stdout)
    # 2. formula (2)
    tot = 0
    bad = 0
    badpm = 0
    amax_viol = 0
    amax_cases = 0
    for n in 1:6, r in 1:8
        N = r * n
        N > 30 && continue
        h = profile_curve(n, r)
        s = (2r - 1) * n
        for D in 0:s-1
            tot += 1
            ex = max(2N, 2D + 2n)
            if h[D+1] != ex
                bad += 1
            end
            if h[D+1] == ex + 1 || h[D+1] == ex - 1
                badpm += 1
            end
        end
        @assert h[s+1] == 4N
        # exponente maximo en theta >= 1/2 contra log2(1+1/(2r))
        if s >= 2
            amax = -Inf
            for D in 1:s-1
                if 2D >= s
                    a = 1 - log(4N / h[D+1]) / log(s / D)
                    amax = max(amax, a)
                end
            end
            amax_cases += 1
            if amax > log2(1 + 1 / (2r)) + 1e-12
                amax_viol += 1
            end
        end
        println("n=", n, " r=", r, " N=", N, " ok acumulado: ", tot - bad, "/", tot)
        flush(stdout)
    end
    println("TOTAL (n,r,D)=", tot, " diferencias con (2)=", bad, " coincidencias con (2)+-1=", badpm,
        " ; max a en theta>=1/2 > log2(1+1/(2r)): ", amax_viol, "/", amax_cases)
end

main()
