# Frente G1. Verificacion literal de T1 de C2 (y de los insumos de A que usa T2):
#  (a) spr(H_r(G)) = 2N - n + s_G
#  (b) h_D(H) <= max(2D+2n, N+D+n, 2N) para TODO D   (y version con nu = dg+dg'+1)
#  (c) G vacio/completo: h_D = max(2N, 2D+2n) exacto para 0 <= D <= s-1
#  (d) F(H) = 2r F(G) si r >= 2 ; r = 1: F(H) <= max(2F, 4F-2)
#  (e) cotas inferiores: h_D >= 2N si D >= s_G ; h_D(H) >= 2r h_D(G)
#  controles: cuantas veces la cota (b) es ajustada (UB-1 debe fallar ahi);
#             formula (c) aplicada a G no regular.
include(joinpath(@__DIR__, "g1_common.jl"))

function run_case(n::Int, r::Int, masks::Vector{Int}, tag::String)
    N = r * n
    M = 4N
    viol = Dict{String,Int}()
    for k in ("spr", "UB", "UBnu", "exacta", "F", "lowA", "lowB", "full")
        viol[k] = 0
    end
    pairs = 0
    tight = 0
    ctl_noreg = 0
    ctl_noreg_tot = 0
    exact_pairs = 0
    ngraphs = 0
    for em in masks
        g = graph_from_mask(n, em)
        ngraphs += 1
        dsG = [count_ones(x) for x in g]
        sG = maximum(dsG) - minimum(dsG)
        bG = curve(g, n)
        hG = hcurve(bG)
        FG = bG[1]
        nu = degeneracy(g, n) + degeneracy(complement_graph(g, n), n) + 1
        @assert nu <= n
        adj = build_H(g, n, r)
        sH = spread_full(adj)
        if sH != 2N - n + sG
            viol["spr"] += 1
        end
        best = curve(adj, M)
        h = hcurve(best)
        FH = best[1]
        if r >= 2
            if FH != 2r * FG
                viol["F"] += 1
            end
        else
            if FH > max(2FG, 4FG - 2) || FH < 2FG
                viol["F"] += 1
            end
        end
        trivial = (em == 0) || (em == (1 << (n * (n - 1) ÷ 2)) - 1)
        for D in 0:M-1
            hD = h[D+1]
            if D >= sH
                if hD != M
                    viol["full"] += 1
                end
                continue
            end
            pairs += 1
            ub = max(2D + 2n, N + D + n, 2N)
            ubnu = max(2D + 2nu, N + D + nu, 2N)
            if hD > ub
                viol["UB"] += 1
            end
            if hD > ubnu
                viol["UBnu"] += 1
            end
            if hD == ub
                tight += 1
            end
            ex = max(2N, 2D + 2n)
            if trivial
                exact_pairs += 1
                if hD != ex
                    viol["exacta"] += 1
                end
            elseif sG > 0
                ctl_noreg_tot += 1
                if hD != ex
                    ctl_noreg += 1
                end
            end
            if D >= sG && hD < 2N
                viol["lowA"] += 1
            end
            hGD = D + 1 <= length(hG) ? hG[D+1] : n
            if hD < 2r * hGD
                viol["lowB"] += 1
            end
        end
    end
    println(tag, " n=", n, " r=", r, " |H|=", M, " grafos=", ngraphs, " pares(G,D)=", pairs,
        " viol=", viol, " ajustada_en=", tight, " exacta_pares=", exact_pairs,
        " ctl_(2)_en_no_regular: falla ", ctl_noreg, "/", ctl_noreg_tot)
    flush(stdout)
    return pairs, sum(values(viol)), ngraphs
end

function palanca()
    # G = K_{n-1} + K_1, (n,r) = (3,2): C2 afirma h_7 = 20 de 24, spr(H) = 10
    g = graph_from_mask(3, 1)      # arista {0,1}, vertice 2 aislado
    adj = build_H(g, 3, 2)
    h = hcurve(curve(adj, 24))
    s = spread_full(adj)
    println("palanca (3,2) K2+K1: spr(H)=", s, " h_7=", h[8], " a=",
        1 - log(24 / h[8]) / log(s / 7), "  log2(5/4)=", log2(1.25))
    println("  curva completa h_D, D=0..", s, ": ", h[1:s+1])
    flush(stdout)
end

function main()
    println("hilos=", Threads.nthreads())
    tot = 0
    tv = 0
    tg = 0
    cases = Tuple{Int,Int}[(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (2, 1), (2, 2), (3, 1), (4, 1),
        (1, 6), (2, 3), (3, 2), (5, 1)]
    for (n, r) in cases
        ne = n * (n - 1) ÷ 2
        p, v, gcount = run_case(n, r, collect(0:(1<<ne)-1), "etiquetados")
        tot += p
        tv += v
        tg += gcount
    end
    palanca()
    reps = iso_classes(6)
    println("clases n=6: ", length(reps))
    flush(stdout)
    p, v, gcount = run_case(6, 1, reps, "clases")
    tot += p
    tv += v
    tg += gcount
    println("TOTAL instancias(G,r)=", tg, " pares(G,D)=", tot, " violaciones=", tv)
end

main()
